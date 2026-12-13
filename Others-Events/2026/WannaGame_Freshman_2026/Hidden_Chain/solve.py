#!/usr/bin/env python3
from Crypto.Cipher import AES # pip install pycryptodome
from Crypto.Util.Padding import unpad
from pwn import remote # pip install pwntools
from string import printable

io = remote('45.122.249.68', 10360)

class Oracle:
    def __init__(self, io_conn):
        self.io: remote = io_conn
        self.format = lambda ct: f"chk {ct[:16].hex()} {ct[16:].hex()}".encode()

    def pipeline_send(self, payloads, format_func):
        """Nhồi nhiều payload byte thô qua socket theo từng mẻ TCP Pipelining."""
        formatted = ((format_func(p) + b"\n" for p in payloads))
        if stream := b"".join(formatted):
            self.io.send(stream)

    def clear_banner(self):
        self.io.clean(1)

    def check_res(self, data):
        if b'OK' in data:
            return True
        if b'PADDING_ERROR' in data:
            return False
        
    def get_ct(self):
        self.io.sendline(b"enc")
        return bytes.fromhex(self.io.recvline().strip().decode().split(': ')[-1])
    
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

def crack_cbc_padding_oracle(oracle: Oracle, ciphertext, iv, charset=None, batch_size=16):
    if isinstance(charset, str):
        charset = charset.encode()
    blocks = [iv] + [ciphertext[i:i + 16] for i in range(0, len(ciphertext), 16)]
    plaintext = bytearray()
    for prev_b, target_b in zip(blocks, blocks[1:]):
        inter = [0] * 16
        for pos in range(15, -1, -1):
            pad_val = 16 - pos
            if charset is not None:
                priority = dict.fromkeys(p ^ prev_b[pos] ^ pad_val for p in charset)
                cands = [*priority, *(b for b in range(256) if b not in priority)]
            else:
                cands = list(range(256))
            prefix = b"\x00" * pos
            tail = bytes(x ^ pad_val for x in inter[pos + 1:])
            payloads = [prefix + bytes([b]) + tail + target_b for b in cands]
            found = False
            for i in range(0, len(payloads), batch_size):
                cand_chunk = cands[i:i + batch_size]
                ct_chunk = payloads[i:i + batch_size]
                for c_byte, ct, ok in zip(cand_chunk, ct_chunk, oracle.check_batch(ct_chunk)):
                    if not ok:
                        continue
                    if pad_val == 1 and pos > 0:
                        test_fake = bytearray(ct[:16])
                        test_fake[pos - 1] ^= 1
                        if not oracle.is_padding_valid(bytes(test_fake) + target_b):
                            continue
                    inter[pos] = c_byte ^ pad_val
                    found = True
                    break
                if found:
                    break
        plaintext.extend(a ^ b for a, b in zip(inter, prev_b))
    return bytes(plaintext)

def main() -> None:
    from time import time; start = time()
    oracle = Oracle(io)
    oracle.clear_banner()

    data = oracle.get_ct()

    iv, ciphertext = data[:16], data[16:]
    inner_key = crack_cbc_padding_oracle(oracle, ciphertext[:16], iv, batch_size=256)
    cipher_k2 = AES.new(inner_key, AES.MODE_ECB)
    iv_next = cipher_k2.decrypt(ciphertext[:16])

    pt = b""
    blocks = [ciphertext[i:i + 16] for i in range(16, len(ciphertext), 16)]
    for block in blocks:
        pt += crack_cbc_padding_oracle(oracle, block, iv_next, charset=printable.encode() + bytes(range(1, 17)), batch_size=256)
        iv_next = cipher_k2.decrypt(block)
    print(unpad(pt, AES.block_size).decode())
    print(f"Thời gian chạy: {(time() - start):.2f}")
if __name__ == "__main__":
    main()
