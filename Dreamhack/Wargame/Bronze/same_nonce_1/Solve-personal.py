#!/usr/bin/env python3
from operator import xor
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle
from base64 import b64encode, b64decode
from itertools import starmap

io = remote("host3.dreamhack.games", 20458)

class Oracle(BaseSocketOracle):
    def send(self, data):
        self.io.sendlineafter(b">>", b"1")
        self.io.sendlineafter(b":", b64encode(data))
        return b64decode(self.io.recvline().strip())
    def cipher(self):
        self.io.sendlineafter(b">>", b"2")
        return b64decode(self.io.recvline().strip())
def main() -> None:
    oracle = Oracle(io)
    data = b'\x00' * 100
    keystream = oracle.send(data)
    ciphertext = oracle.cipher()
    print(
        bytes(
            starmap(
                xor, zip(ciphertext, keystream)
            )
        ).decode()
    )


if __name__ == "__main__":
    main()
