#!/usr/bin/env python3
from Crypto.Util.number import *


class myRSA:
    def __init__(self, size):
        self.p = getPrime(size // 2)
        self.q = getPrime(size // 2)

        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)

        while True:
            try:
                self.e = getRandomRange(0, self.n)
                self.d = pow(self.e, -1, self.phi)
                break
            except:
                continue

    def encrypt(self, m):
        return pow(m, self.e, self.n)

    def decrypt(self, c):
        return pow(c, self.d, self.n)

    def add(self, m1, m2):
        assert 0 <= m1 < self.n and 0 <= m2 < self.n

        c1 = self.encrypt(m1)
        c2 = self.encrypt(m2)

        return self.decrypt(c1 + c2)


if __name__ == "__main__":
    bitlen = 2048
    rsa = myRSA(bitlen)

    challenge = 0
    for i in range(1024):
        if getRandomRange(0, 8):  # A lot of more 1's than 0's!
            challenge |= 1 << i

    print(f"challenge = {challenge:b}")

    bitlen = challenge.bit_length()

    # 2.0 should be enough for Exponentiation by squaring
    # add_chance = round(bitlen * 2.0)
    # But no way lol
    add_chance = round(bitlen * 0.15)
    cnt = 0

    try:
        while True:
            cmd = input("cmd: ")

            if cmd == "add":
                if cnt > add_chance:
                    print("You're out of chances!")
                    break
                else:
                    cnt += 1
                    m1 = int(input("m1: "))
                    m2 = int(input("m2: "))

                    print(f"result = {rsa.add(m1, m2)}")

            elif cmd == "answer":
                ans = int(input("answer: "))
                if ans == rsa.decrypt(challenge):
                    print("Correct! Here's the flag: " + open("flag", "r").read())
                else:
                    print("Wrong!")
                break

            else:
                break
    except:
        pass
