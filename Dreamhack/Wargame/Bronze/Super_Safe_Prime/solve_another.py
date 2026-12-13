#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import parsers
from gmpy2 import iroot
from math import isqrt

io = remote('host3.dreamhack.games', 20157)

def main() -> None:
    n, c = parsers(io.recvall().strip().decode()).values()
    p = int(iroot(n // 2, 4)[0])
    q = 2*p**3 + isqrt(p) * 2 + 1
    print(decrypt(c, fs=[q, p]))
if __name__ == "__main__":
    main()
