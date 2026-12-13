# solve_xor.py - sample local solver (player-side)
import hashlib

# Replace this with the cipher hex shown on /dashboard
cipher_hex = "REPLACE_WITH_CIPHER_HEX"
C = bytes.fromhex(cipher_hex)
pw = "REPLACE_WITH_RECOVERED_PW"

def keystream_from_password(pw, size):
    out = b''
    i = 0
    while len(out) < size:
        out += hashlib.sha256(f"{pw}:{i}".encode()).digest()
        i += 1
    return out[:size]

if cipher_hex.startswith("REPLACE"):
    print("Edit solve_xor.py: set cipher_hex and pw values from challenge")
else:
    ks = keystream_from_password(pw, len(C))
    flag = bytes(a ^ b for a,b in zip(C, ks))
    print(flag)
    try:
        print(flag.decode())
    except:
        pass
