#!/usr/bin/env python3
from pathlib import Path
from more_itertools import chunked

hex_list = [(hex(i)[2:].zfill(2).upper()) for i in range(256)]

def main() -> None:
    enc_list = Path('encfile').read_text()
    enc_list = chunked(enc_list, 2)
    plain = []
    for byte in enc_list:
        enc = ''.join(byte)
        index = hex_list.index(enc)
        plain.append(bytes.fromhex(hex_list[(index - 128) % 256]))
    plain = b''.join(plain)
    with Path('flag.png') as f:
        f.write_bytes(plain)
if __name__ == "__main__":
    main()
