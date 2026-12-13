#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseHttpOracle
from CTF_Crypto_Attack.Symmetric import recover_poly1305_key, forge_poly1305_tag
from operator import xor
from itertools import starmap

url = "https://aes.cryptohack.org/parroted_nonce"
P_goal = b"give me the flag"


def main() -> None:
   oracle = BaseHttpOracle(url)
   pt0, pt1 = b"\x00" * 16, b"\x11" * 16

   ad0, c0, n0, t0 = map(bytes.fromhex, oracle.get_json(f"encrypt/{pt0.hex()}/").values())
   ad1, c1, n1, t1 = map(bytes.fromhex, oracle.get_json(f"encrypt/{pt1.hex()}/").values())
   
   r, s = recover_poly1305_key(c0, t0, c1, t1, ad0, ad1)
   C_goal = bytes(starmap(xor, zip(starmap(xor, zip(P_goal, pt0)), c0)))
   T_goal = forge_poly1305_tag(r, s, C_goal, ad0)

   flag = oracle.get_json(f"decrypt/{n0.hex()}/{C_goal.hex()}/{T_goal.hex()}/{ad0.hex()}/")
   print(bytes.fromhex(flag['plaintext']).decode())

if __name__ == "__main__":
   main()
