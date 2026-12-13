from hashlib import sha256
from itertools import count
from Crypto.Util.number import long_to_bytes
from time import time

def birthday_hash(msg):
    return sha256(msg).digest()[12:17]

def check(msg2, msg1):
    if birthday_hash(msg1) == birthday_hash(long_to_bytes(msg2)):
        return long_to_bytes(msg2)
    return None

def main():
    hash_talbe = {}
    for i in count(1):
        msg = long_to_bytes(i)
        h = birthday_hash(msg)
        if h in hash_talbe:
            print(msg.hex(), hash_talbe[h].hex())
            break
        hash_talbe[h] = msg
if __name__ == '__main__':
    start = time()
    main()
    print(f"Thời gian chạy: {(time() - start):.2f}")