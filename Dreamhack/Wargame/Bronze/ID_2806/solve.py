#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from math import gcd

def main() -> None:
    a, b, enc = parsers('output.txt').values()
    key = gcd(a, b)
    flag = [chr(c ^ key) for c in enc]
    print(''.join(flag))

if __name__ == "__main__":
    main()
