#!/usr/bin/env python3
from more_itertools import chunked
from sage.all import *
from ast import literal_eval

MOD = 10**9 + 7
DIM = 6


def main() -> None:
    P, C = [], []
    F = GF(MOD)
    with open('output.txt') as f:
        data = [line.strip() for line in f if line.strip()]
    for sample in data[:-1]:
        p, c = literal_eval('('+ sample.replace('] [', '], [') + ')')
        P.append(p)
        C.append(c)
    ciphertext = literal_eval(data[-1])

    p0, c0 = vector(F, P[0]), vector(F, C[0])
    dP = Matrix(F, [vector(F, P[i]) - p0 for i in range(1, DIM + 1)]).transpose()
    dC = Matrix(F, [vector(F, C[i]) - c0 for i in range(1, DIM + 1)]).transpose()

    M = dC * dP.inverse()
    V = c0 - M * p0
    M_inv = M.inverse()
    flag = ""

    for block in chunked(ciphertext, DIM):
        c_block = vector(F, block)
        p_block = M_inv * (c_block - V)
        flag += "".join(chr(int(x)) for x in p_block)
    print(flag)
if __name__ == "__main__":
    main()
