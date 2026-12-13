#!/usr/bin/env python3
from itertools import count
from Crypto.Util.number import long_to_bytes
from Crypto.Util.Padding import pad
from Crypto.Cipher import AES
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote, context
from hashlib import md5, sha256

io = remote('host3.dreamhack.games', 15446)
context.log_level = 'debug'

class Oracle(BaseSocketOracle):
    def get_hash(self):
        self.io.recvuntil(b":")
        return bytes.fromhex(self.io.recvline().strip().decode())
    def send_pass(self, password : bytes):
        self.io.sendlineafter(b">", password.hex().encode())

def crack_hash(hash: bytes):
    for hashed_msg in range(1 << 16):
        hash_cp = hashed_msg.to_bytes(2)
        for length in range(2, 16):
            md5_ = md5(hash_cp[:length])
            hash_cp = md5_.digest()
        for length in range(16, 32):
            sha256_ = sha256(hash_cp[:length])
            hash_cp = sha256_.digest()

        if hash_cp == hash:
            goal_hash = hashed_msg.to_bytes(2)
    for msg in count(1):
        msg_cp = pad(long_to_bytes(msg), 16)
        for _ in "Stronger!!":
            msg_cp = AES.new(msg_cp[:16], AES.MODE_ECB).encrypt(msg_cp)
        if msg_cp[:2] == goal_hash:
            return long_to_bytes(msg)
    

def main() -> None:
    oracle = Oracle(io)
    for _ in range(100):
        hash = oracle.get_hash()
        password = crack_hash(hash)
        oracle.send_pass(password)
    print(io.recvall().strip().decode())
if __name__ == "__main__":
    from time import time
    start = time()
    main()
    print(f"Thời gian chạy: {(time() - start):.2f}")
