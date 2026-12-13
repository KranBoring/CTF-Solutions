#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import lfsr_keystream_generator
from CTF_Crypto_Attack.Util import bits_to_bytes
from Crypto.Cipher import AES
def main() -> None:
    lsfr = [0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1]
    taps = [63, 61, 60, 58]
    ciphertext = bytes.fromhex("5fdec2e502a7c8d5951f41da4b0e0057fa1c4a5dcf3ecb8affd53e58f05cdfb138338e7e04fbddef0c6260a4eb758417")
    keystream = lfsr_keystream_generator(lsfr, taps, 16 * 8)
    key = bits_to_bytes(keystream)
    cipher = AES.new(key, AES.MODE_ECB)
    flag = cipher.decrypt(ciphertext)
    print(flag.decode())
if __name__ == "__main__":
    main()