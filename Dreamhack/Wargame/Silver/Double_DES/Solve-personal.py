#!/usr/bin/env python3
from CTF_Crypto_Attack import *
from pwn import remote
from Crypto.Cipher import DES

io = remote('host3.dreamhack.games', 23339)

m = b'DreamHack_blocks'
goal = b'give_me_the_flag'

class Oracle(Util.BaseSocketOracle):
    def hint(self):
        self.io.recvuntil(b'>')
        return bytes.fromhex(self.io.recvline().strip().decode())
    def sent(self, enc: bytes):
        self.io.sendlineafter(b'>', enc.hex().encode())
    

def main() -> None:
    oracle = Oracle(io)
    c = oracle.hint()

    enc = lambda k, pt: DES.new(k, DES.MODE_ECB).encrypt(pt)
    dec = lambda k, pt: DES.new(k, DES.MODE_ECB).decrypt(pt)
    K1 = [b'Dream_' + i.to_bytes(2, 'big') for i in range(2 ** 16)]
    K2 = [i.to_bytes(2, 'big') + b'Hacker' for i in range(2 ** 16)]
    k1, k2 = Symmetric.meet_in_the_middle(m, c, enc, dec, K1, K2)
    enc_goal = DES.new(k2, DES.MODE_ECB).encrypt(DES.new(k1, DES.MODE_ECB).encrypt(goal))
    oracle.sent(enc_goal)
    Util.show_flags(oracle.io.recvall().strip().decode(), 'DH')


if __name__ == "__main__":
    main()
