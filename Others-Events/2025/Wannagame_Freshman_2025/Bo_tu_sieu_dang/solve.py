from contextlib import suppress
from itertools import product
from CTF_Crypto_Attack.RSA import decrypt_crt
from CTF_Crypto_Attack.Util.factordb import get_factors

c = 2027792127378145444099302510462900300257442068928010403052259994880511317607407514908720534902489134379904618947792557805368190009359079320337075768626232418980864987406619809977532904702783433112202254001367719098893178820312980355187703995660867067442830169498602243151057835147454968516377852012013934653
e = 0x10001
m1 = 2**1024 - 3
m2 = 2**1022 - 2
m3 = 2**1020 - 1
m4 = 2**1018

factors = get_factors(m1, prime_only_mode=True)

for k0, k1, k2 in product(range(5), repeat=3):
    ct_cand = c + k0 * m4 + k1 * m3 + k2 * m2
    with suppress(ValueError, UnicodeDecodeError):
        if (flag := decrypt_crt(ct_cand, factors, e=e)).startswith("W1{"):
            print(flag)
            break