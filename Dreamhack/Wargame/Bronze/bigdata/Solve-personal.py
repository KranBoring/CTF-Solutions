#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from pwn import remote

io = remote('host3.dreamhack.games', 17010)

class Oracle(BaseSocketOracle):
    def num(self):
        self.io.recvuntil(b">")
        return int(self.io.recvline().strip().decode())

def main() -> None:
    oracle = Oracle(io)
    ciphertext = parsers(oracle.io.recvline().strip().decode(), parse_hex=True)['enc_flag']
    key = 0
    for batch_time in range(10):
        oracle.io.send(''.join([str(i + 100000 * batch_time) + '\n' for i in range(100000)]).encode())
        for _ in range(100000):
            key ^= oracle.num()
    print(unpad(AES.new(key.to_bytes(16, 'big'), AES.MODE_ECB).decrypt(ciphertext), 16).decode())
if __name__ == "__main__":
    from time import time
    start = time()
    main()
    print(f"Thời gian chạy: {(time() - start):.2f}")
