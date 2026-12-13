#!/usr/bin/env python3
from more_itertools import first_true
from CTF_Crypto_Attack.RSA import factorize_n_given_phi, rsa_roots_crt
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    n, c = parsers('output.txt').values()
    fs = factorize_n_given_phi(n, n - 1)
    print(first_true(rsa_roots_crt(c, e=6, factors=fs, type=bytes), pred= lambda p: b'x3c{' in p)) 
if __name__ == "__main__":
    main()
