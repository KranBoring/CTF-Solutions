#!/usr/bin/env python3
from itertools import combinations
from CTF_Crypto_Attack.RSA import hastad_s_broadcast
from CTF_Crypto_Attack.Util import parsers

def main() -> None:
    NS, es, CTS = parsers('output.txt', multi_value=True).values()
    for combo in combinations(zip(CTS, NS), 3):
        cts, ns = zip(*combo)
        if (res := hastad_s_broadcast(cts=list(cts), ns=list(ns))) is not None:
            print(res)
            break
if __name__ == "__main__":
    main()
