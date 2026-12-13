#!/usr/bin/env python3
from pwn import process, xor

joker = b"\x40\x53\x06\x03\x43\x52\x54"
key = b"023661d"

def main() -> None:
    password = xor(key, joker)
    io = process(["./chall1",password])
    print(io.recvall().decode())
    print(password)

if __name__ == "__main__":
    main()
