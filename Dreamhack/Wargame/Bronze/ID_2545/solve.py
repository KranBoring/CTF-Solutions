#!/usr/bin/env python3
from Crypto.Util.strxor import strxor_c
from Crypto.Util.number import long_to_bytes

def main() -> None:
    data = 1225791960486847216559241057127643735061339219611903419796877670743004960622385174
    print(strxor_c(long_to_bytes(data), 107).decode())

if __name__ == "__main__":
    main()
