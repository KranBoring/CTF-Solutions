import sys

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

FLAG = b"W1{fake_flag_for_local_testing}"
BLOCK_SIZE = 16

outer_key = get_random_bytes(BLOCK_SIZE)
inner_key = get_random_bytes(BLOCK_SIZE)
cipher_k1 = AES.new(outer_key, AES.MODE_ECB)
cipher_k2 = AES.new(inner_key, AES.MODE_ECB)

BANNER = """=== Hidden-Chain Service ===
Commands (one per line, everything hex-encoded):
  enc                    Encrypt the secret. Reply: hex(IV || ciphertext), IV = first 16 bytes.
  chk <iv_hex> <ct_hex>  Decrypt your own message (16-byte IV, ciphertext in 16-byte blocks)
                         and check its padding: OK | PADDING_ERROR | BAD_INPUT
  help                   Show this message.
  quit                   Close the connection.
ready."""


def xor(left: bytes, right: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(left, right))


def encrypt(iv: bytes, plaintext: bytes) -> bytes:
    plaintext = pad(plaintext, BLOCK_SIZE)
    chain_value, ciphertext = iv, b""
    for offset in range(0, len(plaintext), BLOCK_SIZE):
        block = plaintext[offset:offset + BLOCK_SIZE]
        chain_value = cipher_k1.encrypt(xor(block, chain_value))
        ciphertext += cipher_k2.encrypt(chain_value)
    return ciphertext


def decrypt(iv: bytes, ciphertext: bytes) -> bytes:
    previous_value, plaintext = iv, b""
    for offset in range(0, len(ciphertext), BLOCK_SIZE):
        chain_value = cipher_k2.decrypt(ciphertext[offset:offset + BLOCK_SIZE])
        plaintext += xor(cipher_k1.decrypt(chain_value), previous_value)
        previous_value = chain_value
    return plaintext


def respond(message: str):
    print(message, flush=True)


respond(BANNER)
secret = inner_key + FLAG

while True:
    print("> ", end="", flush=True)
    line = sys.stdin.readline()
    if not line:
        break
    parts = line.split()
    if not parts:
        continue
    command, *arguments = parts
    if command == "enc":
        iv = get_random_bytes(BLOCK_SIZE)
        respond("Here is the ciphertext: " + (iv + encrypt(iv, secret)).hex())
    elif command == "chk":
        try:
            iv, ciphertext = (bytes.fromhex(item) for item in arguments)
        except ValueError:
            respond("BAD_INPUT: usage is chk <iv_hex> <ct_hex>, both arguments hex-encoded")
            continue
        if len(iv) != BLOCK_SIZE or not ciphertext or len(ciphertext) % BLOCK_SIZE:
            respond("BAD_INPUT: iv must be 16 bytes, ciphertext a non-empty multiple of 16 bytes")
            continue
        try:
            unpad(decrypt(iv, ciphertext), BLOCK_SIZE)
            respond("OK: padding is valid")
        except ValueError:
            respond("PADDING_ERROR: padding is invalid")
    elif command == "help":
        respond(BANNER)
    elif command == "quit":
        respond("bye")
        break
    else:
        respond("UNKNOWN_COMMAND: type help to list the available commands")
