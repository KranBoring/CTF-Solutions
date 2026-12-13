#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from CTF_Crypto_Attack.RSA import cube_root
from Crypto.Util.number import long_to_bytes

def decrypt(msg, key):
    dec = b""
    for i in range(len(msg)):
        dec += bytes([(msg[i] - key[i % len(key)]) % 256])
    return dec

def main() -> None:
    e, n, enc1, enc2 = parsers('output.txt').values()
    key = long_to_bytes(cube_root(enc2, n, e, type=int))
    flag = decrypt(long_to_bytes(enc1), key).decode()
    print(flag)
if __name__ == "__main__":
    main()
