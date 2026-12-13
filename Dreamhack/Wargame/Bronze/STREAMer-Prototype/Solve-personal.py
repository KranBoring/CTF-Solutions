#!/usr/bin/env python3
from cipher import STREAM
from time import time
from CTF_Crypto_Attack.Util import parallel_bruteforce

cipher = bytes.fromhex("3cef03c64ac240c349971d9e4c951cc14ec4199f409249c21e964ac540c540944f901c934cc240934d96419f4b9e4d9f1cc41dc61dc34e9219c31bc11a914f9141c61ada")

def check(seed):
    flag = STREAM(seed, 16).decrypt(cipher)
    if flag.startswith(b"DH{"):
        return flag
    return None

def main() -> None:
    start = time()
    print(parallel_bruteforce(range(2**16), check))
    print(f"Thời gian chạy: {(time() - start):.2f}")

if __name__ == "__main__":
    main()
