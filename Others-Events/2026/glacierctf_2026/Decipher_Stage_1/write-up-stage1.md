# Write-up: DeCipher - Stage 1 (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Thám mã vi sai (Differential Cryptanalysis), Cấu trúc mạng SPN (AES-like Block Cipher), Tuyến tính hóa trên trường nhị phân $\mathbb{F}_2$, Đại số tuyến tính & Phép khử Gauss.
* **Mục tiêu:** Khôi phục `base_key` 16 bytes của bộ mã hóa DeCipher, từ đó giải mã `wrapped_key` để lấy khóa AES-GCM và đọc `flag-stage1`.

File dữ liệu cung cấp `output_stage1.npz` chứa:
* `plaintexts`: 16 bản rõ ngẫu nhiên ($16 \times 16$ bytes).
* `ciphertexts`: 16 bản mã tương ứng mã hóa qua 10 vòng của DeCipher.
* `proofs`: Mảng 4 chiều chứa hiệu XOR trạng thái giữa các cặp bản mã tại từng vòng:
  $$\text{proofs}[i, j, r] = \text{State}_i^{(r)} \oplus \text{State}_j^{(r)}$$
* `wrapped_key`: Khóa AES-GCM bị mã hóa bởi DeCipher: $\text{wrapped\_key} = \text{DeCipher.encrypt}(\text{flag\_key})$.
* `flag`: Bản mã của cờ được mã hóa bằng AES-GCM với `flag_key` và `nonce = b'\x00' * 12`.

---

## 2. Kiến thức nền tảng cho người mới bắt đầu

### 2.1. Cấu trúc mạng SPN (Substitution-Permutation Network) của AES
DeCipher hoạt động tương tự như thuật toán mã hóa khối tiêu chuẩn AES-128 gồm 10 vòng (rounds):
* Trạng thái là một ma trận $4 \times 4$ bytes (16 bytes).
* Mỗi vòng lặp gồm 4 bước:
  1. **AddRoundKey:** XOR từng byte của trạng thái với khóa vòng `rk[i]`. (Phép toán tuyến tính trên $\mathbb{F}_2$)
  2. **SubBytes (S-box):** Thay thế từng byte phi tuyến tính thông qua bảng tra `SBOX`. Đây là **thành phần phi tuyến tính duy nhất** của thuật toán nhằm chống lại các đòn tấn công đại số.
  3. **ShiftRows:** Dịch chuyển tuần hoàn các hàng của ma trận trạng thái. (Phép toán tuyến tính)
  4. **MixColumns:** Nhân từng cột với ma trận ma thuật trên trường Galois $GF(2^8)$. (Phép toán tuyến tính)

### 2.2. Hiệu vi sai (XOR Difference) là gì?
Nếu ta có hai giá trị $A$ và $B$, hiệu vi sai giữa chúng được định nghĩa bằng phép XOR:
$$\Delta = A \oplus B$$
Các phép toán tuyến tính như ShiftRows và MixColumns có tính chất phân phối với phép XOR:
$$\text{MixColumns}(A) \oplus \text{MixColumns}(B) = \text{MixColumns}(A \oplus B)$$
$$\text{ShiftRows}(A) \oplus \text{ShiftRows}(B) = \text{ShiftRows}(A \oplus B)$$
Điều này có nghĩa là: **Nếu biết hiệu vi sai sau MixColumns và ShiftRows, ta có thể đảo ngược các phép toán này để tìm chính xác hiệu vi sai ngay trước đó (ngay sau lớp S-box)!**

---

## 3. Lỗ hổng cốt lõi của bài toán

Trong file `decipher.py`, tác giả đã để lộ mảng `proofs`:
```python
def gen_proofs(self) -> np.ndarray:
    proofs = np.array(self._proofs)
    second_order_proofs = proofs[:, None] ^ proofs[None, :]
    return second_order_proofs
```
Hàm này lưu lại trạng thái trung gian của mọi bản rõ tại từng vòng và tính hiệu XOR chéo giữa tất cả các cặp $(i, j)$:
$$\Delta \text{State}_{i, j}^{(r)} = \text{State}_i^{(r)} \oplus \text{State}_j^{(r)}$$

### Đảo ngược về đầu ra của S-box
Ở vòng $r$, ta có hiệu trạng thái đầu ra $\Delta \text{State}_{0, b}^{(r+1)}$ (đã đi qua SubBytes $\to$ ShiftRows $\to$ MixColumns).
Vì MixColumns và ShiftRows là các ánh xạ tuyến tính khả nghịch, ta đảo ngược:
$$\Delta_{\text{after\_sbox}} = \text{ShiftRows}^{-1} \left( \text{MixColumns}^{-1} \left( \Delta \text{State}_{0, b}^{(r+1)} \right) \right)$$
Bây giờ, tại từng byte $i$ ($i = 0 \dots 15$), ta biết:
* Giá trị vào S-box của bản rõ 0: $x_0 \oplus k$
* Giá trị vào S-box của bản rõ $b$: $x_b \oplus k$
* Hiệu đầu ra sau S-box: $\Delta_{\text{after\_sbox}}[b][i]$
với $k = rk[i]$ là byte khóa vòng cần tìm!

Phương trình vi sai tại từng byte:
$$\text{SBOX}[x_0 \oplus k] \oplus \text{SBOX}[x_b \oplus k] = \Delta_{\text{after\_sbox}}[b][i]$$

Vì một byte chỉ có $256$ giá trị khả dĩ ($0 \to 255$), ta chỉ cần thử tất cả $k \in [0, 255]$ qua 15 cặp dấu vết ($b = 1 \dots 15$). Số lượng ứng viên $k$ thỏa mãn sẽ bị thu hẹp chỉ còn **1 hoặc một không gian con affine rất nhỏ**!

---

## 4. Từng bước giải mã (Stage 1)

### Bước 1: Thu hồi khóa vòng và thiết lập hệ phương trình $\mathbb{F}_2$
1. Bảng S-box của tác giả có tính chất phân rã affine đặc biệt:
   $$\text{SBOX}(x) = L(x) \oplus c_0 \oplus N(x)$$
   với $L(x)$ là phần tuyến tính và $N(x)$ có nhiều bit đầu ra thuần affine.
2. Qua 10 vòng, ta thu thập được các phương trình ràng buộc affine cho các byte của khóa vòng.
3. Thuật toán sinh khóa của AES (Key Schedule) cũng gần như tuyến tính hoàn toàn (chỉ có hàm `SubWord` chứa S-box). Bằng cách đưa thêm các biến phụ cho đầu ra của `SubWord`, ta mô hình hóa toàn bộ quá trình thành một **hệ phương trình tuyến tính gồm 448 biến trên $\mathbb{F}_2$**:
   * 128 biến cho `base_key` ban đầu ($16 \times 8$ bits).
   * $10 \times 32 = 320$ biến cho các giá trị sau `SubWord` của 10 vòng.
4. Áp dụng **Phép khử Gauss (Gaussian Elimination)** trên trường $\mathbb{F}_2$ để giải hệ phương trình và tìm ra chính xác 16 bytes của `base_key`:
   ```text
   [+] Recovered base_key : fc417d0d233a97a57521f12792672e88
   ```

### Bước 2: Giải mã `wrapped_key`
Trong Stage 1, `flag_key` đã bị mã hóa bởi DeCipher:
$$\text{wrapped\_key} = \text{DeCipher.encrypt}(\text{flag\_key})$$
Khi đã có `base_key`, ta chỉ việc khởi tạo lại `DeCipher(base_key)` và gọi hàm giải mã:
$$\text{flag\_key} = \text{cipher.decrypt}(\text{wrapped\_key})$$
Thu được:
```text
[+] Recovered flag_key : 9f291cd4aced45919deae8677ef88f0f
```

### Bước 3: Đọc cờ bằng AES-GCM
Dùng `flag_key` và `nonce = b'\x00' * 12` giải mã `flag`:
$$\text{FLAG} = \text{AESGCM}(\text{flag\_key}).\text{decrypt}(\text{nonce}, \text{flag\_enc})$$

---

## 5. Script khai thác và Kết quả

Mã nguồn khai thác chi tiết nằm tại [solve_stage1.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Decipher_Stage_1/decipher-1/solve_stage1.py).

Chạy script:
```bash
python3 solve_stage1.py
```

### Kết quả đầu ra:
```text
[+] Recovered base_key : fc417d0d233a97a57521f12792672e88
[+] Recovered flag_key : 9f291cd4aced45919deae8677ef88f0f
[+] FLAG               : gctf{who_need5_th3_k3y_if_y0u_c4n_g3t_th3_pla1n73x7}
```
