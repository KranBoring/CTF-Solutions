#!/usr/bin/env python3
from hashlib import sha256, shake_256
from random import Random

M = 79228162514264337593667407189
m = [536870923, 536871931, 536872957, 536873959, 536874991, 536876009, 536877013, 536878049, 536879059, 536880071, 536881087, 536882239]
d = 47893489367115774634385277346838405874917158424435934
tau = M // 8 - 1337
rng = Random(828927513140)
moduli = [M * x for x in m]
ciphertext = bytes.fromhex('c4ddba62480ea46eb1cb408f133cbb9b8877c5826af422a988255d734df5a6695c6f1df021d3284a83cd79bd53f0e0')

def circular_distance(a, b, M):
    d = (a - b) % M
    if d > M // 2:
        d -= M
    return d
def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def long_to_bytes(n):
    if n == 0:
        return b"\x00"
    return n.to_bytes((n.bit_length() + 7) // 8, "big")

while True:
    Q1 = rng.randrange(1, d - 1)
    Q2 = rng.randrange(1, d - 1)
    if Q1 == Q2:
        continue
    ok = True
    for mod in m:
        a = Q1 % mod
        b = Q2 % mod
        if min(a, mod - 1 - a, b, mod - 1 - b) < 64:
            ok = False
            break
    if ok:
        break

nonce = bytes.fromhex("b16b00b5cafef00d")
qmin, qmax = sorted((Q1, Q2))
key = sha256(long_to_bytes(qmin) + b"|" + long_to_bytes(qmax)).digest()
flag = xor_bytes(ciphertext, shake_256(key + nonce).digest(len(ciphertext)))

def main() -> None:
    print(flag.decode())


if __name__ == "__main__":
    main()
