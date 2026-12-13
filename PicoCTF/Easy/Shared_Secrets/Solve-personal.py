#!/usr/bin/env python3
from pwn import xor
from CTF_Crypto_Attack.Util import parallel_bruteforce
from functools import partial

def check(i, enc):
    flag = xor(i, enc)
    if b"academy{" in flag:
        return flag
    return None

def main() -> None:
    enc = "b7b5b7b2b3bbafadb2be89a5e5b5a4e5a289b3e5efe3e2b4b3b4ab"
    enc = bytes.fromhex(enc)

    worker = partial(check, enc=enc)
    flag = parallel_bruteforce(range(256), worker)
    print(flag)
    
    flag = next(res for i in range(256) if b"academy{" in (res := xor(i, enc)))
    print(flag)

if __name__ == "__main__":
    main()
