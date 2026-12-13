#!/usr/bin/env python3
from ast import literal_eval
from sage.all import *
from Crypto.Util.number import long_to_bytes

a = 13545051726494176090
p = 16535112829756995787

def main() -> None:
    ct = literal_eval(open('output.txt').read())
    flag = ""
    for c2 in ct:
        if kronecker(c2, p) == 1:
            flag += "1"
        else:
            flag += "0"
    print(long_to_bytes(int(flag,2)))
if __name__ == "__main__":
    main()
