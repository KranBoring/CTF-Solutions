#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import factorize_n
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    N, e, c = parsers('output.txt').values()
    print(factorize_n(N))


if __name__ == "__main__":
    main()
