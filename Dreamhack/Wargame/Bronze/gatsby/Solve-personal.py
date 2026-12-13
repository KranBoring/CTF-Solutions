#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import break_substitution_cipher

def main() -> None:
    data = open('MyNewBook.txt').read()
    message = break_substitution_cipher(data, known_map={'v':'e'})
    print(message)
if __name__ == "__main__":
    main()
