#!/usr/bin/env python3
from json import load

def main() -> None:
   with open('challenge.json') as f:
      data = load(f)
   r, s = [], []
   for sig in data['signatures']:
      if sig['r'] in r or sig['s'] in s:
         print(r , s)
      r.append(sig['r'])
      s.append(sig['s'])

if __name__ == "__main__":
   main()
