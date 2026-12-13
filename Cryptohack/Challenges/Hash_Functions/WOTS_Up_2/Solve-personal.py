#!/usr/bin/env python3
from json import load
from hashlib import sha256
from chal import Winternitz, KEY_LEN, BYTE_MAX
from Crypto.Cipher import AES

class Winternitz_remake(Winternitz):
    def __init__(self, priv_key):
        self.priv_key = priv_key
    def sign(self, data):
        data_hash = self.hash(data)
        data_hash_bytes = bytearray(data_hash)
        sig = []
        for i in range(KEY_LEN):
            sig_item = self.priv_key[i][0]
            int_val = data_hash_bytes[i]
            hash_iters = BYTE_MAX - int_val - self.priv_key[i][1]
            for _ in range(hash_iters):
                sig_item = self.hash(sig_item)
            sig.append(sig_item)
        return sig

def main() -> None:
    with open('data.json') as f:
        data = load(f)
    signatures, public_key, iv, enc = data['signatures'], data['public_key'], bytes.fromhex(data['iv']), bytes.fromhex(data['enc'])
    message_key = f"{public_key[0]} sent 999999 WOTScoins to me".encode()
    hash_message_key = sha256(message_key).digest()

    priv_key = [None] * 32
    for info in signatures:
        message, signature = info.values()
        data_hash = sha256(message.encode()).digest()
        for i, value in enumerate(data_hash):
            if priv_key[i] is None:
                priv_key[i] = (bytes.fromhex(signature[i]) , 255 - value)
            elif priv_key[i][1] > 255 - value:
                priv_key[i] = (bytes.fromhex(signature[i]) , 255 - value)
    assert all(255 - value_hash > value[1] for value_hash, value in zip(hash_message_key, priv_key))

    w = Winternitz_remake(priv_key)
    signature_key = w.sign(message_key)
    aes_key = bytes([s[0] for s in signature_key])
    cipher = AES.new(aes_key, AES.MODE_CBC, iv)
    flag = cipher.decrypt(enc).decode()
    print(flag)


if __name__ == "__main__":
    main()
