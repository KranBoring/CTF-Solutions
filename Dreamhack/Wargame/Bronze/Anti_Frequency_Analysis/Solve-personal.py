#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import break_substitution_cipher

def main() -> None:
    data = open('flag.txt.enc').read()
    print(break_substitution_cipher(data, known_map={'j':'w', 'v':'p'}))
if __name__ == "__main__":
    main()
