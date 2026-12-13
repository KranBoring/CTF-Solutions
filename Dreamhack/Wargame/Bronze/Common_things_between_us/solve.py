#!/usr/bin/env python3
from collections import defaultdict
from functools import reduce
from itertools import combinations
from math import gcd, prod
from Crypto.Util.number import isPrime
from Crypto.Util.strxor import strxor


def main() -> None:
    pairs = [tuple(map(int, line.split())) for line in open("output.txt")]
    cts, mods = zip(*pairs)
    factors = defaultdict(list)
    for combo in combinations(mods, 2):
        res = gcd(*combo)
        if res != 1 and isPrime(res):
            if res not in factors[combo[0]]:
                factors[combo[0]].append(res)
            if res not in factors[combo[1]]:
                factors[combo[1]].append(res)
    pt = []
    for ct, mod in zip(cts, mods):
        T = prod(factor - 1 for factor in factors[mod])
        d = pow(0x10001, -1, T)
        pt.append(pow(ct, d, mod).to_bytes(69, 'big'))
    print(reduce(strxor, pt))
if __name__ == "__main__":
    main()
