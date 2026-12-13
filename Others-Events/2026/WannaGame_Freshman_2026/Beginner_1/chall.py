import os

def XOR(a, b):
    return bytes([x ^ y for x, y in zip(a, b)])

FLAG = b"W1{????????????????????????}"

n = len(FLAG)
b = os.urandom(n)
d = os.urandom(n)
e = os.urandom(n)

a = XOR(FLAG, b)
c = XOR(d, e)
f = XOR(a, c)
g = XOR(b, d)

with open("output.txt", "w") as out:
    out.write(f"f = {f.hex()}\n")
    out.write(f"g = {g.hex()}\n")
    out.write(f"e = {e.hex()}\n")