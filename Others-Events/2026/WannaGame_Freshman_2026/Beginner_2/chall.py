#!/usr/bin/env python3
from random import randint

a = 13545051726494176090
p = 16535112829756995787

FLAG = b'W1{????????????????????????}'


def enc(flag):
    ct = []
    pt = ''.join([bin(i)[2:].zfill(8) for i in flag])
    for b in pt:
        e = randint(1, p - 1)  # p - 1 avoids e = p where a^p == a
        n = pow(a, e, p)
        if b == '1':
            ct.append(n)
        else:
            n = -n % p
            ct.append(n)
    return ct


print(enc(FLAG))