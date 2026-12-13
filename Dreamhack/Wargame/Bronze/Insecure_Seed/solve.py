#!/usr/bin/env python3
from pwn import remote
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers

io = remote('host3.dreamhack.games', 12995)

class Oracle(BaseSocketOracle):
    def CalculateKey(self, seed, a) -> bool:
        key = [0] * len(seed)
            
        for i in range(len(seed)):
            result: bytes = bytes([bytes([a])[j] ^ seed[i] for j in range(len(bytes([a])))])
            key[i] = int.from_bytes(result, byteorder='little')
        return key
    def get_seed(self):
        return parsers(self.io.recvline().strip().decode())['Seed']
    def send(self, kl):
        self.io.sendline(b' '.join(str(x).encode() for x in kl))
    def crack_seed(self, seed):
        for a in range(256):
            key = self.CalculateKey(seed, a)
            self.send(key)
            res = self.io.recvline()
            if b"Correct" in res:
                print(self.io.recvline().strip().decode())
                return

def main() -> None:
    oracle = Oracle(io)
    seed = oracle.get_seed() 
    oracle.crack_seed(seed)
if __name__ == "__main__":
    main()
