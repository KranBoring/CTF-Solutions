#!/usr/bin/env python3
from json import load, loads
from hashlib import sha256
from operator import itemgetter

from sage.all import GF, Matrix, QQ, EllipticCurve, PolynomialRing, Zmod
from Crypto.Util.number import long_to_bytes, bytes_to_long
from Crypto.Cipher import AES
from more_itertools import chunked
from pwn import xor
from re import findall
import random

from CTF_Crypto_Attack.PRNG import crack_lcg_params, LCG
from CTF_Crypto_Attack.RSA import hastad_s_broadcast, boneh_durfee, decrypt
from CTF_Crypto_Attack.Symmetric import lfsr_keystream_generator
from CTF_Crypto_Attack.Util import bytes_to_bits
from CTF_Crypto_Attack.Hash import new

with open('output_typhon.txt') as f:
    data = load(f)

def dec_gcm(key, box, keys = ("N", "C", "T")):
    nonce, ct, tag = map(bytes.fromhex, itemgetter(*keys)(box))
    return AES.new(key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ct, tag)

def α_round():
    global data

    data_1 = data['α']
    M, out, cipher_info_1 = data_1['M'], data_1['out'], data_1['Φ']
    a, c = crack_lcg_params(out[0], out[1], out[2], M)
    lcg = LCG(out[4], a, c, M)
    x5 = lcg.next()
    k0 = sha256(long_to_bytes(x5, 16)).digest()[:16]
    
    rsa_info_1 = dec_gcm(k0, cipher_info_1)
    vals = [bytes_to_long(bytes(block)) for block in chunked(rsa_info_1, 16)]
    modulus_rsa_1, ciphertext_rsa_1 = vals[:3], vals[3:]
    s1 = hastad_s_broadcast(ciphertext_rsa_1, modulus_rsa_1, type=bytes)
    kW = sha256(s1).digest()[:16]
    return kW

def γ_round(kW):
    global data

    data_2 = data['γ']
    cipher_info_2 = data_2['Φ']
    json_info_2 = loads(dec_gcm(kW, cipher_info_2))
    N, e, c_rsa, nonce, c1, t1, c2, t2, p1 = json_info_2.values()
    c1, c2, p1 = map(bytes.fromhex, [c1, c2, p1])
    p2 = xor(c1, c2, p1)
    lf = [int(i) for i in bytes_to_bits(p2[:8])]
    kL = long_to_bytes(int(''.join(str(i) for i in lfsr_keystream_generator(lf[32:], [31, 29, 25, 23], 20 * 8))[32:], 2))
    return kL

def δ_round(kL):
    global data

    data_3 = data['δ']
    cipher_info_3 = data_3['Φ']
    json_info_3 = loads(dec_gcm(kL, cipher_info_3))
    p, g, h = json_info_3.values()
    F = GF(p)
    g, h = F(g), F(h)
    x = int(h.log(g))
    kP = long_to_bytes(x, 16)
    return kP

def ζ_round(kP):
    global data
    Se = b"::uid=root::op=exec"

    data_4 = data['ζ']
    cipher_info_4 = data_4['Φ']
    json_info_4 = loads(dec_gcm(sha256(kP).digest()[:16], cipher_info_4))
    MAC, msg, secret_len = json_info_4.values(); msg= bytes.fromhex(msg)
    _, fM = new('sha256').extension(secret_len, msg, Se, MAC)
    kS = bytes.fromhex(fM)[:16]
    return kS

def η_round(kS):
    global data
    random.seed(42)
    index_suffle = [i for i in range(16)] + [-1] * 8
    random.shuffle(index_suffle)

    data_5 = data['η']
    cipher_info_5 = data_5['Φ']
    cc_plain = dec_gcm(sha256(kS).digest()[:16], cipher_info_5)
    list_key_cc = [int(i) for i in findall(r'BEACON #(\d+)',cc_plain.decode())]
    key_cc = [None] * 16
    count = 0
    for index in index_suffle:
        if index == -1:
            continue
        key_cc[index] = list_key_cc[count]
        count += 1
    key_cc = bytes(key_cc)
    return key_cc

def θ_round(key_cc):
    global data
    mnames_order=["keylogger","screencap","filegrab","shellexec","clipboard","browser_stealer",
              "credential_dump","network_scan","lateral_move","persistence","exfil","c2_rotate",
              "av_evasion","process_inject","memory_scan","log_wipe"]
    extracted_rat = []

    data_6 = data['θ']
    cipher_info_6 = data_6['Φ']
    rat_plain = loads(dec_gcm(sha256(key_cc).digest()[:16], cipher_info_6))
    for mn in mnames_order:
        for m in rat_plain["modules"]:
            if m["name"] == mn:
                extracted_rat.append(m["interval"])
                break
    key_rat = bytes(extracted_rat)
    return key_rat

def ι_round(key_rat, kS):
    global data
    EN = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    EP=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
    EGx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
    EGy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
    E = EllipticCurve(GF(EP), [0, 7])

    data_7 = data['ι']
    cipher_info_7 = data_7['Φ']
    json_info_7 = loads(dec_gcm(sha256(key_rat).digest()[:16], cipher_info_7))
    _, _, _, nonce, ct, tag = json_info_7.values()
    rs_ss_zs = dec_gcm(kS, {'N':nonce, 'C':ct, 'T':tag})
    Qx, Qy = data['pub'].values()
    r_s_z_list = [(bytes_to_long(bytes(batch[:32])), bytes_to_long(bytes(batch[32:64])), bytes_to_long(bytes(batch[64:96]))) for batch in chunked(rs_ss_zs, 96)]
    M  = Matrix(QQ, 42, 42)
    for index in range(40):
        r, s, z = r_s_z_list[index]
        M[index, index] = EN
        M[40, index] = r * pow(s, -1, EN)
        M[41, index] = z * pow(s, -1, EN)
    M[40, 40] = QQ(1 << 128) / QQ(EN)
    M[41, 41] = QQ(1 << 128)
    M_new = M.LLL()
    for row in M_new:
        de = int(row[-2] * (QQ(EN) / QQ(1 << 128)))
        if de * E(EGx, EGy) == E(Qx, Qy):
            return de

def κ_round(de):
    global data

    data_8 = data['κ']
    cipher_info_8 = data_8['Φ']
    json_info_8 = loads(dec_gcm(sha256(long_to_bytes(de, 32)).digest()[:16], cipher_info_8))
    n, e, c = json_info_8.values()
    d, p, q = boneh_durfee(n, e, mm=5, delta=0.27)
    bd_msg = decrypt(c, d, n, type=bytes)
    key_bd = sha256(bd_msg).digest()[:16]
    return key_bd

def λ_round(key_bd):
    global data

    data_9 = data['λ']
    cipher_info_9 = data_9['Φ']
    json_info_9 = loads(dec_gcm(key_bd, cipher_info_9))
    n, e, p_top, _, _ = json_info_9.values()
    F = Zmod(n)
    P = PolynomialRing(F, 'x')
    x = P.gen()
    f = (p_top << 128) + x
    for byte_top in range(16):
        f_new = f + (byte_top << 124) + (1 << 123)
        roots = f_new.small_roots(X = 2**123, beta=0.49, epsilon=0.015)
        if roots:
            p_cop = int(f_new(roots[0]))
            key_cop = sha256(long_to_bytes(p_cop)).digest()[:16]
            return key_cop
    
def main() -> None:
    #1. Khôi phục kL; tầng α, γ
    kW = α_round()
    kL = γ_round(kW)

    #2. Khôi phục kP, tầng δ
    kP = δ_round(kL)

    #3. Khôi phục kS, tầng ζ
    kS = ζ_round(kP)

    #4. Khôi phục key_cc, tầng η
    key_cc = η_round(kS)
    
    #5. Khôi phục key_rat, tầng θ
    key_rat = θ_round(key_cc)

    #6. Khôi phục key_bd, tầng ι, κ
    de = ι_round(key_rat, kS)
    key_bd = κ_round(de)

    #7. Khôi phục key_cop, tầng λ
    key_cop = λ_round(key_bd)

    MASTER = sha256(kL + kP + kS + key_cc + key_rat + key_bd + key_cop).digest()
    flag = dec_gcm(MASTER, data['Ω']).decode()
    print(flag)

if __name__ == "__main__":
    main()
