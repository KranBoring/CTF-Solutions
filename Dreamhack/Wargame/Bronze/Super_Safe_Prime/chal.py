from math import isqrt
from Crypto.Util.number import getPrime, isPrime, bytes_to_long

while True:
    p = getPrime(512)
    if isPrime(q := 2 * p ** 3 + 2 * isqrt(p) + 1):
        break

n = p * q
e = 65537
m = open("flag", "rb").read()
c = pow(bytes_to_long(m), e, n)

print(f"n = {n}")
print(f"c = {c}")