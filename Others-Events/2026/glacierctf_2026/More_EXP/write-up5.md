# Write-up: More EXP (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Mật mã khóa công khai RSA (RSA Public Key Cryptography), Rò rỉ Modulus, Tấn công cùng Modulus (RSA Common Modulus Attack).
* **Mục tiêu:** Khôi phục chuỗi bí mật `FLAG` được mã hóa bởi dịch vụ RSA trên server mà không biết khóa bí mật $d$ hay phân tích thừa số nguyên tố của $N = p \cdot q$.

Dịch vụ cung cấp giao diện JSON qua kết nối mạng:
* Người dùng có thể gửi yêu cầu: `{"e": <số_mũ>, "msg": <thông_điệp>}`.
* Nếu cung cấp `msg`: server mã hóa $c = \text{msg}^e \pmod N$.
* Nếu **không** cung cấp `msg`: server tự động mã hóa cờ: $c = \text{FLAG}^e \pmod N$.
* Server yêu cầu số mũ $e \ge 65537$ (0x10001).

---

## 2. Kiến thức nền tảng cho người mới bắt đầu

### Hệ mật mã RSA hoạt động thế nào?
1. Người tạo sinh 2 số nguyên tố lớn bí mật $p$ và $q$.
2. Modulus công khai là $N = p \cdot q$.
3. Khóa công khai là số mũ $e$ (thường là 65537).
4. Phép mã hóa một số nguyên $m < N$:
   $$c = m^e \pmod N$$
5. Thông thường, việc giải mã đòi hỏi phải biết $d = e^{-1} \pmod{\phi(N)}$, điều này yêu cầu phân tích thừa số nguyên tố $N \to p \cdot q$. Với $N$ dài 2048-bit hoặc 4096-bit, việc phân tích thừa số là hoàn toàn bất khả thi với công nghệ hiện nay.

Tuy nhiên, nếu người thiết kế hệ thống mắc lỗi triển khai, ta có thể khôi phục bản rõ $m$ mà **không cần phân tích $N$ thành thừa số nguyên tố**.

---

## 3. Lỗ hổng 1: Thu hồi Modulus $N$ qua điểm kỳ dị $(-1)$

Trong đề bài, server không in ra giá trị của $N$. Nhưng server cho phép ta mã hóa một số nguyên bất kỳ với số mũ $e$ tùy chọn ($e \ge 65537$).
Ta gửi thông điệp:
$$\text{msg} = -1 \quad \text{với số mũ lẻ } e = 65537$$
Theo số học modulo:
$$-1 \equiv N - 1 \pmod N$$
Vì $e = 65537$ là một số lẻ, nên:
$$c \equiv (-1)^{65537} \equiv -1 \equiv N - 1 \pmod N$$
Server tính toán và trả về số dư không âm nhỏ nhất, chính là số $N - 1$!
Do đó, ta chỉ cần cộng thêm 1 vào kết quả nhận được:
$$N = c + 1$$
Chỉ với **1 truy vấn**, ta đã trích xuất được toàn bộ Modulus $N$ 2048-bit mà không cần đoán mò!

---

## 4. Lỗ hổng 2: Tấn công cùng Modulus (Common Modulus Attack)

Khi không truyền trường `"msg"`, server sẽ mã hóa `FLAG` với số mũ $e$ mà ta chọn:
$$c = \text{FLAG}^e \pmod N$$
Ta thực hiện 2 truy vấn với 2 số mũ liên tiếp:
1. Gửi $e_1 = 65537 \implies c_1 \equiv \text{FLAG}^{65537} \pmod N$
2. Gửi $e_2 = 65538 \implies c_2 \equiv \text{FLAG}^{65538} \pmod N$

### Toán học đằng sau đòn tấn công
Hai số nguyên liên tiếp luôn nguyên tố cùng nhau, nghĩa là:
$$\gcd(e_1, e_2) = \gcd(65537, 65538) = 1$$
Theo **Định lý Bézout** (giải bằng thuật toán Euclid mở rộng), luôn tồn tại hai số nguyên $x$ và $y$ sao cho:
$$e_1 \cdot x + e_2 \cdot y = 1$$
Lấy lũy thừa tương ứng các bản mã và nhân lại với nhau theo modulo $N$:
$$c_1^x \cdot c_2^y \equiv (\text{FLAG}^{e_1})^x \cdot (\text{FLAG}^{e_2})^y \equiv \text{FLAG}^{e_1 x + e_2 y} \equiv \text{FLAG}^1 \equiv \text{FLAG} \pmod N$$

*Chú ý:* Trong phương trình Bézout, chắc chắn sẽ có một số âm (ví dụ $y < 0$). Khi đó ta chỉ cần tính nghịch đảo modulo của bản mã tương ứng:
$$c_2^y = (c_2^{-1})^{-y} \pmod N$$
(với $c_2^{-1}$ là nghịch đảo nhân của $c_2$ theo modulo $N$).

---

## 5. Script khai thác hoàn chỉnh

Xem mã nguồn tại [solve.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/More_EXP/solve.py):

```python
#!/usr/bin/env python3
import json
from pwn import remote

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    g, y, x = egcd(b % a, a)
    return (g, x - (b // a) * y, y)

def common_modulus(c1, c2, e1, e2, n):
    g, x, y = egcd(e1, e2)
    assert g == 1
    if x < 0:
        c1 = pow(c1, -1, n)
        x = -x
    if y < 0:
        c2 = pow(c2, -1, n)
        y = -y
    return (pow(c1, x, n) * pow(c2, y, n)) % n

def main():
    io = remote("challs.glacierctf.com", 13374)

    # 1. Thu hồi N bằng msg = -1 và e = 65537
    io.recvuntil(b"> ")
    io.sendline(json.dumps({"e": 65537, "msg": -1}).encode())
    line = io.recvline().decode()
    val_hex = line.split(":")[-1].strip()
    N = int(val_hex, 16) + 1
    print(f"[+] Recovered N ({N.bit_length()} bits)")

    # 2. Lấy c1 cho FLAG với e1 = 65537
    io.recvuntil(b"> ")
    io.sendline(json.dumps({"e": 65537}).encode())
    c1 = int(io.recvline().decode().split(":")[-1].strip(), 16)

    # 3. Lấy c2 cho FLAG với e2 = 65538
    io.recvuntil(b"> ")
    io.sendline(json.dumps({"e": 65538}).encode())
    c2 = int(io.recvline().decode().split(":")[-1].strip(), 16)

    # 4. Common Modulus Attack
    flag_int = common_modulus(c1, c2, 65537, 65538, N)
    flag = bytes.fromhex(hex(flag_int)[2:]).decode()
    print(f"[+] FLAG: {flag}")

if __name__ == "__main__":
    main()
```
