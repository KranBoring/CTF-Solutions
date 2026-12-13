#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from pwn import remote, context

io = remote('host3.dreamhack.games', 17297)

class Oracle(BaseSocketOracle):
    def get_secret_enc(self):
        return bytes.fromhex(parsers(self.io.recvline().strip().decode())['enc(secret)'])
    def cmd(self, number, data):
        self.io.sendlineafter(b":",str(number).encode())
        self.io.sendlineafter(b":",data.hex().encode())
        return bytes.fromhex(parsers(self.io.recvline().strip().decode())['enc(plaintext)' if number == 1 else 'dec(ciphertext)'])
    def flag(self, secret):
        self.cmd(1, secret)
        return self.io.recvline().strip().decode()
    
def main() -> None:
    oracle = Oracle(io)
    cipher = oracle.get_secret_enc()
    payload1, payload2 = cipher[:4] + b'\x00' * 12, b'\x00' * 4 + cipher[4:]
    pt1 = oracle.cmd(2, payload1)
    pt2 = oracle.cmd(2, payload2)
    pt = pt1[:4] + pt2[4:]
    flag = oracle.flag(pt)
    print(flag)

if __name__ == "__main__":
    main()
