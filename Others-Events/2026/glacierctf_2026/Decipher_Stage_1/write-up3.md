# Write-up Tổng hợp: DeCipher (Stage 1 & Stage 2) - GlacierCTF 2026

Bài toán **DeCipher** gồm 2 giai đoạn thử thách (Stage 1 và Stage 2). Cả hai giai đoạn đều khai thác lỗ hổng rò rỉ hiệu trạng thái vòng (second-order differential proofs) của bộ mã hóa khối DeCipher (cấu trúc mạng SPN tương tự AES-128 với bảng S-box tùy biến).

Dưới đây là chi tiết lời giải cho từng Stage:

---

## Mục lục
1. [Stage 1: Khôi phục Base Key & Giải mã Wrapped Key](#1-stage-1-khôi-phục-base-key--giải-mã-wrapped-key)
2. [Stage 2: Khôi phục Base Key & Suy dẫn Khóa qua SHA-256](#2-stage-2-khôi-phục-base-key--suy-dẫn-khóa-qua-sha-256)
3. [Tóm tắt cờ của cả 2 Stage](#3-tóm-tắt-cờ-của-cả-2-stage)

---

## 1. Stage 1: Khôi phục Base Key & Giải mã Wrapped Key

> Chi tiết bài viết riêng: [write-up-stage1.md](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/write-up-stage1.md) | File giải: [solve_stage1.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/decipher-1/solve_stage1.py)

### Tóm tắt cơ chế & Lỗ hổng
* File `output_stage1.npz` chứa 16 cặp `plaintexts`, `ciphertexts`, mảng vi sai trạng thái vòng `proofs`, và `wrapped_key`.
* `wrapped_key` là khóa AES-GCM dùng để mã hóa cờ, nhưng đã bị mã hóa bởi DeCipher:
  $$\text{wrapped\_key} = \text{DeCipher.encrypt}(\text{flag\_key})$$
* **Khai thác vi sai:**
  1. Với mỗi vòng $r$, đảo ngược MixColumns và ShiftRows trên các hiệu trạng thái trong `proofs` để thu được hiệu vi sai ngay sau lớp S-box.
  2. Tại từng byte, kiểm tra 256 giá trị khả dĩ của khóa vòng $k \in [0, 255]$:
     $$\text{SBOX}[x_0 \oplus k] \oplus \text{SBOX}[x_b \oplus k] = \Delta_{\text{after\_sbox}}[b]$$
  3. Lập hệ phương trình 448 ẩn trên trường nhị phân $\mathbb{F}_2$ kết hợp với thuật toán sinh khóa AES (Key Schedule).
  4. Dùng thuật toán khử Gauss trên $\mathbb{F}_2$ để tìm ra nghiệm chính xác của `base_key`.
* **Giải mã:**
  1. Khởi tạo `cipher = DeCipher(base_key)`.
  2. Giải mã `flag_key = cipher.decrypt(wrapped_key)`.
  3. Dùng AES-GCM với `flag_key` để đọc cờ.

**Kết quả Stage 1:**
```text
[+] Recovered base_key : fc417d0d233a97a57521f12792672e88
[+] Recovered flag_key : 9f291cd4aced45919deae8677ef88f0f
[+] FLAG               : gctf{who_need5_th3_k3y_if_y0u_c4n_g3t_th3_pla1n73x7}
```

---

## 2. Stage 2: Khôi phục Base Key & Suy dẫn Khóa qua SHA-256

> Chi tiết bài viết riêng: [write-up-stage2.md](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/write-up-stage2.md) | File giải: [solve_stage2.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/decipher-1/solve_stage2.py)

### Tóm tắt cơ chế & Lỗ hổng
* File `output_stage2.npz` chứa `plaintexts`, `ciphertexts`, `proofs`, và `flag`. Khác với Stage 1, **không có `wrapped_key`**.
* Khóa giải mã AES-GCM của cờ được sinh bằng cách băm SHA-256 toàn bộ các khóa vòng:
  $$\text{aes\_key} = \text{SHA256}(\text{decipher.\_round\_keys}).\text{digest}()$$
* **Khai thác vi sai:**
  1. Tương tự như Stage 1, ta giải hệ phương trình tuyến tính trên $\mathbb{F}_2$ để tìm ra `base_key` của DeCipher.
  2. Từ `base_key`, chạy `key_schedule(base_key, 11)` để tái tạo lại toàn bộ 11 khóa vòng (176 bytes).
  3. Tính `aes_key = SHA256(_round_keys).digest()`.
  4. Dùng `aes_key` với `nonce = b'\x00' * 12` để giải mã cờ.

**Kết quả Stage 2:**
```text
[+] Recovered base_key : 2f3762f3f277d89957613a661802dd5c
[+] Derived AES key    : 8c59621af7d2d4cfeba8b3524120d0775ed1c0def20192a7276cd6607865d61f
[+] FLAG               : gctf{gaus5_and_g41oi5_to_7h3_re5cue}
```

---

## 3. Tóm tắt cờ của cả 2 Stage

* **Stage 1 Flag:**
  ```text
  gctf{who_need5_th3_k3y_if_y0u_c4n_g3t_th3_pla1n73x7}
  ```
* **Stage 2 Flag:**
  ```text
  gctf{gaus5_and_g41oi5_to_7h3_re5cue}
  ```
