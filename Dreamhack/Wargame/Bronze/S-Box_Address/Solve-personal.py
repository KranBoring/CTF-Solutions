#!/usr/bin/env python3
from itertools import cycle, starmap
from operator import xor
from CTF_Crypto_Attack.SCA import INV_SBOX, SBOX
ciphertext = [
  233,  67, 254,  85,  46,  68,  18, 224,   3,  33,  99,
  140, 146, 114, 151, 176,  44,  89, 159,  76,  74, 232,
  186,  38, 168, 250, 105, 168, 198, 148, 252,  31, 106,
   33,  36, 254, 220, 235, 121,  46,  35,  41, 101,  81,
   41,  58,  23, 234,  44, 178,   0,  44, 251, 108, 104,
  176,  44,  50, 174,  95, 146, 187, 173, 222
]
def main() -> None:
    key = b"1q2w3e4\x00"
    key_sbox = [SBOX[c] for c in key]
    ct_inv_sbox = [INV_SBOX[c] for c in ciphertext]
    flag = b''.join([INV_SBOX[c] for c in starmap(xor, zip(ct_inv_sbox, cycle(key_sbox)))]).decode()
    print(flag)
    '''
    flag_s_xor_key_s = [INV_SBOX[c] for c in ciphertext]
    head_known = [SBOX[c] for c in b"B1N4RY{"]
    key = bytes(INV_SBOX[c] for c in starmap(xor, zip(flag_s_xor_key_s, head_known)))
    print(INV_SBOX[SBOX[b'}'[0]] ^ flag_s_xor_key_s[-1]])
    print(key)
    print(len(ciphertext))
    '''
if __name__ == "__main__":
    main()
