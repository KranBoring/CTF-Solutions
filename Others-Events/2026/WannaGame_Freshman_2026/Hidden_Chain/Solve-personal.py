#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers, show_flags
from CTF_Crypto_Attack.Symmetric import crack_cbc_padding_oracle
from Crypto.Cipher import AES
from pwn import remote
from string import printable

io = remote('45.122.249.68', 10360)

class Oracle(BaseSocketOracle):
    def __init__(self, io_conn):
        super().__init__(io_conn)
        self.format = lambda ct: f"chk {ct[:16].hex()} {ct[16:].hex()}".encode()

    def check_res(self, data):
        if b'OK' in data:
            return True
        if b'PADDING_ERROR' in data:
            return False
        
    def get_ct(self):
        self.io.sendline(b"enc")
        return parsers(self.io.recvline().strip().decode(), parse_hex=True)
    
    def check_batch(self, cts):
        self.pipeline_send(cts, format_func=self.format)
        result = []
        for _ in range(len(cts)):
            self.io.recvuntil(b">")
            res = self.io.recvline()
            result.append(self.check_res(res))
        return result
    
    def is_padding_valid(self, ct):
        self.io.sendlineafter(b">", self.format(ct))
        return self.check_res(self.io.recvline())

def main() -> None:
    from time import time; start = time()
    oracle = Oracle(io)
    oracle.clear_banner()

    data = oracle.get_ct()['Here is the ciphertext']

    iv, ciphertext = data[:16], data[16:]
    inner_key = crack_cbc_padding_oracle(oracle, ciphertext[:16], iv, batch_size=256)
    cipher_k2 = AES.new(inner_key, AES.MODE_ECB)
    iv_next = cipher_k2.decrypt(ciphertext[:16])

    pt = b""
    blocks = [ciphertext[i:i + 16] for i in range(16, len(ciphertext), 16)]
    for block in blocks:
        pt += crack_cbc_padding_oracle(oracle, block, iv_next, charset=printable.encode() + bytes(range(1, 17)), batch_size=256)
        iv_next = cipher_k2.decrypt(block)
    show_flags(pt, 'W1')
    print(f"Thời gian chạy: {(time() - start):.2f}")
if __name__ == "__main__":
    main()
