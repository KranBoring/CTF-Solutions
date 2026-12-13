#!/usr/bin/env python3
from hashlib import sha256
from operator import xor
from itertools import starmap
from CTF_Crypto_Attack.Util import base_to_int
from Crypto.Util.number import long_to_bytes

def main() -> None:
   key = (1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0)
   key = long_to_bytes(base_to_int(key, 2, 'little'))
   ciphertext = bytes.fromhex("840855bdee7cfc34f8745cec9ab417972f28dac36c0c59947ab7bff5ae8525")
   flag = bytes(starmap(xor, zip(ciphertext, sha256(key).digest()[:31])))
   print(flag)
if __name__ == "__main__":
   main()
