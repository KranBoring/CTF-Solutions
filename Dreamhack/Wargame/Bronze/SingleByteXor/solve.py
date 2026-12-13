#!/usr/bin/env python3
from more_itertools import first_true
from Crypto.Util.strxor import strxor_c
def main() -> None:
    enc_message = bytes.fromhex(open('DyingMessage').read())
    cand = (strxor_c(enc_message, byte) for byte in range(256))
    print(first_true(cand, pred=lambda pt: pt.startswith(b"DH{")).decode())

if __name__ == "__main__":
    main()
