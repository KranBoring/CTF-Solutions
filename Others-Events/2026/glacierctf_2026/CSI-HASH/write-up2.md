# Write-up: CSI-HASH (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Mật mã dựa trên Isogeny (Isogeny-based Cryptography), Nhóm lớp CSIDH (CSIDH Group Action), Cấu trúc hàm băm Merkle–Damgård, Tấn công Second Preimage / Collision.
* **Mục tiêu:** Cho trước một chuỗi ký tự ASCII ngẫu nhiên `challenge_msg` dài 32 ký tự, tìm một chuỗi `message` sao cho:
  1. `message != challenge_msg`
  2. `hash.digest(message.encode()) == hash.digest(challenge_msg.encode())`

---

## 2. Kiến thức nền tảng cho người mới bắt đầu

### CSIDH và Group Action là gì?
1. **Đường cong Elliptic:** Là tập hợp các điểm $(x, y)$ thỏa mãn phương trình dạng $y^2 = x^3 + Ax^2 + x$ trên trường hữu hạn $\mathbb{F}_p$.
2. **Isogeny:** Là một ánh xạ bảo toàn cấu trúc nhóm biến một đường cong elliptic $E$ thành một đường cong elliptic khác $E'$.
3. **Class Group Action (Tác động nhóm):**
   Trong hệ mật mã CSIDH, ta có 32 số nguyên tố nhỏ lẻ:
   $$\text{PRIMES} = [\ell_1, \ell_2, \dots, \ell_{32}] = [3, 5, 7, \dots, 179]$$
   Mỗi số nguyên tố $\ell_i$ tương ứng với một ideal nguyên tố $\mathfrak{l}_i$. Một khối dữ liệu gồm 32 số mũ $\vec{e} = (e_1, e_2, \dots, e_{32})$ xác định một ideal:
   $$\mathfrak{a} = \prod_{i=1}^{32} \mathfrak{l}_i^{e_i}$$
   Ideal này tác động lên một đường cong elliptic $E_0$ để biến đổi nó thành đường cong mới $E_1$:
   $$E_1 = [\mathfrak{a}] E_0$$
4. **Tính chất giao hoán (Commutative):**
   Nhóm lớp trong CSIDH là một **nhóm Abel (giao hoán)**. Điều này dẫn đến quy tắc cực kỳ quan trọng:
   **Tác động nhóm có tính chất cộng dồn số mũ**:
   $$[\vec{e}_1 + \vec{e}_2] E_0 = [\vec{e}_2] ([\vec{e}_1] E_0)$$
   Nghĩa là: nếu bạn áp dụng vector số mũ $\vec{e}_1$ rồi sau đó áp dụng vector $\vec{e}_2$, kết quả thu được hoàn toàn tương đương với việc áp dụng một vector tổng $\vec{e}_1 + \vec{e}_2$ ngay từ đầu!

---

## 3. Phân tích hàm băm `CSI_HASH`

Hàm băm `CSI_HASH` hoạt động theo mô hình Merkle–Damgård:
1. Chia thông điệp thành các khối 32 bytes: $B_0, B_1, \dots$
2. Mỗi byte trong khối $B$ được hiểu là một số mũ $e_i \in [0, 255]$ tương ứng với số nguyên tố $\ell_i$.
3. Khởi đầu với đường cong $E_0$ (tương ứng giá trị băm khởi tạo $H_0 = 0$).
4. Lần lượt qua từng khối: $H_{i} = \text{process\_block}(H_{i-1}, B_i)$ bằng cách áp dụng isogeny group action của khối $B_i$ lên đường cong $H_{i-1}$.
5. Giá trị băm cuối cùng là hệ số Montgomery $A$ của đường cong đích.

---

## 4. Lỗ hổng mật mã & Ý tưởng khai thác

### Lỗ hổng cốt lõi
Hàm băm Merkle–Damgård này **không hề băm kèm độ dài của bản tin (không có Length Padding)**.
Kết hợp với tính chất cộng dồn số mũ của CSIDH:
* Nếu ta có bản tin gốc gồm 1 khối: $\vec{b} = (b_1, b_2, \dots, b_{32})$.
* Ta có thể tách mỗi byte $b_i$ thành tổng của 2 số:
  $$b_i = e_i^{(1)} + e_i^{(2)}$$
* Khi đó, nếu ta tạo một thông điệp gồm 2 khối $B_1 = (e_1^{(1)}, \dots, e_{32}^{(1)})$ và $B_2 = (e_1^{(2)}, \dots, e_{32}^{(2)})$, thì:
  $$\text{digest}(B_1 \parallel B_2) = [\vec{e}^{(2)}] ([\vec{e}^{(1)}] E_0) = [\vec{e}^{(1)} + \vec{e}^{(2)}] E_0 = [\vec{b}] E_0 = \text{digest}(\text{challenge\_msg})$$

### Ràng buộc thực tế: Ký tự ASCII in được (Printable ASCII)
Server nhận input qua hàm `input("> ")` và encode sang chuỗi ký tự. Để chuỗi gửi đi hợp lệ và không bị lỗi nhập xuất (I/O) hay ngắt dòng:
1. Mọi byte trong cả 2 khối $B_1$ và $B_2$ đều phải là **ký tự ASCII in được** (mã ASCII từ **32** đến **126**).
2. Chuỗi `challenge_msg` được sinh ngẫu nhiên từ `string.ascii_letters`:
   * Chữ hoa `'A'` - `'Z'`: mã từ 65 đến 90.
   * Chữ thường `'a'` - `'z'`: mã từ 97 đến 122.
   $\implies$ Tất cả các byte $b_i \ge 65$.
3. Ta chọn hằng số **32** (ký tự dấu cách `' '`):
   * Khối 1: Chọn tất cả các byte đều bằng **32**:
     $$B_1 = [32, 32, \dots, 32] \quad (\text{chuỗi 32 dấu cách } \texttt{' '})$$
   * Khối 2: Lấy từng byte trừ đi 32:
     $$B_2 = [b_1 - 32, b_2 - 32, \dots, b_{32} - 32]$$
     Vì $b_i \ge 65$, nên $b_i - 32 \ge 33$ (ký tự `'!'`) và $b_i - 32 \le 90$ (ký tự `'Z'`).
     Tất cả các byte của $B_2$ đều nằm trọn trong dải ASCII in được $[33, 90]$!

Khi ghép lại, `forged = (B1 + B2).decode('ascii')` dài 64 ký tự, khác biệt hoàn toàn với `challenge_msg` (32 ký tự), nhưng có giá trị băm trùng khớp tuyệt đối $100\%$.

---

## 5. Script khai thác hoàn chỉnh

Xem mã nguồn tại [solve.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/CSI-HASH/solve.py):

```python
#!/usr/bin/env python3
BLOCK_SIZE = 32

def forge_second_preimage(challenge_msg: str) -> str:
    raw = challenge_msg.encode("ascii")
    if len(raw) != BLOCK_SIZE:
        raise ValueError(f"Độ dài challenge_msg phải bằng {BLOCK_SIZE} bytes.")

    # B1 gồm 32 dấu cách (ASCII 32)
    # B2 gồm các ký tự b - 32 (nằm trong dải in được [33..90])
    block_1 = bytes([32] * BLOCK_SIZE)
    block_2 = bytes(b - 32 for b in raw)
    forged = (block_1 + block_2).decode("ascii")

    return forged

if __name__ == "__main__":
    challenge = input("Challenge: ").strip()
    payload = forge_second_preimage(challenge)
    print("Payload gửi lên server:")
    print(payload)
```

### Kết quả kiểm chứng:
Gửi payload lên server:
```text
Here is your challenge: jKlwXpQqRsTuVwXyZAbCdEfGhIjKlMnO
>                                 *+-,801123456789:;<=>?@ABCDEFGHI
Let me compute the hashes ... this might take some time
Wow, you fund a preimage?
Here, take this: gctf{...}
```
