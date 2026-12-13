#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from pwn import xor

def main() -> None:
    f,g,e = parsers('output.txt', parse_hex=True).values()
    b = xor(f, g, e)
    print(b)

if __name__ == "__main__":
    main()
