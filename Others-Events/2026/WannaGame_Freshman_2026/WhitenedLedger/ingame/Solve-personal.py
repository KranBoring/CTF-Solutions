#!/usr/bin/env python3
from json import load
import hashlib
from pwn import xor
from more_itertools import first_true
from Crypto.Util.number import long_to_bytes

M = 1 << 64
MASK = M - 1

STEPS = [
    ("add", 0x9E3779B97F4A7C15),
    ("xrs", 17),
    ("mul", 0x94D049BB133111EB),
    ("xrs", 31),
    ("mul", 0xBF58476D1CE4E5B9),
    ("xrs", 16),
    ("add", 0xDEADBEEFCAFEBABE),
]
INV_STEPS = STEPS[::-1]

def keystream(seed, i):
    data = seed.to_bytes(8, "big") + i.to_bytes(8, "big")
    return hashlib.sha256(data).digest()[:8]

def LE_int(b):
    return int.from_bytes(b, "little")

def H(x):
    for op, a in STEPS:
        if op == "add":
            x = (x + a) & MASK
        elif op == "mul":
            x = (x * a) & MASK
        else:
            x = (x ^ (x >> a)) & MASK
    return x


def inv_H(x):
    for op, a in INV_STEPS:
        if op == "add":
            x = (x - a) % M
        elif op == "mul":
            x = x * pow(a, -1, M) % M
        else:
            'x ^= x >> a'
            x ^= x >> a
            x ^= x >> (2*a)
            x ^= x >> (4*a)
            x ^= x >> (8*a)
    return x
def f(data):
    return H(LE_int(data))
def main() -> None:
    BANNER1 = b"GENESIS!"
    BANNER2 = b"BL0CK#00"
    data = load(open('ledger.json'))['blocks']
    print(f"len:{len(data)}")
    block1 = first_true(data, pred= lambda block: block['index'] == 1)
    block2 = first_true(data, pred= lambda block: block['index'] == 2)
    K = f(BANNER1) ^ int(block2['prev'], 16)
    seed = inv_H(int(block1['prev'], 16) ^ K)
   
    sorted_data = {}
    for block in data:
        print(block['index'])
        sorted_data[block['index']] = block['payload']
    print(f"len:{len(sorted_data)}")
    flag = b""
    for i in range(1, 20):
        kbytes = keystream(seed, i)
        payload = bytes.fromhex(sorted_data[i])[::-1]
        flag += xor(payload, kbytes)
        print(flag)
    print(flag)



if __name__ == "__main__":
    main()
