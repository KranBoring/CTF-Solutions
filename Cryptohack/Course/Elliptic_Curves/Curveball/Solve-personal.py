#!/usr/bin/env python3
from json import dumps
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
from fastecdsa.curve import P256 as c
from sage.all import EllipticCurve, GF

io = remote('socket.cryptohack.org', 13382) 
E = EllipticCurve(GF(c.p), [c.a, c.b])
bing_x, bing_y = 0x3B827FF5E8EA151E6E51F8D0ABF08D90F571914A595891F9998A5BD49DFA3531, 0xAB61705C502CA0F7AA127DEC096B2BBDC9BD3B4281808B3740C320810888592A
Q_bing = E(bing_x, bing_y)

def main() -> None:
    '''
    oracle = BaseSocketOracle(io)
    payload = {'private_key':c.q + 1, 'host':'www.bing.com', 'curve':'', 'generator':(bing_x, bing_y)}

    oracle.clear_banner()
    oracle.io.sendline(dumps(payload).encode())
    oracle.io.interactive()
    oracle.close()'''
    
    oracle = BaseSocketOracle(io)
    d = 2
    g = pow(d, -1 ,c.q) * Q_bing
    payload = {'private_key':d, 'host':'www.bing.com', 'curve':'', 'generator':(int(g[0]), int(g[1]))}

    oracle.clear_banner()
    oracle.io.sendline(dumps(payload).encode())
    oracle.io.interactive()
    
if __name__ == "__main__":
    main()
