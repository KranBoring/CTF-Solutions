#!/usr/bin/env python3
from CTF_Crypto_Attack.Util import BaseHttpOracle
from CTF_Crypto_Attack.Symmetric import craft_gcm_polyglot

url = "https://aes.cryptohack.org/unseen_newt"
P_goal = b'give me the flag'
aad = b"CryptoHack"
nonce = b"\x00" * 12
key1, key2 = b"\x00" * 16, b"\x01" * 16

class Oracle(BaseHttpOracle):
   def upload(self, *args):
      key, nonce, ciphertext, tag = args
      return self.get_json(f"upload/{key.hex()}/{nonce.hex()}/{ciphertext.hex()}/{tag.hex()}/")
   def download(self, *args):
      key, nonce, ciphertext, tag, receipt = args
      return self.get_json(f"download/{key.hex()}/{nonce.hex()}/{ciphertext.hex()}/{tag.hex()}/{receipt.hex()}/")

def main() -> None:
   oracle = Oracle(url)

   
   ct, tag = craft_gcm_polyglot(
      [key1, key2],
      nonce,
      placements=[(0, 0, P_goal)],
      aad=aad
   )
   
   receipt = bytes.fromhex(oracle.upload(key2, nonce, ct, tag)['receipt'])
   flag = bytes.fromhex(oracle.download(key1, nonce, ct, tag, receipt)['plaintext']).decode()
   print(flag)
if __name__ == "__main__":
   main()
