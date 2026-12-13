from math import gcd
from secrets import randbelow
from Crypto.Util.number import getPrime, bytes_to_long


class Paillier(object):
    def __init__(self):
        self.p = getPrime(512)
        self.q = getPrime(512)
        self.n = self.p * self.q
        self.n2 = self.n * self.n
        self.g = self.n + 1

        while True:
            self.r = randbelow(self.n)
            if 1 < self.r < self.n and gcd(self.r, self.n) == 1:
                break

    def encrypt(self, msg):
        m = bytes_to_long(msg)
        if m >= self.n:
            raise ValueError("message too large")

        c = pow(self.g, m, self.n2) * pow(self.r, self.n, self.n2) % self.n2
        return c


paillier = Paillier()
FLAG = open("flag", "rb").read().strip()
ct = paillier.encrypt(FLAG)

print(f"n = {paillier.n}")
print(f"g = {paillier.g}")
print(f"ciphertext = {ct}")

msg = input("Input message: ").encode()
assert 0 < len(msg) <= 100
print(paillier.encrypt(msg))
