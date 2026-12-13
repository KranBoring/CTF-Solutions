#!/usr/bin/env python3
# %%
from itertools import count
from more_itertools import first_true
from sage.all import EllipticCurve, GF
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from time import time

p = 1331169830894825846283645180581
a = -35
b = 98

def gen_shared_secret(P, n):
    S = P*n
    return S.xy()[0]

def decrypt_flag(shared_secret: int, ct, iv):
    # Derive AES key from shared secret
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    flag = unpad(cipher.decrypt(ct), 16)

    return flag


def main() -> None:
    E = EllipticCurve(GF(p), [a, b])
    G = E(479691812266187139164535778017, 568535594075310466177352868412)
    A = E(1110072782478160369250829345256, 800079550745409318906383650948)
    B = E(1290982289093010194550717223760, 762857612860564354370535420319)
    data = {'iv': 'eac58c26203c04f68d63dc2c58d79aca', 'encrypted_flag': 'bb9ecbd3662d0671fd222ccb07e27b5500f304e3621a6f8e9c815bc8e4e6ee6ebc718ce9ca115cb4e41acb90dbcabb0d'}
    ct = bytes.fromhex(data['encrypted_flag'])
    iv = bytes.fromhex(data['iv'])

    # Cách 3: Tool
    start = time()
    from CTF_Crypto_Attack.ECC import mov_attack
    n_a = mov_attack(G, A, curve=(p, a, b))
    S = gen_shared_secret(B, n_a)
    print(decrypt_flag(S, ct, iv).decode())
    print(f"Thời gian chạy cách 3: {(time() - start):.2f}s")
    # Cách 1
    start = time()
    n_a = A.log(G)
    S = gen_shared_secret(B, n_a)
    print(decrypt_flag(S, ct, iv).decode())
    print(f"Thời gian chạy cách 1: {(time() - start):.2f}s")
    # Cách 2: MOV Attack
    start = time()
    n = G.order()
    k = first_true(count(1), pred=lambda cand: pow(p, cand, n) == 1)
    Ek = E.base_extend(GF(p**k, "t"))
    Gk, Ak = Ek(G), Ek(A)

    while True:
        R = Ek.random_point()
        m = R.order()
        if m % n != 0:
            continue
        Q = (m // n) * R
        u = Gk.weil_pairing(Q, n)
        d = u.multiplicative_order()
        if n // d < 10**4:
            break

    v = Ak.weil_pairing(Q, n)
    r = int(v.log(u))
    n_a = first_true(
        (r + j * d for j in range(n // d)),
        pred=lambda cand: cand * G == A,
    )
    S = gen_shared_secret(B, n_a)
    print(decrypt_flag(S, ct, iv).decode())
    print(f"Thời gian chạy cách 2: {(time() - start):.2f}s")

if __name__ == "__main__":
    main()

# %%
