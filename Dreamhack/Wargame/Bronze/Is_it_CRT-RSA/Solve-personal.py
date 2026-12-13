#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from CTF_Crypto_Attack.RSA import decrypt
from sage.all import *

def main() -> None:
    n1, c1, n2, c2, dp, dq = parsers('output.txt').values()
    s = n2 - dp * dq - n1
    P = PolynomialRing(ZZ, 'x')
    x = P.gen()
    eq = x**2 - s * x + n1 * dq * dp
    for num, _ in eq.roots():
        if num % dp == 0:
            q1 = int(num // dp)
            p1 = int(n1 // q1)
            break
    p2 = dp + p1
    q2 = dq + q1
    print((decrypt(c1, fs=[p1, q1], type=bytes)[:-8] + decrypt(c2, fs=[p2, q2], type=bytes)[:-8]).decode())

if __name__ == "__main__":
    main()
