#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parallel_bruteforce
from functools import partial
from hashlib import sha256
from Crypto.Cipher import AES 

def decrypt(timestamp, ciphertext):
    key = sha256(str(timestamp).encode()).digest()[:16]
    cipher = AES.new(key, AES.MODE_ECB)
    flag = cipher.decrypt(ciphertext)
    if b"academy" in flag:
        return flag
    return None

def main() -> None:
    timestamp = 1790147508
    ciphertext = bytes.fromhex("1677f86f41155474ff5233bc79d0ec79ab610074d921fea1140a448f8c8329d9")
    worker = partial(decrypt, ciphertext=ciphertext)
    flag = parallel_bruteforce(range(timestamp-10000, timestamp+10000), worker)
    print(flag)

if __name__ == "__main__":
    main()
