#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import decrypt, wiener
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    data = parsers('output.txt')
    d, *factors = wiener(**data)
    flag = decrypt(**data, d=d)
    print(flag)

if __name__ == "__main__":
    main()
