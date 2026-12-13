#!/usr/bin/env python3
from CTF_Crypto_Attack import *

def main() -> None:
    data = Util.extract_rsa_params('public_key.pem.txt')
    ct = int(open('flag.txt').read(), 16)
    d, p, q = RSA.wiener(**data)
    Util.show_flags(RSA.decrypt(ct=ct, d=d,fs=[q,p], **data), 'KCTF')

if __name__ == "__main__":
    main()
