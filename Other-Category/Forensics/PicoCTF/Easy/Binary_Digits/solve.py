#!/usr/bin/env python3
from more_itertools import chunked

def main() -> None:
   data = open('digits.bin').read()
   flag = bytes([int(''.join(b), 2) for b in chunked(data, 8)])
   with open('flag.png', 'wb') as f:
      f.write(flag)

if __name__ == "__main__":
   main()
