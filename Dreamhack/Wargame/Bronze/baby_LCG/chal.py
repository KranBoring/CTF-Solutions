from secrets import randbelow

class LCG:
    def __init__(self, seed: int, a: int, b: int, m: int):
        self.x = seed
        self.a = a
        self.b = b
        self.m = m

    def next(self) -> int:
        self.x = (self.a * self.x + self.b) % self.m
        return self.x


m = 4294967291
lcg = LCG(seed=randbelow(m), a=randbelow(m), b=randbelow(m), m=m)

for _ in range(4):
    print(lcg.next())

for _ in range(4):
    if int(input()) != lcg.next():
        exit()

print(open("flag").read())
