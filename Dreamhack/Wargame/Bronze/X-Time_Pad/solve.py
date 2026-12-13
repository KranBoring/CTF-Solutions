#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle
from Crypto.Util.number import long_to_bytes, bytes_to_long

io = remote('host3.dreamhack.games', 21985)

class Oracle(BaseSocketOracle):
    def get_flag_enc(self):
        return int(self.io.recvline().split(b':')[1].strip().decode(), 2)
    def send_pt(self, pt):
        self.io.sendlineafter(b":",pt.encode())
        return int(self.io.recvline().split(b':')[1].strip().decode())

def main() -> None:
    const = int('0b10010110101011100100111011100101101011110011001110000101111010111110010111100000111110000000010101101011001100010100010101111000111111100010001010110000010111110111110010001111110011110101001011111010100101010100001110010111111010001101111110011001010110011001010101010000001010100000101101001010010010100010100001011101011011010011010101111111010010100111011001100000101011100001010111111101000110011000110101111111010111001101111110011101101100011101001111111000010011010111100010111001100101011111101111111001',2)
    oracle = Oracle(io)
    flag_enc = oracle.get_flag_enc()
    pt = "0" * 64
    pt_enc = oracle.send_pt(pt)
    pt_int = bytes_to_long(pt.encode())
   
    print(f"DH{{{long_to_bytes(flag_enc ^ pt_enc ^ pt_int ^ const).decode()}}}")
if __name__ == "__main__":
    main()
