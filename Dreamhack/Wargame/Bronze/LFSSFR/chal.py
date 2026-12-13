import os

def rndbit():
    return os.urandom(1)[0] & 1

class LFSSFR:
    def __init__(self):
        self.n = 16
        self.taps = [0, 2, 3, 5]
        self.rs = [ [ rndbit() for _ in range(self.n) ] for _ in range(self.n) ]
    
    def next(self):
        rows = [0 for _ in range(self.n)]
        cols = [0 for _ in range(self.n)]
        for i in range(self.n):
            for j in self.taps:
                rows[i] ^= self.rs[i][j]
                cols[i] ^= self.rs[j][i]
        
        for i in range(self.n):
            for j in range(self.n):
                if i == self.n - 1 and j == self.n - 1:
                    self.rs[i][j] = rows[i] ^ cols[j]
                elif i == self.n - 1:
                    self.rs[i][j] = cols[i]
                elif j == self.n - 1:
                    self.rs[i][j] = rows[i]
                else:
                    self.rs[i][j] = self.rs[i + 1][j + 1]
        
    def out(self):
        res = self.rs[0][0]
        for i in range(1, self.n):
            res ^= self.rs[i][0] ^ self.rs[0][i]
        self.next()
        return res

    def stream(self, nbytes):
        res = bytearray(nbytes)
        for i in range(nbytes):
            for j in range(8):
                res[i] ^= self.out() << j
        
        return bytes(res)

def main():
    lfssfr = LFSSFR()

    print(lfssfr.stream(100).hex())

    with open("./flag", "rb") as f:
        flag = f.read()
    
    ct = bytes(x ^ y for x, y in zip(flag, lfssfr.stream(len(flag))))
    print(ct.hex())

if __name__ == "__main__":
    main()
