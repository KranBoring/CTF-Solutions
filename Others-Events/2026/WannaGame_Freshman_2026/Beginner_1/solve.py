#!/usr/bin/env python3
from pwn import xor # pip install pwntools

f = '30271c2f2321c0a06bfeb8f64df0ca072b048fe963e8fe6ebef261'
g = 'e22d18f0944acef036f8554431459300fd24c2d9512c7a6908d3bc'
e = '853b7fade802600f05369fed11866d69a57f1f5971afd668fa4da0'
f, g , e = map(bytes.fromhex, [f, g, e])

def main() -> None:
    print(xor(f, g, e).decode())

if __name__ == "__main__":
    main()
