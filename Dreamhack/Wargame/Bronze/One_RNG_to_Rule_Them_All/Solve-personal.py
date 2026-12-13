#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from CTF_Crypto_Attack.PRNG import crack_lcg_unknown_modulus
from CTF_Crypto_Attack.RSA import decrypt

def main() -> None:
    data = parsers('output.txt')
    


if __name__ == "__main__":
    main()
