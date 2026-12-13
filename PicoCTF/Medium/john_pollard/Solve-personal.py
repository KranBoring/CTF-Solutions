#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import factorize_n, decrypt
from Crypto.PublicKey import RSA

def main() -> None:
    with open("cert") as f:
        data = RSA.importKey(f.read())
    N = data.n
    e = data.e
    factors = factorize_n(N)
    print(*factors)
if __name__ == "__main__":
    main()