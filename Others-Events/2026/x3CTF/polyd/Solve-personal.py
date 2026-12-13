#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    N, coeffs, polyd, ct = parsers('output.txt', parse_hex=True).values()
    print(N.bit_length())
    print((-(polyd * 0x10001 ** 9) % N + 1).bit_length())

if __name__ == "__main__":
    main()
