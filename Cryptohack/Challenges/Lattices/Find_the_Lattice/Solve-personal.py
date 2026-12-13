#!/usr/bin/env python3
from sage.all import *
from Crypto.Util.number import inverse, long_to_bytes

q, h = (7638232120454925879231554234011842347641017888219021175304217358715878636183252433454896490677496516149889316745664606749499241420160898019203925115292257, 2163268902194560093843693572170199707501787797497998463462129592239973581462651622978282637513865274199374452805292639586264791317439029535926401109074800)
e = 5605696495253720664142881956908624307570671858477482119657436163663663844731169035682344974286379049123733356009125671924280312532755241162267269123486523

def decrypt(q, h, f, g, e):
    a = (f*e) % q
    m = (a*inverse(f, g)) % g
    return m

def main() -> None:
    M = Matrix(ZZ, [(1, h), (0, q)])
    M_s = M.LLL()
    v0, v1 = M_s[0], M_s[1]
    gh = (RR(q) / RR(pi)).sqrt()
    n0, n1 = RR(v0 * v0).sqrt(), RR(v1 * v1).sqrt()

    print(f"q bit_len      : {q.bit_length()}")
    print(f"GH = sqrt(q/pi): {float(gh):.4e}")
    print(f"|v0| / GH      : {float(n0 / gh):.6f}  (|v0| bits: {int(n0).bit_length()})")
    print(f"|v1| / GH      : {float(n1 / gh):.6f}  (|v1| bits: {int(n1).bit_length()})")
    print(f"Gap |v1|/|v0|  : {float(n1 / n0):.2f}x")
    print(f"|v0|*|v1| / q  : {float((n0 * n1) / RR(q)):.6f}")
    f, g = M_s[0]
    print(long_to_bytes(decrypt(q, 0, f, g, e)))


if __name__ == "__main__":
    main()
