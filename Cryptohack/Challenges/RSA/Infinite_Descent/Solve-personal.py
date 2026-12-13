#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import factorize_n, decrypt
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    data = parsers('output.txt')
    factors = factorize_n(data['n'])
    print(decrypt(**data, fs=factors))
if __name__ == "__main__":
    main()
