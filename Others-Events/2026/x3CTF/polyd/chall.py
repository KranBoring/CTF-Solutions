from Crypto.Util.number import getPrime
from secrets import randbits

p, q = getPrime(1024), getPrime(1024)
N = p * q
phi = (p - 1) * (q - 1)

e = 0x10001
d = pow(e, -1, phi)

DEG = 10
HIDDEN = [-1, -2, -3]

coeffs = [randbits(470) for _ in range(DEG)]
polyd = sum([coeffs[i] * pow(d, i, phi) for i in range(DEG)]) % phi

for i in HIDDEN:
    coeffs[i] = "REDACTED"

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from hashlib import sha256

flag = open("flag.txt").read()

cipher = AES.new(
    key=sha256(
        (str(sorted([p, q]))).encode(),
    ).digest(),
    mode=AES.MODE_ECB,
)
ct = cipher.encrypt(pad(flag.encode(), 16)).hex()

open("output.txt", "w").write(f"""\
{N = }
{coeffs = }
{polyd = }
ct = {ct}
""")
