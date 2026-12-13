# gen_rainbow.py  — simple mapping generator for small keyspaces (educational)
import hashlib, json, itertools, argparse

def md5hex(s): return hashlib.md5(s.encode()).hexdigest()

parser = argparse.ArgumentParser()
parser.add_argument("--out", default="rainbow.json")
parser.add_argument("--min", type=int, default=1)
parser.add_argument("--max", type=int, default=4)
parser.add_argument("--charset", default="abcdefghijklmnopqrstuvwxyz0123456789")
args = parser.parse_args()

mapping = {}
for L in range(args.min, args.max+1):
    for tup in itertools.product(args.charset, repeat=L):
        pw = ''.join(tup)
        h = md5hex(pw)
        mapping.setdefault(h, pw)
    print(f"done length {L}")

with open(args.out, 'w') as f:
    json.dump(mapping, f)
print("Saved", args.out, "entries:", len(mapping))
