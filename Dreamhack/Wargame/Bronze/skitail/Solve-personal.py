#!/usr/bin/env python3
from more_itertools import distribute

data = 'd_lh_thseesa{c_rpatyc_a!htiia!eapsr}'

def main() -> None:
    tmp = distribute(6, data)
    flag = ""
    for flag_part in tmp:
        flag +=''.join(list(flag_part))
    print(flag)

if __name__ == "__main__":
    main()
