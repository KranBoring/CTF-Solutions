#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle
from pwn import remote
import hashlib
from Crypto.Util.number import bytes_to_long
from ecdsa.ecdsa import generator_192, Public_key, Private_key

io = remote('socket.cryptohack.org', 13381)

g = generator_192
n = g.order()
goal = 'unlock'

class Oracle(BaseSocketOracle):
    def sign(self):
        return self.send_json({"option":"sign_time"})
    def verify(self, msg, sig):
        return self.send_json({"option":"verify", "msg":msg, "r": hex(sig.r), "s": hex(sig.s)})

def sha1(data):
    sha1_hash = hashlib.sha1()
    sha1_hash.update(data)
    return sha1_hash.digest()

def main() -> None:
    oracle = Oracle(io)
    oracle.clear_banner()

    msg, r, s = oracle.sign().values()
    r, s = tuple(map(int, [r, s], [16, 16]))
    z = bytes_to_long(sha1(msg.encode()))

    for k in range(60):
        R_check = k * g
        if R_check.x() is None:
            continue
        elif R_check.x() % n == r:
            d = ((s * k - z) * pow(r, -1, n)) % n
            break
    pubkey = Public_key(g, g * d)
    privkey = Private_key(pubkey, d)
    z_goal = bytes_to_long(sha1(goal.encode()))
    sig = privkey.sign(z_goal, 10)

    flag = oracle.verify(goal, sig)['flag']
    print(flag)

if __name__ == "__main__":
    main()
