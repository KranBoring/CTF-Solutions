#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from Crypto.Util.Padding import unpad

io = remote("host3.dreamhack.games", 14022)

class Oracle(BaseSocketOracle):
    def cmd(self, number, **data):
        self.clear_banner()
        self.io.sendline(str(number).encode())
        if number == 1:
            self.io.sendlineafter(b">", data['cipher'].encode())
            self.io.sendlineafter(b">", data['mode'].encode())
            self.io.recvuntil(b"> ")
            return bytes.fromhex(self.io.recvline().strip().decode())
        else:
            self.io.recvuntil(b"> ")
            return bytes.fromhex(self.io.recvline().strip().decode())

def main() -> None:
    combo = ["DEE","DEE","DDD"]
    oracle = Oracle(io)
    flag = oracle.cmd(2)
    for mode in combo:
        data = {'cipher':flag.hex(), 'mode':mode}
        flag = oracle.cmd(1, **data)
    print(unpad(flag, 16).decode())

if __name__ == "__main__":
    main()
