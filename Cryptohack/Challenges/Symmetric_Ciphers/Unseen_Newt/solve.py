#!/usr/bin/env python3
from more_itertools import chunked
from CTF_Crypto_Attack.Util import BaseHttpOracle, get_gcm_field, bytes_to_ghash_elem, ghash_elem_to_bytes, ghash_pad, ghash_blocks, ghash
from Crypto.Cipher import AES
from sage.all import PolynomialRing

url = "https://aes.cryptohack.org/unseen_newt"
P_goal = b'give me the flag'
aad = b"CryptoHack"

class Oracle(BaseHttpOracle):
   def upload(self, *args):
      key, nonce, ciphertext, tag = args
      return self.get_json(f"upload/{key.hex()}/{nonce.hex()}/{ciphertext.hex()}/{tag.hex()}/")
   def download(self, *args):
      key, nonce, ciphertext, tag, receipt = args
      return self.get_json(f"download/{key.hex()}/{nonce.hex()}/{ciphertext.hex()}/{tag.hex()}/{receipt.hex()}/")

def aes_mac_key(key) -> bytes:
   cipher = AES.new(key, AES.MODE_ECB)
   return cipher.encrypt(b"\x00" * 16)

def mask(key, nonce):
   cipher = AES.new(key, AES.MODE_ECB)
   return cipher.encrypt(nonce + b"\x00\x00\x00\x01")

def decrypt(key, nonce, ciphertext, tag):
   if len(key) != 16 or len(nonce) != 12 or len(tag) != 16:
      raise ValueError("Invalid parameters")
   cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
   cipher.update(b"CryptoHack")
   return cipher.decrypt_and_verify(ciphertext, tag)

def main() -> None:
   oracle = Oracle(url)

   key = b"\x00" * 16
   nonce = b"\x00" * 12
   ciphertext = AES.new(key, AES.MODE_GCM, nonce=nonce).encrypt(P_goal)

   F = get_gcm_field()
   poly = PolynomialRing(F, "C")
   C_dh = poly.gen()
   key_fake = b"\x01" * 16
   h1 = bytes_to_ghash_elem(aes_mac_key(key))
   h2 = bytes_to_ghash_elem(aes_mac_key(key_fake))
   auth_data = list(bytes_to_ghash_elem(bytes(block)) for block in chunked(ghash_pad(aad, ciphertext + b"\x00" * 16), 16))
   const = auth_data[0] * (h1 ** 4 + h2 ** 4) + auth_data[1] * (h1 ** 3 + h2 ** 3) + auth_data[3] * (h1 ** 1 + h2 ** 1) +  bytes_to_ghash_elem(mask(key, nonce)) + bytes_to_ghash_elem(mask(key_fake, nonce))
   eq = C_dh * (h1 ** 2 + h2 ** 2) + const
   C_fake = ghash_elem_to_bytes(eq.roots()[0][0])
   ct_payload = ciphertext + C_fake
   """
   tag = ghash_elem_to_bytes(ghash(ghash_blocks(ad, ct_payload), h2) + bytes_to_ghash_elem(mask(key_fake, nonce))) 
   pt = decrypt(key_fake, nonce, ct_payload, tag)
   print(pt)
   tag = ghash_elem_to_bytes(ghash(ghash_blocks(ad, ct_payload), h1) + bytes_to_ghash_elem(mask(key, nonce))) 
   pt = decrypt(key, nonce, ct_payload, tag)
   print(pt)
   """
   tag = ghash_elem_to_bytes(ghash(ghash_blocks(aad, ct_payload), h2) + bytes_to_ghash_elem(mask(key_fake, nonce)))
   receipt = bytes.fromhex(oracle.upload(key_fake, nonce, ct_payload, tag)['receipt'])
   flag = bytes.fromhex(oracle.download(key, nonce, ct_payload, tag, receipt)['plaintext']).decode()
   print(flag)
if __name__ == "__main__":
   main()
