#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers, show_flags
from CTF_Crypto_Attack.Symmetric import craft_lazy_cbc_ciphertext, recover_lazy_cbc_key
from pwn import remote
from Crypto.Cipher import AES

io = remote('host3.dreamhack.games', 19353)

class Oracle(BaseSocketOracle):
    def cmd(self, number):
        self.io.sendlineafter(b"[3] Get Flag\n", str(number).encode())

    def read_data(self, byte):
        self.io.sendlineafter(b":", byte.hex().encode())
        return bytes.fromhex(self.io.recvline().strip().decode())
    
    def get_flag(self):
        self.cmd(3)
        return parsers(self.io.recvline().strip().decode(), parse_hex=True)

    def encrypt(self, byte):
        self.cmd(1)
        return self.read_data(byte)

    def decrypt(self, byte):
        self.cmd(2)
        return self.read_data(byte)


def main() -> None:
    oracle = Oracle(io)
    m1 = b'0' * 16
    c1 = oracle.encrypt(m1)
    payload = craft_lazy_cbc_ciphertext(c1)
    key = recover_lazy_cbc_key(oracle.decrypt(payload + c1[16:]))
    ct = oracle.get_flag()['flag']
    flag = AES.new(key, AES.MODE_CBC, key).decrypt(ct)
    show_flags(flag, 'DH')
    
if __name__ == "__main__":
    main()
