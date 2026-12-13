#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote, context
from Crypto.Util.Padding import pad
from Crypto.Cipher import AES

goal = b"admin=True"
salt = b"skibidi"

io = remote('socket.cryptohack.org', 13388)

class Oracle (BaseSocketOracle):
    def sign(self, message = ""):
        return self.send_json({'option':'sign', 'message':message.hex()})
    def get_flag(self, message, signature):
        return self.send_json({'option':'get_flag', 'message':message.hex(), 'signature':signature.hex()})['flag']

def bxor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def hash_extension(org_text, add_new_text, sig):
    new_text = pad(org_text, 16) + add_new_text
    out = bytes.fromhex(sig)
    blk = pad(add_new_text, 16)
    out = bxor(AES.new(blk, AES.MODE_ECB).encrypt(out), out)
    return new_text, out

def main() -> None:
    oracle = Oracle(io)
    oracle.clear_banner(timeout=2)

    signature = oracle.sign(salt)['signature']
    payload, new_signature = hash_extension(salt, goal, signature)
    flag = oracle.get_flag(payload, new_signature)
    print(flag)

if __name__ == "__main__":
    main()
