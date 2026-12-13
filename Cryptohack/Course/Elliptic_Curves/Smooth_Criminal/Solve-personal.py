from __future__ import annotations

from functools import cache
import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from sage.all import EllipticCurve, GF, crt, discrete_log, factor

@cache
def ec_pohlig_hellman(G, Q) -> int:
    """Giải ECDLP tìm n0 (mod ord(G)) sao cho Q = [n0]G bằng Pohlig–Hellman."""
    order = int(G.order())
    remainders: list[int] = []
    moduli: list[int] = []

    for q, e in factor(order):
        q, e = int(q), int(e)
        # TODO 1: Tạo điểm cơ sở gamma có bậc đúng bằng q từ G
        gamma = (order // q) * G

        x_k = 0
        for k in range(e):
            # TODO 2: Bóc phần nghiệm x_k đã biết ra khỏi Q rồi chiếu xuống nhóm con bậc q để được điểm H_k
            H_k = (order // (q ** (k + 1))) * (Q - x_k * G)
            # TODO 3: Giải DLP tìm chữ số d_k trong [0, q - 1] từ (H_k, gamma) bằng discrete_log(..., operation="+")
            d_k = discrete_log(H_k, gamma, ord=q, operation="+")
            # TODO 4: Cập nhật x_k với chữ số d_k vừa tìm được
            x_k += int(d_k) * (q ** k)
            pass
        remainders.append(x_k)
        moduli.append(q ** e)
        # TODO 5: Lưu mảnh nghiệm x_k và modulo q**e vào remainders, moduli
    return int(crt(remainders, moduli))
    # TODO 6: Dùng crt(remainders, moduli) ghép nghiệm và trả về int


def decrypt_flag(shared_secret: int, iv_hex: str, ct_hex: str) -> bytes:
    """Đảo ngược encrypt_flag trong đề để giải mã cờ."""
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    iv = bytes.fromhex(iv_hex)
    ct = bytes.fromhex(ct_hex)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ct), 16)
    # TODO 7: Dẫn xuất 16-byte AES key từ shared_secret bằng SHA-1 (khớp nguồn đề)
    # TODO 8: Giải mã AES-CBC với iv_hex, ct_hex và unpad(..., 16)


def main() -> None:
    p = 310717010502520989590157367261876774703
    a, b = 2, 3

    E = EllipticCurve(GF(p), [a, b])
    G = E(179210853392303317793440285562762725654, 105268671499942631758568591033409611165)
    B = E(272640099140026426377756188075937988094, 51062462309521034358726608268084433317)
    Q = E(280810182131414898730378982766101210916, 291506490768054478159835604632710368904)

    iv_hex = "07e2628b590095a5e332d397b8a59aa7"
    ct_hex = "8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af"

    # TODO 9: In ra B.order() so với G.order() để kiểm tra ảnh hưởng của cofactor
    n0 = ec_pohlig_hellman(G, Q)
    print(n0)

    # TODO 10: Duyệt các ứng viên n = n0 + k * ord(G) (với n <= p),
    # tính shared_secret = int((n * B)[0]) rồi gọi decrypt_flag(...)
    shared_secret = int((n0 * B)[0])
    print(decrypt_flag(shared_secret, iv_hex, ct_hex))
if __name__ == "__main__":
    main()