#!/usr/bin/env python3
from base64 import b64decode
from prob2 import box
from CTF_Crypto_Attack.Symmetric import affine_cipher

STD_TABLE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
MY_TABLE  = STD_TABLE[::-1]

def wrap(data):
    return bytes([((b - 37) * pow(13, -1, 256)) % 256 for b in data])

def main() -> None:
    data = open('output.txt').read()
    table = str.maketrans(MY_TABLE, STD_TABLE)
    decoded = b64decode(data.translate(table))
    cipher = box(decoded)
    flag = wrap(cipher)
    print(flag.decode())

if __name__ == "__main__":
    main()
