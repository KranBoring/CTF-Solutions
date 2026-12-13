#!/usr/bin/env python3
from CTF_Crypto_Attack import Util
from pwn import remote
from sage.all import *
from ast import literal_eval
from hashlib import sha1
from Crypto.Util.number import bytes_to_long

io = remote('host3.dreamhack.games', 16570)

class Oracle(Util.BaseSocketOracle):
    def cmd(self, number):
        self.io.sendlineafter(b"[3] Get Info\n", str(number).encode())

    def send_data(self, byte: bytes):
        self.io.sendlineafter(b":", byte.hex().encode())
        
    def get_info(self):
        self.cmd(3)
        data = b''.join(self.io.recvline() for _ in range(5))
        return Util.parsers(data.decode())

    def sign(self, byte):
        self.cmd(1)
        self.send_data(byte)
        return literal_eval(self.io.recvline().strip().decode())

    def verify(self, byte, r, s):
        self.cmd(2)
        self.send_data(byte)
        self.io.sendlineafter(b":", f"{r}, {s}".encode())
        self.io.recvline()
        return self.io.recvline().strip().decode()

def main() -> None:
    oracle = Oracle(io)
    m1, m2 = b'\x00', b'\x01'
    p, q, g, y, token = oracle.get_info().values()
    r1, s1 = oracle.sign(m1)
    r2, s2 = oracle.sign(m2)
    h1, h2 = bytes_to_long(sha1(m1).digest()), bytes_to_long(sha1(m2).digest())
    R = PolynomialRing(GF(q), 'x', order='lex')
    x = R.gen()
    eq1 = r1 * x**2 + h1 * x - s1
    eq2 = r2 * x**2 + h2 * x - s2
    x0 = int(eq1.gcd(eq2).roots()[0][0])
    h_token = bytes_to_long(sha1(token).digest())
    s_token = (r1 * x0**2 + h_token * x0) % q
    Util.show_flags(oracle.verify(token, r1, s_token), 'DH')

if __name__ == "__main__":
    main()
