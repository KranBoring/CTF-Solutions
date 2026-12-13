#!/usr/bin/env python3
from re import search
import requests
from ast import literal_eval
from hashlib import sha256

url = "http://host3.dreamhack.games:21861/"

class Oracle():
    def __init__(self, url):
        self.url = url
        self.s = requests.session()
    def get_data(self):
        return self.s.get(self.url, timeout=5).text
    def check(self, t):
        url = f"{self.url}check/{t}"
        return self.s.get(url, timeout=5).text

def hash2(data):
    return sha256(sha256(data).digest()).digest()

def calculate_merkle_root(tx_hashs):
    tx_hash = [bytes.fromhex(tx)[::-1] for tx in tx_hashs]
    while len(tx_hash) > 1:
        if len(tx_hash) % 2 == 1:
            tx_hash.append(tx_hash[-1])
        next = []
        for i in range(0, len(tx_hash), 2):
            imp = hash2(tx_hash[i] + tx_hash[i + 1])
            next.append(imp)
        tx_hash = next
    return tx_hash[0][::-1].hex()

def main() -> None:
    oracle = Oracle(url)
    data = oracle.get_data()
    merkle = search(r"\('merkle_root:',\s*'([a-f0-9]+)'\)",data).group(1)
    tx = literal_eval(search(r"tx list:(\[.*?\])",data).group(1))
    index = tx.index('?' * 64)
    for byte in range(1 << 16):
        hash = sha256(byte.to_bytes(2, 'big')).digest()[::-1].hex()
        tx[index] = hash
        if calculate_merkle_root(tx) == merkle:
            print(oracle.check(hash))
            break
        
if __name__ == "__main__":
    main()
