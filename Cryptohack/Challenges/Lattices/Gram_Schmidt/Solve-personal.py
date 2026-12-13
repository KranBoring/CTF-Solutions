#!/usr/bin/env python3
from sage.all import *

v_list = [(4, 1, 3, -1), (2, 1, -3, 4), (1, 0 , -2, 7), (6, 2, 9, -5)]
v = []

for _v in v_list:
    v.append(vector(RR, _v))

def main() -> None:
    u = []
    u.append(v[0])
    for i in range(1, len(v)):
        coeffs = [(v[i] * u[j])/(u[j] * u[j]) for j in range(i)]
        u.append(v[i] - sum(coeffs[j] * u[j] for j in range(i)))
    print(u)

if __name__ == "__main__":
    main()
