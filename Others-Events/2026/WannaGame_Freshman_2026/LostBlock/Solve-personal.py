#!/usr/bin/env python3
from json import load
from pwn import xor
from gen import M, STEPS, keystream
from CTF_Crypto_Attack.Util import show_flags

INV_STEPS = STEPS[::-1]

def inv_H(x):
    for op, a in INV_STEPS:
        if op == "add":
            x = (x - a) % M
        elif op == "mul":
            x = x * pow(a, -1, M) % M
        else:
            x ^= x >> a
            x ^= x >> (2*a)
            x ^= x >> (4*a)
            x ^= x >> (8*a)
    return x

def main() -> None:
    data = load(open('ledger.json'))['blocks']
    seed = inv_H(int(data[0]['prev'], 16))
    flag = b""
    for block in data:
        payload = bytes.fromhex(block['payload'])
        i = block['index']
        kbytes = keystream(seed, i)
        flag += xor(payload, kbytes)
    show_flags(flag, "W1")

if __name__ == "__main__":
    main()
