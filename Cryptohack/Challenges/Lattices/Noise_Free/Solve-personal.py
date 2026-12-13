#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle
from ast import literal_eval
from sage.all import *

io = remote('socket.cryptohack.org', 13411)

q = 0x10001
FLAG = b"crypto{????????????????????????}"

def main() -> None:
    oracle = BaseSocketOracle(io)
    oracle.clear_banner()
    A = []
    b = []
    for _ in range(64):
        data = oracle.send_json({'option':'encrypt','message':0})
        A.append(literal_eval(data['A']))
        b.append(int(data['b']))
    A = Matrix(GF(q), A)
    b = vector(GF(q), b)
    s = A.inverse() * b
    A = []
    b = []
    for index in range(len(FLAG)):
        data = oracle.send_json({'option':'get_flag','index':index})
        A.append(literal_eval(data['A']))
        b.append(int(data['b']))
    A = Matrix(GF(q), A)
    b = vector(GF(q), b)
    flag = b - A * s
    print(''.join(chr(char) for char in flag))



if __name__ == "__main__":
    main()
