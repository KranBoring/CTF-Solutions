from CTF_Crypto_Attack.Symmetric import caesar_cipher
from pathlib import Path
import re

data = Path('encode.txt').read_text()
for i in range(26):
    print(f"DH{{{re.sub(r' ' , '_', caesar_cipher(data, i))}}}")