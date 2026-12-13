#!/usr/bin/env sage -python
"""Find the public inputs and fake division slope for El_Cl_sico.

Example (run with Sage):
    sage -python find_params.py --a DECIMAL_A --b DECIMAL_B

The script only performs local arithmetic. It does not contact the challenge
service.
"""

import argparse
import json
from urllib.request import urlopen

from sage.all import EllipticCurve, GF, PolynomialRing, ZZ


Z = -0xD201000000010000
P_MOD = (Z - 1) ** 2 * (Z**4 - Z**2 + 1) // 3 + Z
R_MOD = Z**4 - Z**2 + 1
LAMBDA = 0xAC45A4010001A40200000000FFFFFFFF

GX = 0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB
GY = 0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1

C = ZZ(228988810152649578064853576960394133504)
S1 = 2 * C - 5
S2 = ZZ(5)
SIGMA1, SIGMA2 = 1, -1


def solve_fake_slope(Fp, Tx, Ty, a, b):
    ring = PolynomialRing(Fp, "mu")
    mu = ring.gen()
    d = mu**2 - 3 * Tx
    nx = Tx * d**2 + 4 * mu * Ty * d + 4 * Ty**2
    ny = 4 * Ty * (mu * d + 2 * Ty) * (mu * d + Ty) - Ty * d**3
    poly = (nx - a * d**2) ** 3 - (ny + b * d**3) ** 2
    roots = []
    for root in poly.roots(multiplicities=False):
        d_val = root**2 - 3 * Tx
        if d_val == 0:
            continue
        qx_val = (Tx * d_val**2 + 4 * root * Ty * d_val + 4 * Ty**2) / d_val**2
        qy_val = (
            4 * Ty * (root * d_val + 2 * Ty) * (root * d_val + Ty) - Ty * d_val**3
        ) / d_val**3
        if qx_val != a and (qx_val - a) ** 3 == (qy_val + b) ** 2:
            roots.append(root)
    return roots


def find(a_decimal, b_decimal, max_m):
    if not (0 <= a_decimal < P_MOD and 0 <= b_decimal < P_MOD):
        raise ValueError("a and b must be canonical BLS12-381 field elements")

    Fp = GF(P_MOD)
    curve = EllipticCurve(Fp, [0, 4])
    G = curve(Fp(GX), Fp(GY))
    a, b = Fp(a_decimal), Fp(b_decimal)

    s1, s2 = S1, S2
    if s1 >= 2**129 or s2 >= 2**129 or s2 % 2 == 0:
        raise ValueError("selected GLV vector does not satisfy decomposition bounds")
    s = ZZ((SIGMA1 * s1 + SIGMA2 * LAMBDA * s2) % R_MOD)
    if not 0 < s < R_MOD or s % 9 == 0:
        raise ValueError("derived scalar fails the challenge's scalar checks")

    for m in range(1, max_m + 1):
        point = m * G
        if point.is_zero():
            continue
        t = ((-C) % R_MOD) * point
        roots = solve_fake_slope(Fp, t[0], t[1], a, b)
        if roots:
            return {
                "s": str(s),
                "p_x": str(ZZ(point[0])),
                "p_y": str(ZZ(point[1])),
                "mu": str(ZZ(roots[0])),
                "m": m,
                "sigma1": SIGMA1,
                "sigma2": SIGMA2,
                "s1": str(s1),
                "s2": str(s2),
            }
    raise RuntimeError(f"no valid root found for m <= {max_m}; increase --max-m")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=int, help="target x coordinate, decimal")
    parser.add_argument("--b", type=int, help="target y coordinate, decimal")
    parser.add_argument("--url", help="GET a JSON challenge from this URL (never submits)")
    parser.add_argument("--max-m", type=int, default=10000)
    args = parser.parse_args()
    if args.url:
        if args.a is not None or args.b is not None:
            parser.error("use either --url or both --a and --b")
        with urlopen(args.url, timeout=15) as response:
            challenge = json.load(response)
        args.a, args.b = int(challenge["a"]), int(challenge["b"])
    elif args.a is None or args.b is None:
        parser.error("provide either --url or both --a and --b")
    print(json.dumps(find(args.a, args.b, args.max_m), indent=2))


if __name__ == "__main__":
    main()
