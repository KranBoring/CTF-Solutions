#!/usr/bin/env python3
import string
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from re import search

PASSWORD_CHARSET = string.ascii_letters + string.digits
DIRECTORY_ACCOUNTS = [
    "root",
    "backup@corp.bluerock.example",
    "m.laurent@corp.bluerock.example",
    "k.barrymore@corp.bluerock.example",
]

io = remote('socket.cryptohack.org', 13433)

class Oracle(BaseSocketOracle):
    def send_data(self, username, password):
        return self.send_json({'username':username, 'password':password})

def main() -> None:
    oracle = Oracle(io)
    oracle.clear_banner()
    for password in PASSWORD_CHARSET:
        flag = oracle.send_data(DIRECTORY_ACCOUNTS[-1], password)['msg']
        if 'Flag' in flag:
            print(search(r"crypto\{[\x20-\x7e]+\}",flag).group(0))
            break

if __name__ == "__main__":
    main()
