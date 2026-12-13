#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import cube_root

def main() -> None:
    with open("values") as f:
        N = int(f.readline().strip())
        e = int(f.readline().strip())
        c = int(f.readline().strip())
    print(cube_root(c, N))

if __name__ == "__main__":
    main()
