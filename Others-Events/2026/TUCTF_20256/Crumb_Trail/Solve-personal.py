#!/usr/bin/env python3
from Crypto.Cipher import AES

def main() -> None:
    key = bytes.fromhex("0f04be8032d87f4b4084e12b2c82300c")
    with open('flag.enc','rb') as f:
        cipher = f.read()
        print(AES.new(key, AES.MODE_ECB).decrypt(cipher))

if __name__ == "__main__":
    main()
