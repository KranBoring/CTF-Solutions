#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import factorize_n_given_e_d_n, decrypt
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    n, e, ct = parsers('output.txt').values()
    


if __name__ == "__main__":
    main()
