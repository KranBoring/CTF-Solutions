#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from Crypto.Util.number import long_to_bytes

def main() -> None:
    n, e, ct = parsers('output.txt').values()
    print(long_to_bytes(ct).decode())


if __name__ == "__main__":
    main()
