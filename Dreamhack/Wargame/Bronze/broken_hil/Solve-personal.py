#!/usr/bin/env python3
import string

ALPHABET = string.ascii_uppercase + string.digits + "_{}"
MOD = len(ALPHABET)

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

def decrypt_block(block):
    nums = [char_to_num(c) for c in block]
    result = []
    
    for row in key:
        value = 0
        for a, b in zip(row, nums):
            value += a * b
        result.append(value % MOD)
    pass

'''
def encrypt_block(block):
    nums = [char_to_num(c) for c in block]
    result = []

    for row in key:
        value = 0
        for a, b in zip(row, nums):
            value += a * b
        result.append(value % MOD)

    return ''.join(num_to_char(x) for x in result)
'''
def main() -> None:
    pass


if __name__ == "__main__":
    main()
