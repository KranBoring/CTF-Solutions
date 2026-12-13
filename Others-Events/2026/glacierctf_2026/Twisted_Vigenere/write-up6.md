# Write-up: Twisted Vigenere (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Bộ sinh số giả ngẫu nhiên Mersenne Twister (MT19937), Đại số tuyến tính trên trường nhị phân $\mathbb{F}_2$, Tấn công Vigenère XOR cipher.
* **Mục tiêu:** Khôi phục `flag` (đóng vai trò là khóa bí mật có độ dài $L$ bytes) từ một bản mã $CT$ dài 2536 bytes.

Chương trình `gen.py` thực hiện:
```python
vigenere = Vigenere(flag) # Khóa là flag bí mật lặp lại liên tục
pt = random.randbytes(2536) # Bản rõ sinh bởi Mersenne Twister MT19937 của Python
ct = vigenere.encrypt(pt) # ct = pt ^ keystream
```
Kết quả $CT$ được mã hóa Base64 và lưu trong `output.txt`.

---

## 2. Kiến thức nền tảng cho người mới bắt đầu

### 1. Phép mã hóa Vigenère XOR
Bản rõ $PT$ được XOR với khóa lặp $K = \text{flag} \parallel \text{flag} \dots$:
$$CT_i = PT_i \oplus K_{i \pmod L}$$
Nếu biết $PT$, ta sẽ tính được $K$ dễ dàng bằng $K = CT \oplus PT$. Tuy nhiên, $PT$ ở đây được sinh ra ngẫu nhiên bằng `random.randbytes(2536)`.

### 2. Mersenne Twister (MT19937) hoạt động như thế nào?
Module `random` chuẩn của Python sử dụng thuật toán sinh số giả ngẫu nhiên **Mersenne Twister (MT19937)**. Mặc dù có tính ngẫu nhiên thống kê tốt, **MT19937 hoàn toàn không an toàn về mặt mật mã (Not Cryptographically Secure)**.

Cơ chế tạo số của MT19937 gồm 2 phần:
1. **Trạng thái nội bộ (Internal State):** Gồm 624 số nguyên 32-bit: $U_0, U_1, \dots, U_{623}$.
2. **Khuếch tán đầu ra (Tempering):** Mỗi từ trạng thái $U_t$ được biến đổi qua 4 bước bitwise để tạo thành từ đầu ra $W_t$:
   $$y_1 = U_t \oplus (U_t \gg 11)$$
   $$y_2 = y_1 \oplus ((y_1 \ll 7) \ \& \ \texttt{0x9d2c5680})$$
   $$y_3 = y_2 \oplus ((y_2 \ll 15) \ \& \ \texttt{0xefc60000})$$
   $$W_t = y_3 \oplus (y_3 \gg 18)$$
3. **Cập nhật trạng thái (Twist step):** Sau khi sử dụng hết 624 từ, mảng trạng thái được cập nhật bằng công thức truy hồi:
   $$U_t = U_{t-227} \oplus ((U_{t-624}[31] \parallel U_{t-623}[:31]) \cdot A)$$

---

## 3. Điểm yếu cốt lõi: Tính tuyến tính trên trường $\mathbb{F}_2$

Điểm yếu chí mạng của Mersenne Twister là: **Cả 4 bước Tempering lẫn công thức Twist step đều là các phép biến đổi TUYẾN TÍNH trên trường nhị phân $\mathbb{F}_2$ (các phép XOR và dịch bit)!**

* Phép đảo ngược tempering (`untemper`): có thể giải hoàn toàn tuyến tính trên từng bit.
* Vì $PT_t = CT_t \oplus K_t$, mỗi bit của bản rõ $PT$ là một biểu thức bậc nhất tuyến tính của các bit khóa $k_0, k_1, \dots, k_{8L-1}$ trên $\mathbb{F}_2$.
* Khi đưa qua hàm `untemper`, các bit của trạng thái $U_t$ cũng là biểu thức tuyến tính của các bit khóa $k$!

### Dư thừa phương trình (Equation Overdeterminacy)
Bản mã có 2536 bytes $= 634$ từ 32-bit:
* 624 từ đầu tiên ($t = 0 \dots 623$) định nghĩa 624 từ trạng thái ban đầu $U_0 \dots U_{623}$.
* **10 từ dư ra ($t = 624 \dots 633$):** Phải thỏa mãn công thức truy hồi Twist:
  $$U_t = U_{t-227} \oplus \text{twist}(U_{t-624}, U_{t-623})$$
Mỗi từ 32-bit cung cấp 32 phương trình tuyến tính trên $\mathbb{F}_2$. Với 10 từ, ta có:
$$10 \times 32 = 320 \text{ phương trình tuyến tính trên } \mathbb{F}_2!$$
Ngoài ra, vì các ký tự của cờ là ký tự ASCII in được, bit cao nhất (MSB) của mỗi byte luôn bằng 0 ($k_{8i+7} = 0$), bổ sung thêm $L$ phương trình nữa.

---

## 4. Chiến lược giải mã từng bước

1. **Quét độ dài khóa $L$:**
   Ta duyệt $L$ từ 6 đến 100.
2. **Lập hệ phương trình $M \cdot \vec{k} = \vec{v}$ trên $\mathbb{F}_2$:**
   * Ẩn số là vector $8L$ bit của cờ: $\vec{k} \in \mathbb{F}_2^{8L}$.
   * Với độ dài $L$ sai: Các phương trình từ MT19937 sẽ mâu thuẫn lẫn nhau $\implies$ hệ phương trình vô nghiệm (`ValueError` khi giải ma trận).
   * Với độ dài $L$ đúng: Hệ phương trình nhất quán và giải ra nghiệm duy nhất của các bit khóa!
3. **Chuyển các bit thu được về ký tự ASCII** để đọc trực tiếp cờ.

---

## 5. Script khai thác hoàn chỉnh

Xem mã nguồn tại [solve.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Twisted_Vigenere/solve.py).

Chạy script với SageMath:
```bash
sage solve.py
```

### Kết quả:
```text
[*] Ciphertext length: 2536 bytes (634 words)
[*] Đợt 1: Quét L = 6..46 (không ép prefix)...
[*] Đợt 2: Quét L = 46..100 (có hỗ trợ prefix)...
[?] Hệ nhất quán tại L=47 (prefix=b'gctf{', nullity=0): b'gctf{from_rand0m_!mpor+_n0+_s0_r4nd0m_af+3r_al1}'
[+] Flag chính xác: gctf{from_rand0m_!mpor+_n0+_s0_r4nd0m_af+3r_al1}
```

Flag:
```text
gctf{from_rand0m_!mpor+_n0+_s0_r4nd0m_af+3r_al1}
```
