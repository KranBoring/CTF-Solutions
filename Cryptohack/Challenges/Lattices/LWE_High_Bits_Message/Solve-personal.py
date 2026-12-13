#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import parsers
from sage.all import Matrix, VectorSpace, vector, GF

# dimension
n = 64
# plaintext modulus
p = 257
# ciphertext modulus
q = 0x10001
delta = int(round(q/p))

def main() -> None:
    data = parsers('output.txt')
    A = vector(GF(q), data['A'])
    S = vector(GF(q), data['S'])
    b = data['b']

    x = (b - int(A * S)) % q
    m = round(int(x)/delta)
    print(m)


if __name__ == "__main__":
    main()
