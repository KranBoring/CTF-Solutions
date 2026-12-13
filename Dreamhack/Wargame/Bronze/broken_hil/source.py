import string

ALPHABET = string.ascii_uppercase + string.digits + "_{}"
MOD = len(ALPHABET)

flag = open("flag.txt").read().strip()

key = [
    [7, 3, 5],
    [2, 11, 8],
    [4, 1, 9]
]

def char_to_num(c):
    return ALPHABET.index(c)

def num_to_char(n):
    return ALPHABET[n % MOD]

def pad(text):
    while len(text) % 3 != 0:
        text += "_"
    return text

def encrypt_block(block):
    nums = [char_to_num(c) for c in block]
    result = []

    for row in key:
        value = 0
        for a, b in zip(row, nums):
            value += a * b
        result.append(value % MOD)

    return ''.join(num_to_char(x) for x in result)

def encrypt(text):
    text = pad(text)
    enc = ""

    for i in range(0, len(text), 3):
        enc += encrypt_block(text[i:i+3])

    return enc

print("MOD =", MOD)
print("ALPHABET =", ALPHABET)
print("ciphertext =", encrypt(flag))
print("known_key_row_1 =", key[0])

