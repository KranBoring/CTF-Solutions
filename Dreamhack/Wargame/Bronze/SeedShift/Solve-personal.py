#!/usr/bin/env python3
from functools import partial
from itertools import starmap
from operator import xor
from CTF_Crypto_Attack.Util import parallel_bruteforce

def nxt(x):
    x ^= (x << 13) & 0xFFFFFFFF
    x ^=  x >> 17
    x ^= (x <<  5) & 0xFFFFFFFF
    return x & 0xFFFFFFFF

def ks(s, n):
    _ = nxt(s)
    for _ in range(n):
        s = nxt(s)
        yield (s >> 8) & 0xFF

ciphertext = b'\xa8\xd7Mp7\xf8W\x02*\xa0\xbc\x94\x8c<\xccO\x89\xee\t\xf8\xb3`\xbe\x8b'
leng = len(ciphertext)

def check_seed(s, ct, l):
    pt = bytes(starmap(xor, zip(ct, ks(s, l))))
    if pt.startswith(b'DH{') and pt.endswith(b'}'):
        return pt
    return None

def main() -> None:
    worker = partial(check_seed, ct=ciphertext, l=leng)
    flag = parallel_bruteforce(range(1 << 24), worker, max_workers=16).decode()
    print(flag)
if __name__ == "__main__":
    main()
