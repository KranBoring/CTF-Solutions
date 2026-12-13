#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers, show_flags
from pwn import xor

def main() -> None:
    f,g,e = parsers('output.txt', parse_hex=True).values()
    b = xor(f, g, e)
    show_flags(b, 'W1')

if __name__ == "__main__":
    main()
