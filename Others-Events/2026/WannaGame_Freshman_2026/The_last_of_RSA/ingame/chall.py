from sage.all import next_prime, randrange, Zmod, RealField
from Crypto.Cipher import ARC4
from gmpy2 import iroot

p = next_prime(randrange(2**512))
q = next_prime(randrange(2**512))
n = p * q
print(type(n))
x = RealField(512)(1)
y = next_prime(abs(p-q))
p_q, ok = iroot(abs(p - q) ** 2 + 4 * n, 2)
print(q + p)
print(p_q)
print(ok)
print("__________________")
print(x, y)
print(int(y).bit_length())
print(type(y))
for itr in range(10_000):
    x = (6*x**7 + y) / (7*x**6)

print(n)
print(x)
#flag = open("flag.txt", "rb").read()
#print(ARC4.new(p.to_bytes(64)).encrypt(flag).hex())