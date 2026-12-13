#!/usr/bin/env python3

from more_itertools import chunked


zw_to_bit = {
    "\u200b": "00",  
    "\u200c": "01",  
    "\u200d": "10",  
    "\ufeff": "11",
}

def zw_to_bytes(b:str) -> bytes:
    chunks = [zw_to_bit[data] for data in b]
    byte = int(''.join(chunks), 2)
    return bytes([byte ^ 0x37])


def main() -> None:
    data = open("gyulisyummy.txt",encoding="utf-8").readlines()
    flag = b""
    for line in data:
        for zw in chunked(line, 5):
            if '\n' not in zw:
                flag += zw_to_bytes(zw[1:])
    print(flag.decode())

if __name__ == "__main__":
    main()
