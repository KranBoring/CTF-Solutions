from CTF_Crypto_Attack.RSA import decrypt
from CTF_Crypto_Attack.Util import parsers, get_factors
from sage.all import ecm

def main():
    n, e, ct = parsers('output.txt').values()
    factors = get_factors(n, prime_only_mode=True)
    flag = decrypt(ct, factors)
    print(flag)

if __name__ == '__main__':
    main()