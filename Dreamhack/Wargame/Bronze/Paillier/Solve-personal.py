#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from pwn import remote
from Crypto.Util.number import long_to_bytes

io = remote('host3.dreamhack.games', 22418)

class Oracle(BaseSocketOracle):
    def get_data(self):
        data = b""
        for i in range(3):
            data += self.io.recvline()
        return parsers(data.decode())
    def send_message(self, data):
        self.io.sendlineafter(b":", data.encode())
        return int(self.io.recvline().strip().decode())

def main() -> None:
    oracle = Oracle(io)
    n, g, ct = oracle.get_data().values()
    enc = oracle.send_message('\x00')
    flag = ((ct * pow(enc, -1, n ** 2)) % (n ** 2) - 1) // n
    print(long_to_bytes(flag).decode())


if __name__ == "__main__":
    main()
