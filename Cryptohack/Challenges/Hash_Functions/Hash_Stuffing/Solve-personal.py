#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from source import pad
from re import search

io = remote('socket.cryptohack.org', 13405)

goal = b"Hello, I am your admin!"

class Oracle(BaseSocketOracle):
    def send_data(self, m1, m2):
        self.clear_banner()
        return self.send_json({'m1':m1.hex(), 'm2':m2.hex()})

def main() -> None:
    oracle = Oracle(io)
    m1 = goal
    m2 = pad(goal)
    flag = search(r"crypto\{[\x20-\x7e]+\}",oracle.send_data(m1, m2)['flag']).group(0)
    print(flag)

if __name__ == "__main__":
    main()
