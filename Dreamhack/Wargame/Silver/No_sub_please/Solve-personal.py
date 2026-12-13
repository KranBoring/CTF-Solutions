#!/usr/bin/env python3
from CTF_Crypto_Attack import *
from pwn import *

io = remote('host3.dreamhack.games', 13690)

class Oracle(Util.BaseSocketOracle):
    def get_ct(self):
        return Util.parsers(self.io.recvline().strip().decode(), parse_hex=True)['enc(secret)']
    def cmd(self, number):
        self.io.sendlineafter(b":", str(number).encode())
    def send_data(self, data):
        self.io.sendlineafter(b":", data.hex().encode())
        return next(iter(Util.parsers(self.io.recvline().strip().decode(), parse_hex=True).values()))
    def encrypt(self, data):
        self.cmd(1)
        return self.send_data(data)
    def decrypt(self, data):
        self.cmd(2)
        return self.send_data(data)
    def get_flag(self, secret):
        self.encrypt(secret)
        return self.io.recvline().strip().decode()

def main() -> None:
    oracle = Oracle(io)
    ct = oracle.get_ct()
    M, K_eff = Symmetric.recover_affine_cipher_params(oracle.encrypt)
    secret = Symmetric.decrypt_affine_ecb(ct, M, K_eff)
    flag = oracle.get_flag(secret)
    Util.show_flags(flag, 'DH')

if __name__ == "__main__":
    main()
