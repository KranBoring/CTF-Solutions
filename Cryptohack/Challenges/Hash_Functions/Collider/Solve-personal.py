#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from CTF_Crypto_Attack.Hash import fastcoll_md5
from pwn import remote
from re import search

io = remote('socket.cryptohack.org', 13389)

class Oracle(BaseSocketOracle):
    def send_document(self, data: bytes):
        return self.send_json({"document":data.hex()})

def main() -> None:
    oracle = Oracle(io)
    oracle.clear_banner()

    m1, m2 = fastcoll_md5(prefix='skibiditoilet', suffix='em oi lau dai tinh ai do', debug=True)
    print(m1)
    print(m2)

    oracle.send_document(m1)
    flag = search(r"crypto\{[\x20-\x7e]+\}",oracle.send_document(m2)['error']).group(0)
    print(flag)

if __name__ == "__main__":
    main()
