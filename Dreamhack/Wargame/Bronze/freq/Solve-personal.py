#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import break_substitution_cipher
from re import search
def main() -> None:
    print(
        break_substitution_cipher(open('cipher.txt').read())
    )


if __name__ == "__main__":
    main()
