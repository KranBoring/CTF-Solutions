#!/usr/bin/env python3
from math import prod
from CTF_Crypto_Attack.Hash import fastcoll_md5
from CTF_Crypto_Attack.Util import BaseSocketOracle, parallel_bruteforce
from pwn import remote
from Crypto.Util.number import bytes_to_long, isPrime, sieve_base
from itertools import count
from re import search

class Oracle(BaseSocketOracle):
    def sign(self, p):
        return self.send_json({'option':'sign','prime':p})
    def check(self, p, a, sig):
        return self.send_json({'option':'check','prime':p,'a':a, "signature":sig})

def check(_):
    p1, p2 = fastcoll_md5()
    if p1[0] == 0 or p2[0] == 0:
        return None
    p1_int = bytes_to_long(p1)
    p2_int = bytes_to_long(p2)
    if ((res := isPrime(p1_int)) and not isPrime(p2_int)) or (isPrime(p2_int) and not isPrime(p1_int)):
        return (p1_int if res else p2_int, p2_int if res else p1_int)
    return None


def main() -> None:
    from time import time
    start = time()
    #prime, comp = parallel_bruteforce(count(0), check, max_workers=14, chunk_size=1)
    prime = 34686872466891966323605663571281557944830323759166547583704133140750660328601798180499357417103972501847543723789113615714147494238343969340244567058545687939605768929709533602821333646427048850676270641260277428830350650438822982851901325305796479631506439847997883777135659373088697418866638137885020943367
    comp = 34686872466891966323605663571281557944830323774910951516265567837435133632054427225713036672235500942798673825198273787034682297678752423063685722377427268541223424622221748176363705443606788116338543894638715356704028289369092610851750037789608000946415221725069295226559343745307843373807626076252868998151

    io = remote('socket.cryptohack.org', 13392)
    oracle = Oracle(io)
    oracle.clear_banner(timeout=10)

    sig = oracle.sign(prime)['signature']
    flag = search(r"crypto\{[\x20-\x7e]+\}",oracle.check(comp, prod(sieve_base[:60]), sig)['msg']).group(0)
    print(flag)
    print(f"Thời gian chạy: {(time() - start):.2f}s")

if __name__ == "__main__":
    main()

