#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from hashlib import sha256, shake_256

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def long_to_bytes(n):
    if n == 0:
        return b"\x00"
    return n.to_bytes((n.bit_length() + 7) // 8, "big")

def main() -> None:
    moduli, remainders, nonce, ciphertext = parsers('output.txt', parse_hex=True).values()
    # Cách 1
    secret = int.from_bytes(sha256(b"lee-remainder-easy-key").digest()[:16], "big")
    flag = xor_bytes(ciphertext, shake_256(long_to_bytes(secret) + nonce).digest(len(ciphertext))).decode()
    print(flag)

    # Cách 2
    from sage.all import crt
    secret = crt(remainders, moduli)
    flag = xor_bytes(ciphertext, shake_256(long_to_bytes(secret) + nonce).digest(len(ciphertext))).decode()
    print(flag)

if __name__ == "__main__":
    main()
