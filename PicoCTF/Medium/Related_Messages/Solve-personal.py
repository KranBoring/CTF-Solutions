from sage.all import *
from CTF_Crypto_Attack.RSA import franklin_reiter_related_message
from Crypto.Util.number import bytes_to_long


def main():
    with open("output.txt","r") as f:
        c1 = int(f.readline())
        c2 = int(f.readline())
        m1_m2 = int(f.readline())
        N = int(f.readline())
    e = 17
    m1, m2 = franklin_reiter_related_message(c1, c2, N, e, rel_poly=[-m1_m2, 1], return_both=True)
    print(f"{m1}\n{m2}")

if __name__ == '__main__':
    main()