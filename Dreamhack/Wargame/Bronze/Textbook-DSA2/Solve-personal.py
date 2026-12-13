#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from pwn import remote
from ast import literal_eval
from Crypto.Util.number import bytes_to_long, long_to_bytes

io = remote("host3.dreamhack.games", 8314)

class Oracle(BaseSocketOracle):
    def generate(self):
        self.io.recvuntil(b"Welcome to dream's DSA server", drop=True)
    def sign(self, m):
        self.clear_banner()
        self.io.sendline(b"1")
        self.io.sendlineafter(b":", m.hex().encode())
        return literal_eval(self.io.recvline().strip().decode())
    def verify(self, **data):
        self.clear_banner()
        self.io.sendline(b"2")
        self.io.sendlineafter(b":", data['m'].hex().encode())
        self.io.sendlineafter(b":", f"{data['r']}, {data['s']}")
        return self.io.recvline_startswith(b"b\'", drop=True).strip().decode()
    def get_info(self):
        self.clear_banner()
        self.io.sendline(b"3")
        return parsers(self.io.recv().strip().decode())
    def cmd(self, number, **data):
        if number == 1:
            return self.sign(data['message'])
        elif number == 2:
            return self.verify(**data)
        else:
            return self.get_info()
def main() -> None:
    oracle = Oracle(io)
    oracle.generate()
    p, q, g, y, token = oracle.cmd(3).values()
    token_reduce = long_to_bytes(bytes_to_long(token) % q)
    r, s = oracle.cmd(1, message=token_reduce)
    flag = oracle.cmd(2, m=token, r=r, s=s)
    print(flag)
if __name__ == "__main__":
    main()
