#!/usr/bin/env python3
from pwn import xor

def main() -> None:
    with open('output.txt') as f:
        ciphertext = bytes.fromhex(f.read().strip())
    print(xor(ciphertext, b'leak').decode())


if __name__ == "__main__":
    main()
