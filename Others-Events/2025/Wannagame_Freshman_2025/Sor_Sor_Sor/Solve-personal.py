from more_itertools import chunked
import string
from pwn import xor

ciphertext = bytes.fromhex("2f01090a6f042b4447101f0047460d6e0e5d001100422d156443022c4a3e074a392b033e531d1b47401b44423c411e08")
cipher_blocks = [bytes(b) for b in chunked(ciphertext, 3)]
n_blocks = len(cipher_blocks)

VALID_CHARS = frozenset((string.ascii_lowercase + string.digits + "_" + string.ascii_uppercase).encode())


def is_valid_block(idx, val):
    if idx == 0:
        return val == b"W1{"
    if idx == n_blocks - 1:
        return val.endswith(b"}") and all(c in VALID_CHARS for c in val[:2])
    return all(c in VALID_CHARS for c in val)


def find_hamilton(start_idx, start_val):
    def dfs(curr_idx, curr_val, path):
        next_val = xor(curr_val, cipher_blocks[curr_idx])
        if len(path) == n_blocks:
            if next_val == start_val:
                yield b"".join(path[i] for i in range(n_blocks))
            return
        for next_idx in range(n_blocks):
            if next_idx not in path and is_valid_block(next_idx, next_val):
                yield from dfs(next_idx, next_val, {**path, next_idx: next_val})

    yield from dfs(start_idx, start_val, {start_idx: start_val})


for flag in find_hamilton(0, b"W1{"):
    print(flag.decode())