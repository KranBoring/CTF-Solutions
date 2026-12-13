#!/usr/bin/env python3
from base64 import b64decode
from CTF_Crypto_Attack.Util import magical_decode

def main() -> None:
   with open("flag.png","wb") as f:
      f.write(b64decode(open('logs.txt').read()))
   cipher = "61636164656D797B666F72656E736963735F616E616C797369735F69735F616D617A696E675F61626531643662617D"
   print(magical_decode(cipher))
   
if __name__ == "__main__":
   main()
