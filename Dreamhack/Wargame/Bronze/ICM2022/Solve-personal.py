#!/usr/bin/env python3
# %%
from sage.all import *
from itertools import pairwise

n = 3
key2 = 95
q = -200640142664324295933714

def main() -> None:
    s = None
    Q = PolynomialRing(QQ, name='p')
    p = Q.gen()
    eqs = ((p / (n + 1)) * (key1 ** (n + 1) - key2 ** (n + 1)) for key1 in range(1, 95))
    for eq in eqs:
        roots = (eq - q).roots(ZZ)
        if roots:
            print(f"DH{{{roots[0][0]}}}")
if __name__ == "__main__":
    main()

# %%
