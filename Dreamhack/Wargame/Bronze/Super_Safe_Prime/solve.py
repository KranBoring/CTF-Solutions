#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import parsers
from gmpy2 import iroot
from math import isqrt

io = remote('host3.dreamhack.games', 20157)

def f(x):
    return x * (2 * x**3 + 2 * isqrt(x) + 1)

def find_p(n):
    lo, hi = 1 << 511, (1 << 512)
    while lo <= hi:
        mid = (lo + hi) >> 1
        val = f(mid)
        if val == n:
            return mid
        if val < n:
            lo = mid + 1
        else:
            hi = mid - 1

def main() -> None:
    n, c = parsers(io.recvall().strip().decode()).values()
    p = find_p(n)
    q = 2*p**3 + isqrt(p) * 2 + 1
    print(decrypt(c, fs=[q, p]))
if __name__ == "__main__":
    main()
