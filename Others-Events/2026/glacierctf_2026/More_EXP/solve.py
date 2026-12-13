#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseSocketOracle, parsers
from CTF_Crypto_Attack.RSA import common_modulus_external
from json import dumps
from pwn import remote

io = remote("challs.glacierctf.com", 13374)

class Oracle(BaseSocketOracle):
   def send_e(self, e):
      self.io.recvuntil(b'> ')
      self.io.sendline(dumps({"e":e}).encode())
      return parsers(self.io.recvline().strip().decode()).values()
   def send_msg_e(self,msg :int,e):
      self.io.recvuntil(b'> ')
      self.io.sendline(dumps({"e":e,"msg":msg}).encode())
      return parsers(self.io.recvline().strip().decode()).values()
   

def main() -> None:
   oracle = Oracle(io)
   ct1 = next(iter(oracle.send_e(65537)))
   ct2 = next(iter(oracle.send_e(65538)))
   N = next(iter(oracle.send_msg_e(-1, 65537))) + 1
   flag = common_modulus_external(ct1, ct2, 65537, 65538, N)
   print(flag)

if __name__ == "__main__":
   main()
