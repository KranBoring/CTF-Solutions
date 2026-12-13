from base64 import b32decode

base32_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
base_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef"
data = open('target.txt').read()
table = str.maketrans(base_list, base32_list)
ciphertext = data.translate(table)

print(b32decode(ciphertext).decode())   
