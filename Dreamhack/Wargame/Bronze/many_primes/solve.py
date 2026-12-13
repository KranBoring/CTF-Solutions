from sage.all import factor
from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import parsers

e, n, c = parsers('output.txt').values()
print(decrypt(c, fs=[int(a) for a, _ in factor(n)]))