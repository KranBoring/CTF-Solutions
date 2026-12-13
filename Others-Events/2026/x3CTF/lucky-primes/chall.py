from secret import p, q, r, flag
from Crypto.Util.number import isPrime, bytes_to_long
import os
import random
import math

f = open("output.txt", "w")

assert all([isPrime(x) and x > 3 for x in [p, q, r]])

N = p * q * r

if pow(random.randint(2, 1000), N - 1, N) == 1:
    print("Maybe I just got lucky...", file=f)
if pow(random.randint(2, 1000), N - 1, N) == 1:
    print("Huh? Very lucky!", file=f)

e = 6

if math.gcd(e, (p - 1) * (q - 1) * (r - 1)) == e:
    print("Hmm, maybe I shouldn't have picked 6", file=f)

pad_len = (N.bit_length() + 7) // 8 - len(flag) - 1
padded_flag = b"\x00" + os.urandom(pad_len) + flag
m = bytes_to_long(padded_flag)

c = pow(m, e, N)

print(f"{N = }", file=f)
print(f"{c = }", file=f)
