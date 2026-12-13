#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle
from hashlib import md5
from Crypto.Cipher import AES 
from Crypto.Util.Padding import unpad

io = remote("host3.dreamhack.games",21670)

class Oracle(BaseSocketOracle):
    def get_data(self):
        self.io.recvuntil(b":")
        data = self.io.recvline().strip().decode()
        return data
    def cmd(self, data):
        self.io.recvuntil(b">>")
        self.io.sendline(str(data).encode())

def main() -> None:
    oralce = Oracle(io)
    prime = oralce.get_data()
    alice_k = oralce.get_data()
    oralce.cmd(1)
    bob_k = oralce.get_data()
    oralce.cmd(1)

    part1 = bytes.fromhex(oralce.get_data())
    part2 = bytes.fromhex(oralce.get_data())
    key = md5(str(1).encode()).digest()
    cipher = AES.new(key, AES.MODE_ECB)
    flag = (unpad(cipher.decrypt(part1), 16) + unpad(cipher.decrypt(part2), 16)).decode()
    print(flag)
if __name__ == "__main__":
    main()
