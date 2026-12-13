#!/usr/bin/env python3
from CTF_Crypto_Attack.PRNG import crack_lcg_params
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle

m = 4294967291

io = remote("host3.dreamhack.games", 23298)
class Oracle(BaseSocketOracle):
    def get_state(self):
        x1, x2, x3, x4 = list(map(int, [self.io.recvline().strip().decode() for _ in range(4)]))
        return x1, x2, x3, x4

class LCG:
    def __init__(self, seed: int, a: int, b: int, m: int):
        self.x = seed
        self.a = a
        self.b = b
        self.m = m

    def next(self) -> int:
        self.x = (self.a * self.x + self.b) % self.m
        return self.x
    
def main() -> None:
    oracle = Oracle(io)
    x1, x2, x3, x4 = oracle.get_state()
    a, b = crack_lcg_params(x1, x2, x3, m)
    lcg = LCG(seed=x4, a=a, b=b, m=m)
    for _ in range(4):
        oracle.io.sendline(str(lcg.next()).encode())
    print(oracle.io.recvline().strip().decode())

if __name__ == "__main__":
    main()
