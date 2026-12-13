#!/usr/bin/env python3
# %%
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle
from CTF_Crypto_Attack.Symmetric import break_affine_cipher, affine_cipher

io = remote("xebec.cylabacademy.net", 30950)

class Oracle(BaseSocketOracle):
    def secret_cheese(self):
        self.io.recvuntil(b":")
        return self.io.recvline().strip().decode()
    def send_cheese(self, cheese: str):
        self.clear_banner()
        self.io.sendline(b'e')
        self.clear_banner()
        self.io.sendline(cheese.encode())
        return self.secret_cheese()
    def guess(self, cheese):
        self.clear_banner()
        self.io.sendline(b'g')
        self.clear_banner()
        self.io.sendline(cheese.encode())
        self.io.interactive()


def main():
    oracle = Oracle(io)
    secret = oracle.secret_cheese()
    ciphertext = oracle.send_cheese("cheddar")
    a, b = break_affine_cipher(ciphertext, "cheddar")
    pt = affine_cipher(secret, (a, b), mode='d')
    print(pt)
    oracle.guess(pt)
if __name__ == '__main__':
    main()