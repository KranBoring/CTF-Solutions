#!/usr/bin/env python3
from misty1 import Misty1
from Crypto.Util.number import bytes_to_long
import string

ciphertext = bytes.fromhex('792c6cfd902bbed9')
base = b"\xff" * 13
valid = frozenset(bytes(range(0x20, 0x7f)))

def main() -> None:
    for i in range(1 << 20):
        key = base + (bytes_to_long(b"\xf0\x00\x00") + i).to_bytes(3, 'big')
        flag = Misty1(key).decrypt_block(ciphertext)
        if all(c in valid for c in flag):
            print(flag.decode())


if __name__ == "__main__":
    cipher = Misty1(base + (bytes_to_long(b"\xf0\x00\x00")).to_bytes(3, 'big'))
    assert cipher.decrypt_block(cipher.encrypt_block(b"TestFlag")) == b"TestFlag"
    main()
