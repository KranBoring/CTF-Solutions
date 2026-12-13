#!/usr/bin/env python3
from json import load
from itertools import product, compress

def main() -> None:
   with open('challenge.json') as f:
      data = load(f)
   weight = data['weights']
   target = data['target']
   ciphertext = data['encrypted_flag']

   weight1 = weight[:20]
   seen = {}
   for mask in product(range(2), repeat=20):
      seen[sum(compress(weight1, mask))] = mask
   #print(seen)

   weight2 = weight[20:]
   for mask in product(range(2), repeat=20):
      S = sum(compress(weight2, mask))
      if target - S in seen:
         print(seen[target - S] + mask)

if __name__ == "__main__":
   main()
