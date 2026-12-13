#!/usr/bin/env python3
from more_itertools import first_true
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from CTF_Crypto_Attack.RSA import decrypt
from pwn import remote, context
from itertools import count
from gmpy2 import iroot

io = remote('host3.dreamhack.games', 22304)

class Oracle(BaseSocketOracle):
    def wait(self):
        self.io.recvuntil(b'Okay, Let\'s go!')
    def get_data(self):
        data = self.io.recvuntil(b'>')
        return parsers(data.decode())
    def send_int(self, int):
        self.io.sendline(str(int).encode())

def main() -> None:
    oracle = Oracle(io)
    oracle.wait()

    info = []
    for i in range(10):
        data = oracle.get_data()
        e, n, c, hint = data.values()
        hint = pow(hint, 2, n)
        for k in count(1):
            s, ok = iroot(hint + k * n, 2)
            if ok:
                break
        oracle.send_int(decrypt(c, phi=n - s + 1, n=n, type=int))
        info.append({**data, 'hint':s})
    ct = int(oracle.io.recvall().strip().decode())
    print(
        first_true(
            (decrypt(ct, phi=data['n'] - data['hint'] + 1, n=data['n'], type=bytes) for data in info),
            pred=lambda p: p.startswith(b'DH{')
        ).decode()
    )




if __name__ == "__main__":
    main()
