from Crypto.Util.number import getPrime
from random import randrange
from os import getenv

FLAG = getenv('FLAG', 'x3c{fake_flag}')
BITSIZE = 1024
complexity = 100

class RNG:
    def __init__(self, BITSIZE: int, complexity: int):
        self.p = getPrime(BITSIZE)
        self.complexity = complexity
        self.seeds = [randrange(self.p) for _ in range(complexity)]
        self.seeds.sort()
        self.state = [1] * complexity

    def step(self):
        for idx in range(self.complexity):
            self.state[idx] *= self.seeds[idx]
            self.state[idx] %= self.p

        return sum(self.state) % self.p

rng = RNG(BITSIZE, complexity)
samples = complexity + 5
print(complexity)
print(samples)
for _ in range(complexity + 5):
    print(rng.step())

for idx in range(complexity):
    assert int(input()) == rng.seeds[idx], 'Wrong seed'

print(f'{FLAG = }')
