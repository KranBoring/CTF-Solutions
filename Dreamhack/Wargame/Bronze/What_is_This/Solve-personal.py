#!/usr/bin/env python3
from base64 import b64decode

def main() -> None:
    data = open('prob.txt','rb').read()
    while not data.startswith(b"DH{"):
        data = b64decode(data)
    print(data)

if __name__ == "__main__":
    main()
