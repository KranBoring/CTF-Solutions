#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers, show_flags
from pwn import remote
from Crypto.Util.number import long_to_bytes

io = remote('host3.dreamhack.games', 23027)

class Oracle(BaseSocketOracle):
    def cmd(self, number):
        self.io.sendlineafter(b"[3] Get info\n", str(number).encode())

    def read_data(self, bytes):
        self.io.sendlineafter(b":", bytes.hex().encode())
        return int(self.io.recvline().strip().decode())
    
    def get_info(self):
        self.cmd(3)
        data = '\n'.join([self.io.recvline().strip().decode() for _ in range(3)])
        return parsers(data)

    def encrypt(self, bytes):
        self.cmd(1)
        return self.read_data(bytes)

    def decrypt(self, bytes):
        self.cmd(2)
        return self.read_data(bytes)


def main() -> None:
    oracle = Oracle(io)
    n, e, ct = oracle.get_info().values()
    enc2 = oracle.encrypt(b'\x02')
    flag = long_to_bytes(oracle.decrypt(long_to_bytes((enc2 * ct) % n)) // 2)
    show_flags(flag, prefix='DH')
    
if __name__ == "__main__":
    main()
