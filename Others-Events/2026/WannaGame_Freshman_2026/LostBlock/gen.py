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


def main():
    rng = random.SystemRandom()
    seed = rng.getrandbits(64)

    BLOCK_COUNT = 20
    TOTAL_BYTES = BLOCK_COUNT * 8

    flag_bytes = FLAG.encode()
    padded = flag_bytes + b"\x00" * (TOTAL_BYTES - len(flag_bytes))
    chunks = [padded[i:i + 8] for i in range(0, TOTAL_BYTES, 8)]

    blocks = []
    for i, chunk in enumerate(chunks, start=1):
        kbytes = keystream(seed, i)
        payload = bytes(a ^ b for a, b in zip(chunk, kbytes))

        if i == 1:
            prev = H(seed)
        else:
            prev = H(int(blocks[-1]["payload"], 16))

        blocks.append({
            "index": i,
            "prev": f"{prev:016x}",
            "payload": payload.hex(),
        })

    with open("ledger_test.json", "w") as f:
        json.dump({"blocks": blocks}, f, indent=2)

    print(f"[gen1] wrote {len(blocks)} blocks for flag of {len(flag_bytes)} bytes")


if __name__ == "__main__":
    main()
