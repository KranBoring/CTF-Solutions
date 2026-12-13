#!/usr/bin/env python3
from math import gcd
from CTF_Crypto_Attack.Util import parsers, show_flags
from CTF_Crypto_Attack.RSA import decrypt

def main() -> None:
    n1,n2,e1,e2,c = parsers('output.txt').values()
    p = gcd(n1, n2)
    q, r = n1 // p, n2 // p
    print(q, p ,r)
    show_flags(decrypt(decrypt(c, fs=[p, r], e=e2, type=int), fs=[p, q], e=e1, type=bytes), 'W1')
    
if __name__ == "__main__":
    main()
