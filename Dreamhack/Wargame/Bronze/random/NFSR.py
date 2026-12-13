import random

class NFSR:
    def __init__(self, size=16):
        self.size = size
        self.state = random.randint(1, (1 << size) - 1)
        self.taps = self._taps()
    
    def _taps(self):
        n = random.randint(3, 5)
        taps = random.sample(range(self.size), n)
        return sorted(taps)
    
    def _feedback(self):
        fb = 0
        for t in self.taps:
            fb ^= (self.state >> t) & 1
        return fb
    
    def next(self):
        out = self.state & 1
        fb = self._feedback()
        self.state = (self.state >> 1) | (fb << (self.size - 1))
        return out
