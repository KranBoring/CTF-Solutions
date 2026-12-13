flag = open("flag.txt", "rb").read().strip()

key = b"leak"

cipher = bytes([
    flag[i] ^ key[i % len(key)]
    for i in range(len(flag))
])

print(cipher.hex())
