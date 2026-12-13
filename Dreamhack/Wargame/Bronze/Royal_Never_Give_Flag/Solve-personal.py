#!/usr/bin/env python3
from pwn import remote, context, process
from CTF_Crypto_Attack.Util import BaseSocketOracle

io = process(['python','-u','challenge.py'])

class Oracle(BaseSocketOracle):
    def get_state(self):
        pass

def main() -> None:
    pass


if __name__ == "__main__":
    main()
