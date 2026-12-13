#!/usr/bin/env python3
from ast import literal_eval

from pwn import remote

from CTF_Crypto_Attack.PRNG import clone_mt19937
from CTF_Crypto_Attack.Util import BaseSocketOracle

MASK = 0xDEADDEADBEEFBEEFCAFeCAFE13371337DEFACED0DEFACED0


class Oracle(BaseSocketOracle):
    def get_randn(self) -> int:
        return self.r.randint(0, 0xFFFFFFFE)

    def verify_and_recover_state(self, rounds: int = 104) -> None:
        chunks: list[bytes] = []
        for i in range(rounds):
            self.io.sendlineafter(b">", b"2")
            self.io.recvuntil(b":")
            y = int(literal_eval(self.io.recvline().strip().decode()))
            chunks.append((y ^ MASK).to_bytes(24, "little"))
            self.io.sendlineafter(b">", str(y).encode() if i == rounds - 1 else b"1")
        self.r = clone_mt19937(b"".join(chunks))

    def moneyyyyy(self) -> None:
        curr_money = 500
        for _ in range(26):
            self.io.sendlineafter(b">", b"1")
            self.io.sendlineafter(b"?", str(curr_money).encode())
            self.io.sendlineafter(b">", str(self.get_randn() % 5 + 1).encode())
            curr_money *= 2

    def flag(self) -> str:
        self.io.sendlineafter(b">", b"3")
        self.io.recvline()
        return self.io.recvline().strip().decode()


def main() -> None:
    with remote("localhost", 9999) as io:
        oracle = Oracle(io)
        oracle.verify_and_recover_state()
        oracle.moneyyyyy()
        print(oracle.flag())


if __name__ == "__main__":
    main()