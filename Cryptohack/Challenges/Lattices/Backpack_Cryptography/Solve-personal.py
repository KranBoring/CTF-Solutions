#!/usr/bin/env python3
from sage.all import *
from CTF_Crypto_Attack.Util import parsers
from math import sqrt, log2 as l
from more_itertools import first_true

def main() -> None:
    public_key, ciphertext = parsers('output.txt').values()
    n = len(public_key)
    print(n/l(max(public_key)))
    N_bound = round(sqrt(n)) + 1
    top = (2 * identity_matrix(ZZ, n)).augment(N_bound * vector(ZZ, public_key))
    bottom = vector(ZZ, [1] * n + [N_bound * ciphertext])
    M = (top.stack(bottom)).LLL()
    print(first_true(
        (M[i] for i in range(n + 1)),
        pred=lambda row:row[-1] == 0 and all(abs(r) == 1 for r in row[:-1]) 
    ))
    for i in range(5):
        print(M[i])
if __name__ == "__main__":
    main()
