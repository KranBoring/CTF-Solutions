#!/usr/bin/env python3
from __future__ import annotations

import numpy as np
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from decipher import DeCipher, RCON, SBOX


def build_sbox_decomposition() -> tuple[np.ndarray, int, list[int], list[int]]:
    """Tách SBOX(x) = L(x) ^ c0 ^ N(x) trên GF(2) và tìm các bit đầu ra thuần affine."""
    c0 = int(SBOX[0])
    cols = [int(SBOX[1 << bit]) ^ c0 for bit in range(8)]
    mat_l = np.zeros((8, 8), dtype=np.uint8)
    for col_idx, val in enumerate(cols):
        for row_idx in range(8):
            mat_l[row_idx, col_idx] = (val >> row_idx) & 1

    nonlin = []
    for x in range(256):
        lx = 0
        for bit in range(8):
            if (x >> bit) & 1:
                lx ^= cols[bit]
        nonlin.append(int(SBOX[x]) ^ c0 ^ lx)

    affine_out_bits = [
        bit for bit in range(8)
        if all(((val >> bit) & 1) == 0 for val in nonlin)
    ]
    return mat_l, c0, nonlin, affine_out_bits


def apply_linear_byte(cols: list[int], x: int) -> int:
    out = 0
    for bit in range(8):
        if (x >> bit) & 1:
            out ^= cols[bit]
    return out


def affine_subspace_equations(cands: list[int]) -> list[tuple[int, int]]:
    """Trích xuất hệ phương trình tuyến tính trên GF(2)^8 mô tả tập ứng viên affine."""
    base = cands[0]
    basis: list[int] = []
    for v in cands[1:]:
        diff = v ^ base
        for b in basis:
            diff = min(diff, diff ^ b)
        if diff:
            basis.append(diff)

    eqs: list[tuple[int, int]] = []
    dual_basis: list[int] = []
    for mask in range(1, 256):
        if all((mask & b).bit_count() % 2 == 0 for b in basis):
            reduced = mask
            for d in dual_basis:
                reduced = min(reduced, reduced ^ d)
            if reduced:
                dual_basis.append(reduced)
                rhs = (reduced & base).bit_count() % 2
                eqs.append((reduced, rhs))
    return eqs


def build_round_linear_map(mat_l: np.ndarray) -> np.ndarray:
    """Ma trận 128x128 trên GF(2) của ánh xạ A(Z) = MixColumns(ShiftRows(L(Z)))."""
    mat_a = np.zeros((128, 128), dtype=np.uint8)
    for in_bit in range(128):
        state = bytearray(16)
        byte_idx, bit_idx = divmod(in_bit, 8)
        l_out = 0
        for r in range(8):
            if mat_l[r, bit_idx]:
                l_out |= 1 << r
        state[byte_idx] = l_out
        DeCipher.shift_rows(state)
        DeCipher.mix_columns(state)
        for out_bit in range(128):
            ob, obi = divmod(out_bit, 8)
            mat_a[out_bit, in_bit] = (state[ob] >> obi) & 1
    return mat_a


def gf2_solve(mat_a: np.ndarray, vec_b: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
    """Giải hệ A * x = b trên GF(2), trả về nghiệm riêng và cơ sở không gian nghiệm thuần nhất."""
    m, n = mat_a.shape
    aug = np.hstack([mat_a.copy() & 1, vec_b.reshape(-1, 1) & 1])
    pivots: list[int] = []
    row = 0

    for col in range(n):
        pivot_rows = np.where(aug[row:, col] == 1)[0]
        if len(pivot_rows) == 0:
            continue
        piv = int(pivot_rows[0]) + row
        if piv != row:
            aug[[row, piv]] = aug[[piv, row]]

        mask = aug[:, col] == 1
        mask[row] = False
        aug[mask] ^= aug[row]
        pivots.append(col)
        row += 1
        if row == m:
            break

    if np.any((aug[row:, :n].sum(axis=1) == 0) & (aug[row:, n] == 1)):
        raise ValueError("Hệ phương trình GF(2) vô nghiệm!")

    x0 = np.zeros(n, dtype=np.uint8)
    for r_idx, col in enumerate(pivots):
        x0[col] = aug[r_idx, n]

    pivot_set = set(pivots)
    null_basis: list[np.ndarray] = []
    for free_col in range(n):
        if free_col in pivot_set:
            continue
        vec = np.zeros(n, dtype=np.uint8)
        vec[free_col] = 1
        for r_idx, col in enumerate(pivots):
            if aug[r_idx, free_col]:
                vec[col] = 1
        null_basis.append(vec)

    return x0, null_basis


def recover_base_key(
    plaintexts: np.ndarray,
    ciphertexts: np.ndarray,
    proofs: np.ndarray,
) -> bytes:
    """Khôi phục 16-byte base_key bằng tuyến tính hóa 10 vòng mã hóa và key_schedule."""
    mat_l, c0, nonlin, affine_out_bits = build_sbox_decomposition()
    cols_l = [int(SBOX[1 << bit]) ^ c0 for bit in range(8)]
    mat_round = build_round_linear_map(mat_l)

    num_traces = plaintexts.shape[0]
    known_k = plaintexts.copy()
    round_eqs: list[list[list[tuple[int, int]]]] = []

    for r in range(10):
        delta_after_sbox = np.zeros((num_traces, 16), dtype=np.uint8)
        for b in range(1, num_traces):
            diff = bytearray(proofs[0, b, r + 1])
            DeCipher.mix_columns_inv(diff)
            DeCipher.shift_rows_inv(diff)
            delta_after_sbox[b] = np.frombuffer(diff, dtype=np.uint8)

        byte_eqs_r: list[list[tuple[int, int]]] = []
        next_k = np.zeros_like(known_k)

        for byte_idx in range(16):
            k0 = int(known_k[0, byte_idx])
            cands = [
                k for k in range(256)
                if all(
                    (SBOX[k0 ^ k] ^ SBOX[int(known_k[b, byte_idx]) ^ k]) == int(delta_after_sbox[b, byte_idx])
                    for b in range(1, num_traces)
                )
            ]
            if not cands:
                raise ValueError(f"Không tìm thấy ứng viên tại vòng {r}, byte {byte_idx}")

            k_rep = cands[0]
            byte_eqs_r.append(affine_subspace_equations(cands))

            for t in range(num_traces):
                ka = int(known_k[t, byte_idx])
                next_k[t, byte_idx] = (
                    apply_linear_byte(cols_l, ka)
                    ^ c0
                    ^ nonlin[ka ^ k_rep]
                )

        for t in range(num_traces):
            row_buf = bytearray(next_k[t])
            DeCipher.shift_rows(row_buf)
            DeCipher.mix_columns(row_buf)
            next_k[t] = np.frombuffer(row_buf, dtype=np.uint8)

        round_eqs.append(byte_eqs_r)
        known_k = next_k

    out_const = ciphertexts[0] ^ known_k[0]
    for t in range(1, num_traces):
        assert np.array_equal(ciphertexts[t] ^ known_k[t], out_const), "Sai lệch bất biến vòng 10!"

    # 448 ẩn: 128 bit base_key (rk_0) + 10 * 32 bit đầu ra sub_word (y_1..y_10)
    num_vars = 128 + 10 * 32
    rk_mats: list[np.ndarray] = []
    rk_vecs: list[np.ndarray] = []

    m0 = np.zeros((128, num_vars), dtype=np.uint8)
    for i in range(128):
        m0[i, i] = 1
    rk_mats.append(m0)
    rk_vecs.append(np.zeros(128, dtype=np.uint8))

    for r in range(1, 11):
        prev_m = rk_mats[r - 1]
        prev_v = rk_vecs[r - 1]
        cur_m = np.zeros((128, num_vars), dtype=np.uint8)
        cur_v = np.zeros(128, dtype=np.uint8)

        y_offset = 128 + (r - 1) * 32
        cur_m[:32] = prev_m[:32]
        for bit in range(32):
            cur_m[bit, y_offset + bit] ^= 1
        cur_v[:32] = prev_v[:32].copy()
        for bit in range(8):
            if (RCON[r - 1] >> bit) & 1:
                cur_v[bit] ^= 1

        for w_idx in range(1, 4):
            s = w_idx * 32
            e = s + 32
            cur_m[s:e] = prev_m[s:e] ^ cur_m[s - 32:s]
            cur_v[s:e] = prev_v[s:e] ^ cur_v[s - 32:s]

        rk_mats.append(cur_m)
        rk_vecs.append(cur_v)

    c_mats = [np.zeros((128, num_vars), dtype=np.uint8)]
    c_vecs = [np.zeros(128, dtype=np.uint8)]
    for r in range(10):
        z_m = c_mats[r] ^ rk_mats[r]
        z_v = c_vecs[r] ^ rk_vecs[r]
        c_mats.append((mat_round @ z_m) & 1)
        c_vecs.append((mat_round @ z_v) & 1)

    eq_rows: list[np.ndarray] = []
    eq_rhs: list[int] = []

    # 1. 320 phương trình từ trạng thái các vòng 0..9
    for r in range(10):
        z_m = c_mats[r] ^ rk_mats[r]
        z_v = c_vecs[r] ^ rk_vecs[r]
        for byte_idx in range(16):
            for mask, rhs in round_eqs[r][byte_idx]:
                row_vec = np.zeros(num_vars, dtype=np.uint8)
                const_val = rhs
                for bit in range(8):
                    if (mask >> bit) & 1:
                        bit_pos = byte_idx * 8 + bit
                        row_vec ^= z_m[bit_pos]
                        const_val ^= int(z_v[bit_pos])
                eq_rows.append(row_vec)
                eq_rhs.append(const_val)

    # 2. 128 phương trình từ đầu ra vòng 10: C^(10) ^ rk_10 = out_const
    z10_m = c_mats[10] ^ rk_mats[10]
    z10_v = c_vecs[10] ^ rk_vecs[10]
    for bit_pos in range(128):
        byte_idx, bit = divmod(bit_pos, 8)
        target_bit = (int(out_const[byte_idx]) >> bit) & 1
        eq_rows.append(z10_m[bit_pos])
        eq_rhs.append(target_bit ^ int(z10_v[bit_pos]))

    # 3. 80 phương trình tuyến tính từ các bit đầu ra affine của sub_word trong key_schedule
    for r in range(1, 11):
        prev_m = rk_mats[r - 1]
        prev_v = rk_vecs[r - 1]
        y_offset = 128 + (r - 1) * 32
        for j in range(4):
            src_byte = 12 + ((j + 1) % 4)
            for out_bit in affine_out_bits:
                row_vec = np.zeros(num_vars, dtype=np.uint8)
                row_vec[y_offset + j * 8 + out_bit] = 1
                const_val = (c0 >> out_bit) & 1
                for in_bit in range(8):
                    if mat_l[out_bit, in_bit]:
                        src_pos = src_byte * 8 + in_bit
                        row_vec ^= prev_m[src_pos]
                        const_val ^= int(prev_v[src_pos])
                eq_rows.append(row_vec)
                eq_rhs.append(const_val)

    sys_a = np.array(eq_rows, dtype=np.uint8)
    sys_b = np.array(eq_rhs, dtype=np.uint8)
    x0, null_basis = gf2_solve(sys_a, sys_b)

    if len(null_basis) > 20:
        raise ValueError(f"Không gian nghiệm quá lớn (nullity={len(null_basis)})")

    pt0 = bytes(plaintexts[0])
    ct0 = bytes(ciphertexts[0])
    for mask in range(1 << len(null_basis)):
        cand_x = x0.copy()
        for idx, vec in enumerate(null_basis):
            if (mask >> idx) & 1:
                cand_x ^= vec

        key_bytes = bytearray(16)
        for bit_pos in range(128):
            if cand_x[bit_pos]:
                byte_idx, bit = divmod(bit_pos, 8)
                key_bytes[byte_idx] |= 1 << bit

        cand_key = bytes(key_bytes)
        if DeCipher(cand_key).encrypt(pt0) == ct0:
            return cand_key

    raise ValueError("Không tìm thấy base_key khớp với ciphertext!")


def main() -> None:
    data = np.load("output_stage1.npz")
    flag_enc = bytes(data["flag"])
    plaintexts = data["plaintexts"]
    ciphertexts = data["ciphertexts"]
    proofs = data["proofs"]
    wrapped_key = bytes(data["wrapped_key"])

    base_key = recover_base_key(plaintexts, ciphertexts, proofs)
    print(f"[+] Recovered base_key : {base_key.hex()}")

    cipher = DeCipher(base_key)
    for pt, ct in zip(plaintexts, ciphertexts):
        assert cipher.encrypt(bytes(pt)) == bytes(ct), "Sai lệch ciphertext khi kiểm tra chéo!"
    assert np.array_equal(cipher.gen_proofs(), proofs), "Sai lệch tensor proofs khi kiểm tra chéo!"

    flag_key = cipher.decrypt(wrapped_key)
    print(f"[+] Recovered flag_key : {flag_key.hex()}")

    flag = AESGCM(flag_key).decrypt(b"\x00" * 12, flag_enc, None)
    print(f"[+] FLAG               : {flag.decode()}")


if __name__ == "__main__":
    main()