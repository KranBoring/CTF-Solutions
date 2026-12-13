#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from re import search

io = remote('socket.cryptohack.org', 13434)

class Oracle(BaseSocketOracle):
    pass

def main() -> None:
    oracle = Oracle(io)
    data = oracle.recv_json()
    flag = oracle.send_json({'passphrase_hex':data['passphrase_fingerprint']})
    print(search(
        r"crypto\{[\x20-\x7e]+\}",
        flag['msg']
        ).group(0)
    )

if __name__ == "__main__":
    main()
