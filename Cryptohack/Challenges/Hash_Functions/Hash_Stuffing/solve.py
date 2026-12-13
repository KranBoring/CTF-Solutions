#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from source import rotate_left, rotate_right, xor, X_bytes, W_bytes, pad, BLOCK_SIZE
from re import search

io = remote('socket.cryptohack.org', 13405)

goal = b"Hello, I am your admin!"

class Oracle(BaseSocketOracle):
    def send_data(self, m1, m2):
        self.clear_banner()
        return self.send_json({'m1':m1.hex(), 'm2':m2.hex()})

def inv_scramble_block(block):
    for _ in range(40):
        block = rotate_left(block, 17)
        block = xor(X_bytes, block)
        block = rotate_right(block, 6)
        block = xor(W_bytes, block)
    return block

def inv_rotate_1(block):
    block = rotate_right(block, 7)
    block = xor(block, X_bytes)
    block = rotate_left(block, 12)
    return block

def main() -> None:
    oracle = Oracle(io)
    padded = pad(goal)
    collsion = inv_scramble_block(inv_rotate_1(b'\x00' * BLOCK_SIZE))
    m1 = padded
    m2 = padded + collsion

    flag = search(r"crypto\{[\x20-\x7e]+\}",oracle.send_data(m1, m2)['flag']).group(0)
    print(flag)
if __name__ == "__main__":
    main()
