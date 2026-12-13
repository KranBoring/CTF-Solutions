#!/usr/bin/env python3
from cipher import STREAM
from CTF_Crypto_Attack.Util import parallel_bruteforce

ct = bytes.fromhex("c615a6cbc4bbf37fe65af240813248140925f2afb31f6c6b5bf71cdfa151fcd55999cf95e2eb9313fc75afe39d1bf836ef14931afe19e16a7c16a1bb41d5abe5d124991d")

def init(obj, ct):
    global _STREAM, _C
    _STREAM = obj
    _C = ct

def check(seed):
    cipher = _STREAM(seed, 32)
    flag = cipher.decrypt(_C)
    if flag.startswith(b"DH{") and flag.endswith(b"}"):
        return flag
    return None

def main() -> None:
    flag = parallel_bruteforce(range((1 << 31) + 1, (1 << 32) + 1), check, initializer=init, initargs=(STREAM, ct))
    print(flag)
if __name__ == "__main__":
    main()
