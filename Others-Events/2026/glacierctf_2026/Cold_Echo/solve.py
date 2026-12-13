#!/usr/bin/env python3
import base64
import hashlib
import json
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import load_pem_public_key
from sage.all import GF, Matrix, PolynomialRing, vector


def reciprocal_monic(poly):
    """Tính đa thức nghịch đảo chuẩn hóa (monic): x^deg(g) * g(1/x)."""
    coeffs = list(reversed(poly.list()))
    R = poly.parent()
    return R(coeffs).monic()


def main() -> None:
    with open("archive.json") as f:
        data = json.load(f)

    p = int(data["prime"])
    d = int(data["degree"])
    traces = data["trace"]
    t_fwd, val_fwd = map(int, data["forward"])

    K = GF(p)
    R = PolynomialRing(K, name="x")

    # 1. Lập ma trận M (43 x 43) và vector vế phải b trên GF(p)
    rows = []
    rhs = []
    for u_raw, reading in traces:
        u = K(u_raw)
        u_inv = u ** (-1)
        row = [K(1)] + [u**m + u_inv**m for m in range(1, d + 1)]
        rows.append(row)
        rhs.append(K(reading))

    rows.append([K(1)] + [K(2)] * d)
    rhs.append(K(1))

    M = Matrix(K, rows)
    b = vector(K, rhs)
    A = M.solve_right(b)
    print("[+] Đã giải xong hệ tuyến tính 43x43.")

    # 2. Dựng đa thức H(x) = x^d * P(x) * P(1/x) bậc 2d và phân tích nhân tử
    h_coeffs = [A[d - m] for m in range(d)] + [A[0]] + [A[m] for m in range(1, d + 1)]
    H = R(h_coeffs)

    factors = list(H.factor())
    used = set()
    P_base = R(1)
    pairs = []

    for i, (g, mult) in enumerate(factors):
        if i in used:
            continue
        g_star = reciprocal_monic(g)
        if g == g_star:
            assert mult % 2 == 0
            P_base *= g ** (mult // 2)
            used.add(i)
        else:
            j = next(
                idx
                for idx, (f_other, _) in enumerate(factors)
                if idx != i and idx not in used and f_other == g_star
            )
            used.update({i, j})
            pairs.append((g**mult, g_star**mult))

    k = len(pairs)
    print(f"[+] Phân tích H(x) xong: {k} cặp nhân tử độc lập (tổng {2**k} tổ hợp).")

    # 3. Meet-in-the-Middle trên giá trị vô hướng mod p
    u_base = int(P_base(K(t_fwd)) * (P_base(K(1)) ** (-1)))
    target = (val_fwd * pow(u_base, -1, p)) % p

    ratios = []
    for f0, f1 in pairs:
        u0 = int(f0(K(t_fwd)) * (f0(K(1)) ** (-1)))
        u1 = int(f1(K(t_fwd)) * (f1(K(1)) ** (-1)))
        ratios.append((u0, u1))

    mid = k // 2
    left_ratios = ratios[:mid]
    right_ratios = ratios[mid:]

    left_table = {}
    for mask in range(1 << len(left_ratios)):
        prod_val = 1
        for idx, (u0, u1) in enumerate(left_ratios):
            prod_val = (prod_val * (u1 if (mask >> idx) & 1 else u0)) % p
        left_table.setdefault(prod_val, []).append(mask)

    # 4. Chuẩn bị xác thực chữ ký ECDSA
    pub_key = load_pem_public_key(data["public_key_pem"].encode())
    sig = base64.b64decode(data["receipt_der_b64"])

    prefix_lines = ["GLACIER-COLD-ECHO-v1", str(data["batch"]), f"{p} {d}"]
    for u, r in traces:
        prefix_lines.append(f"{u} {r}")
    prefix_lines.append(f"{t_fwd} {val_fwd}")
    prefix_str = "\n".join(prefix_lines) + "\n"

    # 5. Quét nghiệm và đối chiếu chữ ký
    matches = 0
    for r_mask in range(1 << len(right_ratios)):
        prod_val = 1
        for idx, (u0, u1) in enumerate(right_ratios):
            prod_val = (prod_val * (u1 if (r_mask >> idx) & 1 else u0)) % p
        if prod_val == 0:
            continue
        needed_left = (target * pow(prod_val, -1, p)) % p

        if needed_left in left_table:
            for l_mask in left_table[needed_left]:
                full_mask = l_mask | (r_mask << mid)
                P_monic = P_base
                for idx, (f0, f1) in enumerate(pairs):
                    P_monic *= f1 if (full_mask >> idx) & 1 else f0

                if P_monic.degree() == d and P_monic(K(1)) != 0:
                    P_cand = P_monic * (P_monic(K(1)) ** (-1))
                    if int(P_cand(K(t_fwd))) == val_fwd:
                        matches += 1
                        coeffs_P = [int(c) for c in P_cand.list()]
                        msg = prefix_str + " ".join(str(c) for c in coeffs_P) + "\n"
                        try:
                            pub_key.verify(sig, msg.encode("ascii"), ec.ECDSA(hashes.SHA256()))
                            print(f"\n[+] Khớp thành công chữ ký ECDSA ở nghiệm #{matches}!")
                            print(f"[+] Hệ số chuẩn của P(X):\n{coeffs_P}")

                            # Giải mã flag
                            flag_mask = base64.b64decode(data["flag_mask_b64"])
                            pad = hashlib.sha256(b"cold-echo-flag-pad-v1\n" + msg.encode("ascii")).digest()
                            flag_bytes = bytes([m ^ p_b for m, p_b in zip(flag_mask, pad[:len(flag_mask)])])
                            flag_body = base64.urlsafe_b64encode(flag_bytes).rstrip(b"=").decode("ascii")
                            print(f"\n[+] FLAG: gctf{{{flag_body}}}")
                            return
                        except Exception:
                            pass


if __name__ == "__main__":
    main()
