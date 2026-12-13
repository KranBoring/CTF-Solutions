#!/usr/bin/env python3
from functools import reduce
from Crypto.Util.strxor import strxor
from CTF_Crypto_Attack.RSA import common_factor_gcd, decrypt_crt

def main() -> None:
    pairs = [tuple(map(int, line.split())) for line in open("output.txt")]
    cts, mods = zip(*pairs)
    factors = common_factor_gcd(mods)
    pts = [decrypt_crt(ct, factors[mod], type=bytes).rjust(69, b"\x00") for ct, mod in zip(cts, mods)]
    print(reduce(strxor, pts))

if __name__ == "__main__":
    main()