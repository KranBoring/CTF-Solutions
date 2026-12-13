#!/usr/bin/env python3
from json import load
from pwn import xor # pip install pwntools
from more_itertools import first_true # pip install more_itertools
from gen import keystream, LE_int, H, M, STEPS, BANNER1
from re import search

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

def f(data):
    return H(LE_int(data))

def main() -> None:
    data = load(open('ledger.json'))['blocks']
    block1 = first_true(data, pred= lambda block: block['index'] == 1)
    block2 = first_true(data, pred= lambda block: block['index'] == 2)
    sorted_data = {}
    for block in data:
        sorted_data[block['index']] = block['payload']
    K = f(BANNER1) ^ int(block2['prev'], 16)
    seed = inv_H(int(block1['prev'], 16) ^ K)

    flag = b""
    for i in range(1, 20):
        kbytes = keystream(seed, i)
        payload = bytes.fromhex(sorted_data[i])[::-1]
        flag += xor(payload, kbytes)
    print(
        search(
            r"W1\{[\x20-\x7e]+\}".encode(),
            flag
        ).group(0).decode()
    )

if __name__ == "__main__":
    main()
