#!/usr/bin/env python3
from more_itertools import first_true

from CTF_Crypto_Attack.Util import show_flags
from fractions import Fraction
from math import ceil, floor

from pwn import remote

E = 0x10001
LABELS: dict[str, int] = {"Null": 0, "Eins": 1, "Zwei": 2, "Drei": 3}


def query_oracle(io, inp: int) -> int:
    io.sendlineafter(b"> ", str(inp).encode())
    return LABELS[io.recvline().decode().strip()]


def recover_m(io, n: int, c: int) -> int:
    lo = Fraction(0)
    hi = Fraction(n)

    cur_c = c
    step_mul = pow(4, E, n)

    while hi - lo >= 1:
        k = query_oracle(io, cur_c)
        width = (hi - lo) / 4
        lo, hi = lo + k * width, lo + (k + 1) * width
        cur_c = (cur_c * step_mul) % n
    cand = first_true(
        range(floor(lo), ceil(hi)),
        pred=lambda x: pow(x, E, n) == c,
    )
    return cand

def main() -> None:
    io = remote('host3.dreamhack.games', 20143)
    n = int(io.recvline().strip().decode())
    c = int(io.recvline().strip().decode())

    m = recover_m(io, n, c)

    io.sendlineafter(b">", str(m).encode())
    show_flags(io.recvall().decode(), 'DH')
    io.close()

if __name__ == "__main__":
    main()