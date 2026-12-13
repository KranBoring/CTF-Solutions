#!/usr/bin/env python3
import hashlib
import json
import os
import random


def read_flag():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flag.txt")
    if not os.path.exists(path):
        raise SystemExit("flag.txt is not distributed to players.")
    with open(path) as f:
        return f.read().strip()


#FLAG = read_flag()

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

BANNER1 = b"GENESIS!"
BANNER2 = b"BL0CK#00"


def H(x):
    for op, a in STEPS:
        if op == "add":
            x = (x + a) & MASK
        elif op == "mul":
            x = (x * a) & MASK
        else:
            x = (x ^ (x >> a)) & MASK
    return x


def keystream(seed, i):
    data = seed.to_bytes(8, "big") + i.to_bytes(8, "big")
    return hashlib.sha256(data).digest()[:8]


def LE_int(b):
    return int.from_bytes(b, "little")


def main():
    rng = random.SystemRandom()
    K = rng.getrandbits(64)
    seed = rng.getrandbits(64)

    BLOCK_COUNT = 20
    TAMPER_INDEX = 7
    FLAG_CHUNKS = BLOCK_COUNT - 2 - 1

    flag_bytes = FLAG.encode()
    padded = flag_bytes + b"\x00" * (FLAG_CHUNKS * 8 - len(flag_bytes))
    flag_chunks = [padded[i:i + 8] for i in range(0, FLAG_CHUNKS * 8, 8)]

    plaintext = {1: BANNER1, 2: BANNER2}
    for j, c in enumerate(flag_chunks, start=3):
        plaintext[j] = c

    indices = sorted(plaintext)

    def prev_of(i):
        if i == 1:
            return H(seed) ^ K
        return H(LE_int(plaintext[i - 1])) ^ K

    blocks = []
    for i in indices:
        kbytes = keystream(seed, i)
        xored = bytes(a ^ b for a, b in zip(plaintext[i], kbytes))
        blocks.append({
            "index": i,
            "prev": f"{prev_of(i):016x}",
            "payload": xored[::-1].hex(),
            "self": f"{H(i):016x}",
        })

    blocks.append({
        "index": TAMPER_INDEX,
        "prev": f"{rng.getrandbits(64):016x}",
        "payload": rng.getrandbits(64).to_bytes(8, "big").hex(),
        "self": f"{rng.getrandbits(64):016x}",
    })

    rng.shuffle(blocks)

    with open("ledger.json", "w") as f:
        json.dump({"blocks": blocks}, f, indent=2)

    print(f"[gen2] wrote {len(blocks)} blocks for flag of {len(flag_bytes)} bytes")


if __name__ == "__main__":
    main()
