#!/usr/bin/env python3
from ast import literal_eval
from hashlib import sha256
from Crypto.Util.number import long_to_bytes

def hash256(data):
    return sha256(data).digest()

def merge_nodes(a, b):
    return hash256(a+b)

def main() -> None:
    with open('output.txt') as f:
        data = list(map(literal_eval, f.readlines()))

    bin = ""
    for bin_hash in data:
        a, b, c, d ,root = list(map(bytes.fromhex, bin_hash))
        left = merge_nodes(a, b)
        right = merge_nodes(c, d)
        root_try = merge_nodes(left, right)
        bin += "1" if root_try == root else "0"

    flag = long_to_bytes(int(bin, 2)).decode()
    print(flag)

if __name__ == "__main__":
    main()
