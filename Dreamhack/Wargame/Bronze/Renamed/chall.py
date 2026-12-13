import json
import secrets

STEP = 20

def compose(p, q):
    return [p[q[i]] for i in range(len(p))]

def invert(p):
    inv = [0] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return inv

def make_cycle(start, length):
    cycle = list(range(start, start + length))
    return cycle[1:] + cycle[:1]

def message_to_perm(message):
    nibbles = f"{int.from_bytes(message, 'big'):0{len(message) * 2}x}"
    cycle_lengths = [
        STEP * (i + 1) + int(nibble, 16)
        for i, nibble in enumerate(nibbles)
    ]

    perm = []
    start = 0
    for length in cycle_lengths:
        perm.extend(make_cycle(start, length))
        start += length
    return perm

def random_perm(n):
    p = list(range(n))
    secrets.SystemRandom().shuffle(p)
    return p

def encrypt(message):
    plain = message_to_perm(message)
    key = random_perm(len(plain))
    return compose(compose(key, plain), invert(key))

if __name__ == "__main__":
    FLAG = b"DH{This_is_fake_flag}"
    c = encrypt(FLAG)
    print(json.dumps({"step": STEP, "ciphertext": c}))