#!/usr/bin/env python3
from CTF_Crypto_Attack.Hash import new
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers, show_flags
from pwn import remote

io = remote('host3.dreamhack.games', 13975)

goal = b'I am your admin'

class Oracle(BaseSocketOracle):
    def get_sig(self):
        return parsers(self.io.recvline().strip().decode())['HMAC("Dreamhack")']
    def send(self, data):
        self.io.sendlineafter(b':', data)


def main() -> None:
    oracle = Oracle(io)
    signature = oracle.get_sig()
    md5 = new('md5')
    new_data, new_sig = md5.extension(500, b"Dreamhack", goal, signature)
    oracle.send(new_data.hex().encode())
    oracle.send(new_sig.encode())
    show_flags(oracle.io.recvall().decode())
    


if __name__ == "__main__":
    main()
