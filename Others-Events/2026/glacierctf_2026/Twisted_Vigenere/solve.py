#!/usr/bin/env python3
# %%
import base64
from pathlib import Path
from sage.all import GF, Matrix, PolynomialRing, vector


def int_to_bits(val: int, F) -> list:
    """Chuyển số nguyên 32-bit thành danh sách 32 phần tử trên GF(2) (LSB -> MSB)."""
    return [F((val >> i) & 1) for i in range(32)]


def untemper(y: list) -> list:
    """Đảo ngược 4 bước khuếch tán đầu ra (tempering) của MT19937 trên danh sách 32 bit thuộc GF(2)."""
    res = list(y)

    # 1. Đảo ngược: y ^= (y >> 18)
    for i in range(31, -1, -1):
        if i + 18 < 32:
            res[i] += res[i + 18]

    # 2. Đảo ngược: y ^= (y << 15) & 0xefc60000
    for i in range(32):
        if i >= 15 and ((0xefc60000 >> i) & 1):
            res[i] += res[i - 15]

    # 3. Đảo ngược: y ^= (y << 7) & 0x9d2c5680
    for i in range(32):
        if i >= 7 and ((0x9d2c5680 >> i) & 1):
            res[i] += res[i - 7]

    # 4. Đảo ngược: y ^= (y >> 11)
    for i in range(31, -1, -1):
        if i + 11 < 32:
            res[i] += res[i + 11]

    return res


def twist_step(u0: list, u1: list, u397: list, F) -> list:
    """Tính trạng thái MT19937 tiếp theo U_t từ U_{t-624} (u0), U_{t-623} (u1) và U_{t-227} (u397)."""
    x = u1[:31] + [u0[31]]
    xA = x[1:] + [F(0)]

    matrix_a = 0x9908B0DF
    for i in range(32):
        if (matrix_a >> i) & 1:
            xA[i] += x[0]

    return [a + b for a, b in zip(u397, xA)]


def solve_for_length(C: list[int], L: int, prefix: bytes | None = None) -> tuple[bytes, int] | None:
    """Thử giải tìm khóa độ dài L bytes. Trả về (flag_bytes, nullity) nếu hệ nhất quán."""
    F = PolynomialRing(GF(2), 8 * L, names="k")
    k = F.gens()
    k_to_idx = {var: idx for idx, var in enumerate(k)}

    C_bits = [int_to_bits(c, F) for c in C]

    K = []
    for t in range(len(C)):
        K_don = []
        for j in range(4):
            idx = (4 * t + j) % L
            K_don += k[8 * idx : 8 * idx + 8]
        K.append(K_don)

    W = [[c_bit + k_bit for c_bit, k_bit in zip(c_w, k_w)] for c_w, k_w in zip(C_bits, K)]
    U = [untemper(w) for w in W]

    eqs = []

    # 1. Ràng buộc ký tự ASCII in được (bit MSB = 0)
    for idx in range(L):
        eqs.append(k[8 * idx + 7])

    # 2. Ràng buộc prefix/suffix (nếu được truyền vào)
    if prefix is not None:
        known_bytes = {i: b for i, b in enumerate(prefix)}
        known_bytes[L - 1] = ord("}")
        for idx, val in known_bytes.items():
            if idx < L:
                for b in range(8):
                    eqs.append(k[8 * idx + b] + F((val >> b) & 1))

    # 3. 320 phương trình truy hồi từ 10 từ dư của MT19937 (t = 624 .. 633)
    for t in range(624, len(C)):
        u_next = twist_step(U[t - 624], U[t - 623], U[t - 227], F)
        eqs += [U[t][i] + u_next[i] for i in range(32)]

    M = Matrix(GF(2), len(eqs), 8 * L)
    v = vector(GF(2), len(eqs))
    for r, eq in enumerate(eqs):
        for var in eq.variables():
            M[r, k_to_idx[var]] = 1
        v[r] = eq.constant_coefficient()

    try:
        sol = M.solve_right(v)
    except ValueError:
        return None

    nullity = 8 * L - M.rank()
    flag_bytes = bytes(
        sum(int(sol[8 * idx + b]) << b for b in range(8))
        for idx in range(L)
    )
    return flag_bytes, nullity


def main() -> None:
    raw_b64 = Path("output.txt").read_text(encoding="utf-8")
    ct = base64.b64decode(raw_b64)
    print(f"[*] Ciphertext length: {len(ct)} bytes ({len(ct) // 4} words)")

    C = [int.from_bytes(ct[4 * t : 4 * t + 4], "little") for t in range(len(ct) // 4)]

    # Đợt 1: Không giả định prefix (giải chính xác mọi format cờ có độ dài L <= 45)
    print("[*] Đợt 1: Quét L = 6..46 (không ép prefix)...")
    for L in range(6, 47):
        res = solve_for_length(C, L, prefix=None)
        if res is not None:
            flag_bytes, nullity = res
            if all(32 <= b <= 126 for b in flag_bytes):
                print(f"[+] Tìm thấy Flag (L={L}, nullity={nullity}): {flag_bytes.decode('ascii')}")
                return

    # Đợt 2: Nếu cờ dài hơn 45 ký tự, thử thêm với các prefix phổ biến để bổ sung phương trình
    print("[*] Đợt 2: Quét L = 46..100 (có hỗ trợ prefix)...")
    for pref in [b"gctf{", b"GCTF{", b"CTF{", b"flag{", b"picoCTF{"]:
        for L in range(46, 100):
            res = solve_for_length(C, L, prefix=pref)
            if res is not None:
                flag_bytes, nullity = res
                print(f"[?] Hệ nhất quán tại L={L} (prefix={pref}, nullity={nullity}): {flag_bytes}")
                if nullity == 0 and all(32 <= b <= 126 for b in flag_bytes):
                    print(f"[+] Flag chính xác: {flag_bytes.decode('ascii')}")
                    return
# gctf{from_rand0m_!mpor+_n0+_s0_r4nd0m_af+3r_al1}

if __name__ == "__main__":
    main()

# %%