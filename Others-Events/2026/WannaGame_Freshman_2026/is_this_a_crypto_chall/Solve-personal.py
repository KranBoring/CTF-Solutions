#!/usr/bin/env python3
from pwn import xor
def main() -> None:
    with open('jpgpngjpeg.png', 'rb') as f:
        data = f.read()
    key_maybe, info = data[:8], data[8:]
    with open('6d616769635f6279746573.png', 'rb') as f:
        data1 = f.read()
    info1 = data1[8:]
    with open('jpgpngjpeg_new.png', 'wb') as f:
        f.write(key_maybe + xor(info1, info))

if __name__ == "__main__":
    main()
