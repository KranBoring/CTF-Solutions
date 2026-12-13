#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers, show_flags, BaseSocketOracle
from CTF_Crypto_Attack.RSA import factorize_n, decrypt
from CTF_Crypto_Attack.Symmetric import caesar_cipher
from Crypto.Cipher import AES
from base64 import b64decode
from pwn import remote

io = remote('host3.dreamhack.games', 15571)
n = 13119132709177697801
fs = factorize_n(n)

class Oracle(BaseSocketOracle):
    def get_info(self):
        return parsers(self.io.recvall().decode(), parse_hex_int=True)


def main() -> None:
    oracle = Oracle(io)
    key1, key2, iv, ciphertext = oracle.get_info().values()
    iv, ciphertext = b64decode(iv), b64decode(ciphertext)
    key = decrypt(key1, fs=fs, type=bytes) + bytes.fromhex(caesar_cipher(key2, 13, 'd'))
    show_flags(AES.new(key, AES.MODE_CBC, iv).decrypt(ciphertext), 'DH')

if __name__ == "__main__":
    main()
