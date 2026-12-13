#!/usr/bin/env python3
from CTF_Crypto_Attack.RSA import franklin_reiter_related_message
from CTF_Crypto_Attack.Util import parsers


def main() -> None:
    n, e, ct, c, t = parsers('output.txt').values()
    print(pow(2**(8 * 34), e, n) * c + t == ct)
    flag = franklin_reiter_related_message(c, t, n, e, rel_poly=[])


if __name__ == "__main__":
    main()
