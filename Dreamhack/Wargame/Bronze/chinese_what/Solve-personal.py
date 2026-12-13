#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from sage.all import crt
from Crypto.Util.number import long_to_bytes

def main() -> None:
    data = parsers('output.txt')
    p = [data[f"p{i}"] for i in range(1, 4)]
    c = [data[f"c{i}"] for i in range(1, 4)]
    print(long_to_bytes(int(crt(c, p))))

if __name__ == "__main__":
    main()
