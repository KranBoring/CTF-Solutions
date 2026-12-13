#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import morse_code
from CTF_Crypto_Attack.Util import magical_decode

def main() -> None:
    f = open('morse.txt')
    flag = ""
    for line in f:
        flag += morse_code(line, mode='d', dot=' ', dash='\t', letter_sep='|')[0]
    print(magical_decode(flag))


if __name__ == "__main__":
    main()
