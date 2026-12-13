#!/usr/bin/env python3
from CTF_Crypto_Attack import *

def main() -> None:
    n, e1, e2, flag1, flag2 = Util.parsers('output.txt').values()
    flag = RSA.common_modulus_external(flag1, flag2, e1, e2, n)
    Util.show_flags(flag, 'DH')

if __name__ == "__main__":
    main()
