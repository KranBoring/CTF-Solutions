#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import factorize_n, decrypt
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    e, n, c = parsers('output.txt').values()
    print(decrypt(c, fs=factorize_n(n)))
if __name__ == "__main__":
    main()
