from sage.all import next_prime, randrange, Zmod, RealField
from Crypto.Cipher import ARC4

p = next_prime(randrange(2**512))
q = next_prime(randrange(2**512))
n = p * q

x = RealField(512)(1)
y = next_prime(abs(p-q))
for itr in range(10_000):
    x = (6*x**7 + y) / (7*x**6)

print(n)
print(x)
flag = open("flag.txt", "rb").read()
print(ARC4.new(p.to_bytes(64)).encrypt(flag).hex())