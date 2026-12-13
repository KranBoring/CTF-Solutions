#!/usr/bin/env python3
from random import Random
from CTF_Crypto_Attack.Util import BaseSocketOracle
from ast import literal_eval
from pwn import remote

io = remote('host3.dreamhack.games', 11056)

mask = 0xdeaddeadbeefbeefcafecafe13371337DEFACED0DEFACED0

def untemper(y):
    res = [(y >> i) & 1 for i in range(32)]
    for i in range(31, -1, -1):
        if i + 18 < 32:
            res[i] ^= res[i + 18]
    for i in range(32):
        if i >= 15 and ((0xefc60000 >> i) & 1):
            res[i] ^= res[i - 15]
    for i in range(32):
        if i >= 7 and ((0x9d2c5680 >> i) & 1):
            res[i] ^= res[i - 7]
    for i in range(31, -1, -1):
        if i + 11 < 32:
            res[i] ^= res[i + 11]
    return sum(bit << i for i, bit in enumerate(res))

class Oracle(BaseSocketOracle):
    def get_randn(self):
        return self.r.randint(0, 0xfffffffe)
    def verify_and_recover_state(self):
        res = []
        for i in range(104):
            self.io.sendlineafter(b">", b"2")
            self.io.recvuntil(b":")
            y = int(literal_eval(self.io.recvline().strip().decode()))
            y_real = y ^ mask
            for _ in range(6):
                res.append(y_real & 0xffffffff)
                y_real >>= 32
            self.io.sendlineafter(b">", str(y).encode() if i == 103 else b"1")
        res_un = [untemper(y) for y in res]
        self.r = Random()
        self.r.setstate((3, (*res_un, 624), None))
    def moneyyyyy(self):
        curr_money = 500
        for _ in range(26):
            self.io.sendlineafter(b">", b"1")
            self.io.sendlineafter(b"?", str(curr_money).encode())
            self.io.sendlineafter(b">", str(self.get_randn() % 5 + 1).encode())
            curr_money *= 2
    def flag(self):
        self.io.sendlineafter(b">", b"3")
        self.io.recvline()
        return self.io.recvline().strip().decode()

def main() -> None:
    oracle = Oracle(io)
    oracle.verify_and_recover_state()
    oracle.moneyyyyy()
    flag = oracle.flag()
    print(flag)

if __name__ == "__main__":
    main()
