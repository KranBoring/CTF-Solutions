#!/usr/bin/env python3

def main() -> None:
    data = open('flag.txt','rb').read()
    print(repr(data[:8].hex()))

if __name__ == "__main__":
    main()
