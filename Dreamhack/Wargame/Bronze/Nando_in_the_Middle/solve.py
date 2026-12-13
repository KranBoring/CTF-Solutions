#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from hashlib import md5

io = remote('host3.dreamhack.games', 22524)

class Oracle(BaseSocketOracle):
    def prime(self):
        return parsers(self.io.recvline().strip().decode())['Prime']
    def key(self):
        return parsers(self.io.recvline().strip().decode())
    def inturrupt(self, number):
        self.io.sendlineafter(b">>", str(number).encode())
    def flag(self):
        return parsers(self.io.recvall().strip().decode(), parse_hex=True)

def main() -> None:
    oracle = Oracle(io)
    prime = oracle.prime()
    alice_k = oracle.key()['Alice sends her key to Bob. Key']
    oracle.inturrupt(prime + 2)
    bob_k = oracle.key()['Bob sends his key to Alice. Key']
    oracle.inturrupt(prime + 2)
    ciphertext = oracle.flag()
    flag_part_1 = unpad(AES.new(md5(str(alice_k).encode()).digest(), AES.MODE_ECB).decrypt(ciphertext['Alice']), 16).decode()
    flag_part_2 = unpad(AES.new(md5(str(bob_k).encode()).digest(), AES.MODE_ECB).decrypt(ciphertext['Bob']), 16).decode()
    print(flag_part_1 + flag_part_2)

if __name__ == "__main__":
    main()
