import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from sage.all import EllipticCurve, GF

def decrypt_flag(shared_secret: int, iv_hex: str, ct_hex: str) -> bytes:
    """Đảo ngược encrypt_flag trong đề để giải mã cờ."""
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    iv = bytes.fromhex(iv_hex)
    ct = bytes.fromhex(ct_hex)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ct), 16)

def main() -> None:
    p = 310717010502520989590157367261876774703
    a, b = 2, 3
    E = EllipticCurve(GF(p), [a, b])
    G = E(179210853392303317793440285562762725654, 105268671499942631758568591033409611165)
    B = E(272640099140026426377756188075937988094, 51062462309521034358726608268084433317)
    Q = E(280810182131414898730378982766101210916, 291506490768054478159835604632710368904)

    iv_hex = "07e2628b590095a5e332d397b8a59aa7"
    ct_hex = "8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af"

    n0 = Q.log(G)
    shared_secret = int((n0 * B)[0])
    print(decrypt_flag(shared_secret, iv_hex, ct_hex).decode())
if __name__ == "__main__":
    main()