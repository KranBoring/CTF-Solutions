#!/usr/bin/env python3
from Crypto.Util.number import bytes_to_long
from CTF_Crypto_Attack.Util import parsers, show_flags
from gmpy2 import iroot
from math import gcd

def main() -> None:
    n, e, c = parsers('output.txt').values()
    n_bytes = n.to_bytes(192, 'big')
    print(n_bytes)
    pr, qq, rp = list(map(bytes_to_long, [n_bytes[:64], n_bytes[64:128], n_bytes[128:]]))
    print(gcd(pr, rp))
    print(iroot(qq, 2))



if __name__ == "__main__":
    main()
