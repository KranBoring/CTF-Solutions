#!/usr/bin/env python3
from json import load
from CTF_Crypto_Attack.RSA import decrypt

def main() -> None:
    with open('output.txt') as f:
        data = load(f)
    ins1 = data['instance1']
    n, q, e, c1 = int(ins1['n']), int(ins1['a']), ins1['e'], int(ins1['c1'])
    p = n // q
    print(decrypt(c1, e=e, fs=[q, p]))


if __name__ == "__main__":
    main()
