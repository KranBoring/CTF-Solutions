#!/usr/bin/env python3
from pwn import remote,process
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from sage.all import factor

io = remote('host3.dreamhack.games', 10882)

class Oracle(BaseSocketOracle):
    def get_info(self):
        res = self.io.recvuntil(b">").strip().decode()
        return parsers(res).values()
    def send(self, data):
        self.io.sendline(str(data).encode())

def main() -> None:
    oracle = Oracle(io)
    for i in range(10):
        e, n ,c = oracle.get_info()
        oracle.send(decrypt(c, fs=[int(a) for a, _ in list(factor(n))], type=int))
    print(oracle.io.recvline().strip().decode())

if __name__ == "__main__":
    main()
