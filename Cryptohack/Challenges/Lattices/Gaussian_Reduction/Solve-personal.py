#!/usr/bin/env python3
from sage.all import *
from math import prod
def main() -> None:
    v = vector(ZZ, (846835985,9834798552))
    u = vector(ZZ, (87502093,123094980))
    while True:
        if u * u < v * v:
            u, v = v, u
        m = round((u * v)/(v * v))
        if m == 0:
            break
        u = u - m * v
    print(v, u)
    print(v * u)
    M = Matrix(ZZ, [u, v])
    new_M = M.LLL()
    print(prod(new_M))

if __name__ == "__main__":
    main()
