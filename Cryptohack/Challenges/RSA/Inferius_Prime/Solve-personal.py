#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from CTF_Crypto_Attack.RSA import factorize_n, decrypt

def main() -> None:
    data = parsers('output.txt')
    flag = decrypt(**data, fs=factorize_n(data['n']))
    print(flag)
    
if __name__ == "__main__":
    main()
