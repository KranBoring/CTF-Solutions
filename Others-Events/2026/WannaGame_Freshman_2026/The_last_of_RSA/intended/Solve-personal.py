#!/usr/bin/env python3
from sage.all import RealField, next_prime, previous_prime, PolynomialRing, ZZ
from CTF_Crypto_Attack.Util import show_flags
from Crypto.Cipher import ARC4
from gmpy2 import iroot

n = 13701435834231795662465011816302512507375460009212394487893132552855908695218242380349331092791208649459434721903521656294270246533185578402884756180357195948846347092343641204482062612083405467282702956213889058474420334836457312990806244899157892111717429824303708533277961906524155987616560552257437447377
x_y = RealField(512)("8.07997843255457610458880462409804119140551462166991282836651457272361422044781271191269939047142788379409367336697638738053976511994725112778004981064504e21")
ct = bytes.fromhex("a183de7832f50b618ef284300c7a66f8d0d8b3022ac03ca7a37751c5235c08d6b648d3dbaf3aaffa0abb23e69afdd823")

def main() -> None:
    y = int(x_y ** 7)
    upper_bound = next_prime(y)
    lower_bound = previous_prime(y)
    for abs in range(lower_bound, upper_bound):
        q_plus_p, ok = iroot(abs**2 + 4 * n, 2)
        if ok:
            F = PolynomialRing(ZZ, 'x')
            x = F.gen()
            eq = x**2 - q_plus_p * x + n
            p1, p2 = eq.roots()
            show_flags(ARC4.new(int(p1[0]).to_bytes(64)).decrypt(ct) + ARC4.new(int(p2[0]).to_bytes(64)).decrypt(ct), 'W1')
            break

if __name__ == "__main__":
    main()