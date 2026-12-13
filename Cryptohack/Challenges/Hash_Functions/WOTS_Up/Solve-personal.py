#!/usr/bin/env python3
from json import load
from Crypto.Cipher import AES
from chal import Winternitz, KEY_LEN

message_key = b"Sign for flag"

class Winternitz_remake(Winternitz):
    def __init__(self, priv_key):
        self.priv_key = [priv_key]
        for _ in range(KEY_LEN - 1):
            priv_key = self.hash(priv_key)
            self.priv_key.append(priv_key)
        self.gen_pubkey()


def main() -> None:
    with open('data.json') as f:
        data = load(f)
    public_key, message, signature, iv, enc = data['public_key'], data['message'], data['signature'], bytes.fromhex(data['iv']), bytes.fromhex(data['enc'])
    priv_key_1 = bytes.fromhex(signature[0])

    w = Winternitz_remake(priv_key_1)

    signature2 = w.sign(message_key)

    aes_key = bytes([s[0] for s in signature2])
    cipher = AES.new(aes_key, AES.MODE_CBC, iv)
    flag = cipher.decrypt(enc).decode()

    print(flag)

if __name__ == "__main__":
    main()
