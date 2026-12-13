#!/usr/bin/env python3
from json import load
import hashlib
from pwn import xor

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



def H(x):
    for op, a in STEPS:
        if op == "add":
            x = (x + a) % M
            print(f"inv +: {(x - a) % M}")
        elif op == "mul":
            x = (x * a) & MASK
            print(f"inv *: {x * pow(a, -1, M) % M}")
        else:
            x = (x ^ (x >> a)) % M
            print(f"inv xrs: {(x ^ (x >> a)) % M}")
        print(f"{op}, {a}, {x}")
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

def keystream(seed, i):
    data = seed.to_bytes(8, "big") + i.to_bytes(8, "big")
    return hashlib.sha256(data).digest()[:8]

def main() -> None:
    data = load(open('ledger.json'))['blocks']
    seed = inv_H(int(data[0]['prev'], 16))
    flag = b""
    for block in data:
        payload = bytes.fromhex(block['payload'])
        i = int(block['index'])
        kbytes = keystream(seed, i)
        flag += xor(payload, kbytes)
    print(flag)


if __name__ == "__main__":
    main()
