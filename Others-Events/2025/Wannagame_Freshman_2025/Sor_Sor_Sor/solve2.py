from more_itertools import chunked
import string
from pwn import xor

ciphertext = bytes.fromhex("2f01090a6f042b4447101f0047460d6e0e5d001100422d156443022c4a3e074a392b033e531d1b47401b44423c411e08")
blocks = [bytes(b) for b in chunked(ciphertext, 3)]
leng = len(blocks)
value_check = frozenset((string.ascii_letters + string.digits + "_").encode())


def is_valid(index, values):
    if index == 0:
        return values == b"W1{"
    if index == leng - 1:
        return values.endswith(b"}") and all(c in value_check for c in values[:2])
    return all(c in value_check for c in values)

def find_hamiliton(start_index, start_values):
    
    def dfs(cur_index, cur_values, path):
        next_values = xor(cur_values,blocks[cur_index])
        if len(path) == leng:
            if next_values == start_values:
                yield b"".join([path[i] for i in range(leng)])
            return
        for next_index in range(leng):
            if next_index not in path and is_valid(next_index, next_values):
                yield from dfs(next_index, next_values, {**path, next_index: next_values})

    yield from dfs(start_index, start_values, {start_index: start_values})

for cand in find_hamiliton(0, b"W1{"):
    print(cand)