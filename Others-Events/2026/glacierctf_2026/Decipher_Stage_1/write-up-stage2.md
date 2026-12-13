# Write-up: DeCipher - Stage 2 (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Thám mã vi sai (Differential Cryptanalysis), Tuyến tính hóa AES Key Schedule, Suy dẫn khóa SHA-256 từ mảng khóa vòng (Round Keys Derivation).
* **Mục tiêu:** Khôi phục `base_key` của DeCipher từ dữ liệu `output_stage2.npz`, suy dẫn ra toàn bộ 11 khóa vòng, băm SHA-256 để tái tạo khóa AES-GCM và giải mã `flag-stage2`.

File dữ liệu cung cấp `output_stage2.npz` chứa:
* `plaintexts`: 16 bản rõ ngẫu nhiên ($16 \times 16$ bytes).
* `ciphertexts`: 16 bản mã tương ứng mã hóa qua 10 vòng của DeCipher.
* `proofs`: Mảng 4 chiều chứa hiệu XOR trạng thái giữa các cặp bản mã tại từng vòng.
* `flag`: Bản mã của cờ được mã hóa bằng AES-GCM với khóa bí mật được tính bằng:
  $$\text{aes\_key} = \text{SHA256}(\text{decipher.\_round\_keys}).\text{digest}()$$

---

## 2. Điểm khác biệt mấu chốt giữa Stage 1 và Stage 2

| Đặc điểm | Stage 1 | Stage 2 |
| :--- | :--- | :--- |
| **Nguồn gốc khóa AES** | Sinh ngẫu nhiên (`flag_key = os.urandom(16)`) | Băm trực tiếp từ các khóa vòng của DeCipher |
| **Dữ liệu cung cấp thêm** | Có trường `wrapped_key` | **Không có `wrapped_key`** |
| **Cách thu hồi cờ** | Dùng `base_key` để giải mã `wrapped_key` | Dùng `base_key` để tái tạo toàn bộ `_round_keys` rồi băm SHA-256 |

Trong Stage 2, tác giả không cho `wrapped_key`. Điều này có nghĩa là ta không thể chỉ "tìm cách giải mã ngược một khối", mà bắt buộc phải khôi phục được **chính xác 100% từng byte của `base_key`** (hoặc toàn bộ 176 bytes của 11 khóa vòng), bởi vì chỉ cần sai lệch 1 bit duy nhất thì giá trị băm SHA-256 sẽ thay đổi hoàn toàn (hiệu ứng tuyết lở - avalanche effect) và không thể giải mã được AES-GCM.

---

## 3. Quá trình thám mã vi sai và tuyến tính hóa

Phương pháp thu hồi `base_key` tương tự như Stage 1, dựa trên 3 bước chính:

### Bước 1: Đảo ngược các biến đổi tuyến tính
Tại mỗi vòng $r \in [0, 9]$:
1. Trích xuất hiệu vi sai giữa bản ghi thứ $0$ và thứ $b$ từ `proofs[0, b, r + 1]`.
2. Áp dụng biến đổi ngược của MixColumns và ShiftRows lên hiệu vi sai:
   $$\Delta_{\text{after\_sbox}}[b] = \text{ShiftRows}^{-1} \left( \text{MixColumns}^{-1} \left( \text{proofs}[0, b, r + 1] \right) \right)$$

### Bước 2: Lọc ứng viên byte khóa vòng bằng bảng S-box
Với mỗi vị trí byte $i \in [0, 15]$:
Ta kiểm tra tất cả $256$ giá trị $k \in [0, 255]$ thỏa mãn:
$$\text{SBOX}[x_0 \oplus k] \oplus \text{SBOX}[x_b \oplus k] = \Delta_{\text{after\_sbox}}[b][i], \quad \forall b \in [1, 15]$$
Nhờ tính chất phân rã của S-box tác giả tự định nghĩa:
$$\text{SBOX}(x) = L(x) \oplus c_0 \oplus N(x)$$
Tập hợp các ứng viên $k$ hợp lệ tạo thành một không gian con affine trên $\mathbb{F}_2^8$. Ta biểu diễn không gian này dưới dạng các phương trình tuyến tính trên trường nhị phân $\mathbb{F}_2$.

### Bước 3: Thiết lập và giải hệ phương trình 448 biến trên $\mathbb{F}_2$
Khóa mở rộng của AES (Key Schedule) biến đổi 16 bytes của `base_key` ($W_0, W_1, W_2, W_3$) thành 44 từ khóa cho 11 vòng:
$$W_i = W_{i-4} \oplus \text{SubWord}(\text{RotWord}(W_{i-1})) \oplus \text{RCON}[i/4 - 1] \quad (\text{khi } i \equiv 0 \pmod 4)$$
$$W_i = W_{i-4} \oplus W_{i-1} \quad (\text{khi } i \not\equiv 0 \pmod 4)$$

Tất cả các phép tính trên đều là phép XOR tuyến tính, ngoại trừ hàm `SubWord` chứa S-box. Ta đưa thêm $10 \times 32 = 320$ biến biểu diễn đầu ra của `SubWord`.
Cộng với 128 biến của `base_key`, ta có hệ phương trình tuyến tính với $448$ biến trên $\mathbb{F}_2$.
Giải hệ phương trình này bằng thuật toán khử Gauss trên $\mathbb{F}_2$, ta thu được nghiệm duy nhất cho `base_key`:
```text
[+] Recovered base_key : 2f3762f3f277d89957613a661802dd5c
```

---

## 4. Suy dẫn khóa AES-GCM và Đọc cờ

Khi đã có `base_key`:
1. Chạy hàm mở rộng khóa chuẩn `key_schedule(base_key, 11)` để sinh ra toàn bộ 11 khóa vòng `_round_keys` (mỗi khóa 16 bytes, tổng cộng 176 bytes).
2. Tính giá trị băm SHA-256 của toàn bộ mảng `_round_keys`:
   $$\text{aes\_key} = \text{SHA256}(\text{cipher.\_round\_keys}).\text{digest}()$$
   ```text
   [+] Derived AES key    : 8c59621af7d2d4cfeba8b3524120d0775ed1c0def20192a7276cd6607865d61f
   ```
3. Sử dụng khóa `aes_key` với `nonce = b'\x00' * 12` để giải mã bản mã cờ `flag`:
   $$\text{FLAG} = \text{AESGCM}(\text{aes\_key}).\text{decrypt}(b'\x00' * 12, \text{flag\_enc})$$

---

## 5. Script khai thác và Kết quả

Mã nguồn khai thác chi tiết nằm tại [solve_stage2.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/decipher-1/solve_stage2.py).

Chạy script:
```bash
python3 solve_stage2.py
```

### Kết quả đầu ra:
```text
[+] Recovered base_key : 2f3762f3f277d89957613a661802dd5c
[+] Derived AES key    : 8c59621af7d2d4cfeba8b3524120d0775ed1c0def20192a7276cd6607865d61f
[+] FLAG               : gctf{gaus5_and_g41oi5_to_7h3_re5cue}
```
