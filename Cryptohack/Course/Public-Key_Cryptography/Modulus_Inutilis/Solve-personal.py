#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    n, e, ct = parsers('output.txt').values()
    flag = decrypt(ct=ct, e=e)
    print(flag)

if __name__ == "__main__":
    main()
