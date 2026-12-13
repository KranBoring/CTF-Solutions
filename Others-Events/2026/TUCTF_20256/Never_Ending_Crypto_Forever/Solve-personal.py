#!/usr/bin/env python3
from string import ascii_uppercase

from more_itertools import divide, roundrobin
from pwn import remote

from CTF_Crypto_Attack.Symmetric import morse_code
from CTF_Crypto_Attack.Util import BaseSocketOracle

io = remote("chal.tuctf.com", 30002)

class Oracle(BaseSocketOracle):
    def send_text(self, number, data):
        self.io.sendlineafter(b"What level? ", str(number).encode())
        self.io.sendlineafter(b"Give me text:", data.encode())
        self.io.recvuntil(b"encrypted is ")
        return self.io.recvline().strip().decode()

    def pass_chall(self, func):
        self.io.recvuntil(b"Decrypt")
        ans = func(self.io.recvline().strip().decode())
        self.io.sendline(ans.encode())


def main() -> None:
    oracle = Oracle(io)

    #---------------------------------------------------------#
    #chall 0
    _ = oracle.send_text(0, ascii_uppercase)
    for _ in range(30):
        oracle.pass_chall(lambda p: morse_code(p, mode="d"))
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 1
    enc = oracle.send_text(1, ascii_uppercase)
    table = str.maketrans(morse_code(enc, mode="d"), ascii_uppercase)
    for _ in range(30):
        oracle.pass_chall(lambda p: morse_code(p, mode="d").translate(table))
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 2
    _ = oracle.send_text(2, ascii_uppercase)

    def func(p: str) -> str:
        pt = divide(3, morse_code(p, mode="d"))
        return "".join(roundrobin(*pt))

    for _ in range(30):
        oracle.pass_chall(func)
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 3
    enc = oracle.send_text(3, ascii_uppercase)
    table = str.maketrans(morse_code(enc, mode="d"), ascii_uppercase)
    for _ in range(30):
        oracle.pass_chall(lambda p: morse_code(p, mode="d").translate(table))
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 4
    enc = oracle.send_text(4, ascii_uppercase)
    new_sub = func(enc)
    table1 = str.maketrans(new_sub, ascii_uppercase)

    def func1(p: str) -> str:
        p = func(p)
        return p.translate(table1)

    for _ in range(30):
        oracle.pass_chall(func1)
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 5
    sub5 = "".join(char * 7 for char in ascii_uppercase)
    enc = morse_code(oracle.send_text(5, sub5), mode="d")
    tables = [dict(zip(enc[r::7], ascii_uppercase)) for r in range(7)]

    def func5(p: str) -> str:
        pt = morse_code(p, mode="d")
        return "".join(tables[i % 7].get(ch, ch) for i, ch in enumerate(pt))

    for _ in range(30):
        oracle.pass_chall(func5)
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 6
    
    enc = func(oracle.send_text(6, ascii_uppercase))
    table = str.maketrans(enc, ascii_uppercase)
    
    def func6(p: str):
        pt = func(p)
        return pt.translate(table)

    for _ in range(30):
        oracle.pass_chall(func6)
    #---------------------------------------------------------#

    #---------------------------------------------------------#
    #chall 7
    sub7 = "".join(char * 8 for char in ascii_uppercase)
    enc = func(oracle.send_text(7, sub7))
    tables = [dict(zip(enc[r::8], ascii_uppercase)) for r in range(8)]

    def func7(p: str) -> str:
        pt = func(morse_code(p, mode="d"))
        return "".join(tables[i % 8].get(ch, ch) for i, ch in enumerate(pt))
    
    for _ in range(30):
        oracle.pass_chall(func7)

    oracle.io.interactive()


if __name__ == "__main__":
    main()