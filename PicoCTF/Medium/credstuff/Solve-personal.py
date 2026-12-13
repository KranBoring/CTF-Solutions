#!/usr/bin/env python3
import subprocess
from CTF_Crypto_Attack.Symmetric import caesar_cipher
def main() -> None:
    cmd = "cat leak/passwords.txt | grep \"{\""
    cipher = subprocess.check_output(cmd, shell=True, text=True)
    flag = next(res for key in range(26) if "academy" in (res := caesar_cipher(cipher, key, 'd')))
    print(flag)

if __name__ == "__main__":
    main()