#!/usr/bin/env python3
from base64 import b64decode, b64encode
from pwn import remote, context
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from Crypto.Util.Padding import pad, unpad

io = remote('host3.dreamhack.games', 13926)

class Oracle(BaseSocketOracle):
    def get_text(self):
        data = b64decode(parsers(self.io.recvline().strip().decode())['test Command'])
        return data[:16], data[16:]
    def show_cipher(self, iv):
        self.io.sendafter(b":",b64encode(iv))
        self.io.sendafter(b":",b64encode(b"show"))
        return b64decode(parsers(self.io.recvline().strip().decode())['Ciphertext'])[16:]
    def send(self, data):
        self.io.sendafter(b":",b64encode(data))
        return self.io.recvline().strip().decode()
    def flag(self):
        print(self.io.recv().strip().decode())
        

def main() -> None:
    oracle = Oracle(io)
    iv, ct = oracle.get_text()
    show_block = oracle.show_cipher(ct[-32:-16])
    oracle.send(iv + ct[:-16] + show_block)
    oracle.flag()
if __name__ == "__main__":
    main()
