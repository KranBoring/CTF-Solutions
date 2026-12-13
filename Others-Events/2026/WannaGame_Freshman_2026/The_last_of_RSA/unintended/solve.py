#!/usr/bin/env python3
from sage.all import RealField, next_prime, previous_prime, PolynomialRing, ZZ
# Sage cài đặt khá phức tạp, các bạn osint nếu muốn tải nhé (")>
from re import search
from Crypto.Cipher import ARC4 # pip install pycryptodome
from gmpy2 import iroot # pip install gmpy2

n = 13701435834231795662465011816302512507375460009212394487893132552855908695218242380349331092791208649459434721903521656294270246533185578402884756180357195948846347092343641204482062612083405467282702956213889058474420334836457312990806244899157892111717429824303708533277961906524155987616560552257437447377
x_y = RealField(512)("8.07997843255457610458880462409804119140551462166991282836651457272361422044781271191269939047142788379409367336697638738053976511994725112778004981064504e21")
ct = bytes.fromhex("a183de7832f50b618ef284300c7a66f8d0d8b3022ac03ca7a37751c5235c08d6b648d3dbaf3aaffa0abb23e69afdd823")
x_seed = RealField(512)('1')

def f(y):
    x_y = x_seed
    for _ in range(10_000):
        x_y = (6*x_y**7 + y) / (7*x_y**6)
    return x_y

def main() -> None:
    lo = 0
    hi = 2**512
    
    while lo <= hi:
        mid = (lo + hi) // 2
        x_mid = f(mid)
        if x_mid == x_y:
            y = mid
            break
        elif x_mid < x_y:
            lo = mid + 1
        elif x_mid > x_y:
            hi = mid - 1
    upper_bound = next_prime(y)
    lower_bound = previous_prime(y)
    for abs in range(lower_bound, upper_bound):
        q_plus_p, ok = iroot(abs**2 + 4 * n, 2)
        if ok:
            F = PolynomialRing(ZZ, 'x')
            x = F.gen()
            eq = x**2 - q_plus_p * x + n
            p1, p2 = eq.roots()
            print(
                search(
                    r"W1\{[\x20-\x7e]+\}".encode(),
                    ARC4.new(int(p1[0]).to_bytes(64)).decrypt(ct) + ARC4.new(int(p2[0]).to_bytes(64)).decrypt(ct)
                ).group(0).decode()
            )
            break

if __name__ == "__main__":
    main()
