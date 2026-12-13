#!/usr/bin/env python3
from more_itertools import first_true
from numba import c16

from CTF_Crypto_Attack.Symmetric import caesar_cipher

p1, c2, c3, c4 = "NVR{", "pxxm","_uzm","_jfe}"

def main() -> None:
   for i in range(26):
      print(list(map(caesar_cipher, [c2, c3, c4], [i] * 3, ["d"] * 3)))
      print(i)
   pt = "NVR{good_job_son}"

if __name__ == "__main__":
   main()
