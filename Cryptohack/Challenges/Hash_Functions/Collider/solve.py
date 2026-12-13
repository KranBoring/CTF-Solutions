#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from re import search

io = remote('socket.cryptohack.org', 13389)

class Oracle(BaseSocketOracle):
    def send_document(self, data: bytes):
        return self.send_json({"document":data.hex()})

def main() -> None:
    oracle = Oracle(io)
    oracle.clear_banner()

    text1 = 'TEXTCOLLBYfGiJUETHQ4hAcKSMd5zYpgqf1YRDhkmxHkhPWptrkoyz28wnI9V0aHeAuaKnak'.encode()
    text2 = 'TEXTCOLLBYfGiJUETHQ4hEcKSMd5zYpgqf1YRDhkmxHkhPWptrkoyz28wnI9V0aHeAuaKnak'.encode()

    oracle.send_document(text1)
    flag = search(r"crypto\{[\x20-\x7e]+\}",oracle.send_document(text2)['error']).group(0)
    print(flag)

if __name__ == "__main__":
    main()
