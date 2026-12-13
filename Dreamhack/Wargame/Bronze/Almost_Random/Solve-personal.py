#!/usr/bin/env python3
from CTF_Crypto_Attack.PRNG import clone_mt19937
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from pwn import remote
from chall import b64u_dec_u32, b64u_enc_u32

io = remote('host3.dreamhack.games', 13171)

class Oracle(BaseSocketOracle):
    def get_624_token(self):
        payload = b"1\n" * 624
        self.io.send(payload)
        state_mt = []
        for i in range(624):
            self.io.recvuntil(b">")
            state_mt.append(b64u_dec_u32(parsers(self.io.recvline().strip().decode())[f'Token[{(i + 1):03}]']))
        return state_mt
    def guess(self, guess):
        self.io.sendlineafter(b">", b"2")
        self.io.sendlineafter(b":", b64u_enc_u32(guess).encode())
        return self.io.recvline_startswith(b"DH").strip().decode()

def main() -> None:
    oracle = Oracle(io)
    state_mt = oracle.get_624_token()
    rng = clone_mt19937(state_mt)
    print(oracle.guess(rng.getrandbits(32)))


if __name__ == "__main__":
    main()
