#!/usr/bin/env python3
from sage.all import *
from itertools import count
from gmpy2 import iroot
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import show_flags

def main() -> None:
    with open('output.txt') as f:
        n = int(f.readline())
        x = (f.readline())
        ct = bytes.fromhex(f.readline())
    print(len(x))
    x = RealField(512)(8.07997843255457610458880462409804119140551462166991282836651457272361422044781271191269939047142788379409367336697638738053976511994725112778004981064504e21)
    print(x)
    lo = Integer(0)
    hi = Integer(2**512)
    while lo <= hi:
        x_seed = RealField(512)(1)
        y = Integer(lo + ((hi - lo) // 2))
        for itr in range(10_000):
            x_seed = (6*x_seed**7 + y) / (7*x_seed**6)
        if x_seed == x:
            print('Tìm được')
            break
        elif x_seed < x:
            lo = y + 1
        elif x_seed > x:
            hi = y - 1
    lo = 2248388787095205608361458450589598021966582608275164129053952058533793565596849147895618395350134576888506120879677290281360030082441543096026735715549186
    print(lo.bit_length())
    cantren = lo
    cantren = previous_prime(cantren)
    x_seed = RealField(512)(1)
    for itr in range(10_000):
        x_seed = (6*x_seed**7 + cantren) / (7*x_seed**6)
    print(x_seed)
    print(cantren)
    '''
    while True:
        canduoi = cantren
        cantren = next_prime(cantren)
        print(cantren)
        for p_q in range(canduoi, cantren):
            hint = p_q**2 + 4 * n
            q__p, ok = iroot(hint, 2)
        if ok:
            print('Tìm được p')
            print(q__p)
            #show_flags(decrypt(ct, phi=n - q__p + 1, n=n, type=bytes))
    '''
if __name__ == "__main__":
    main()
