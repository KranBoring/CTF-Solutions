#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from CTF_Crypto_Attack.RSA import decrypt

def main() -> None:
    n, e, ct = parsers('output.txt').values()
    flag = decrypt(ct, n=n)
    print(flag)
if __name__ == "__main__":
    main()
