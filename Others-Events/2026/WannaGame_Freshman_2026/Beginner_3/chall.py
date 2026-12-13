from Crypto.Util.number import getPrime, bytes_to_long, GCD

FLAG = b'W1{??????????????????}'

p = getPrime(512)
q = getPrime(512)
r = getPrime(512)

while r <= q:
    r = getPrime(512)

N1 = p * q
N2 = p * r

e1 = getPrime(20)
e2 = getPrime(20)
while GCD(e1, (p - 1) * (q - 1)) != 1:
    e1 = getPrime(20)
while GCD(e2, (p - 1) * (r - 1)) != 1:
    e2 = getPrime(20)

m = bytes_to_long(FLAG)
c = pow(pow(m, e1, N1), e2, N2)

print(f"N1 = {N1}")
print(f"N2 = {N2}")
print(f"e1 = {e1}")
print(f"e2 = {e2}")
print(f"c = {c}")
