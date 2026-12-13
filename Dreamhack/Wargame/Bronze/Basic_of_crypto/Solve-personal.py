#!/usr/bin/env python3
from itertools import permutations

def main() -> None:
    ciphertext = open('flag.txt.enc','rb').read()
    m = [None] * 8
    h = [None] * 8
    for i in [0, 1, 2, -1]:
        m[i] = (ciphertext[i] ^ b"DH{}"[i]) % 8
    for i in [0, -1]:
        h[i] = (ciphertext[i] ^ b"D}"[i]) // 8

    cand_m = [x for x in range(8) if x not in m]
    cand_h = [x for x in range(8) if x not in h]

    def clock(M, H):
        h, m = 0, 0
        #print(M , H)
        while True:
            cal=8*H[h]+M[m]
            m+=1
            if m>=8:
                h+=1; h%=8; m=0
            yield cal

    for h_mid in permutations(cand_h):
        for m_mid in permutations(cand_m):
            flag = b""
            for a, b in zip(ciphertext, clock(m[:3] + list(m_mid) + [m[-1]], [h[0]] + list(h_mid) + [h[-1]])):
                #print(a, b)
                flag += bytes([a ^ b])
        if flag.startswith(b"DH{") and flag.endswith(b"}") and all(((0x41 <= x <= 0x5a) or (0x61<= x <= 0x7a) or (x==0x5f)) for x in flag[3:63]):
            print(flag)

if __name__ == "__main__":
    main()
