# Write-up: Cold Echo (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Đa thức trên trường hữu hạn (Polynomials over Finite Fields), Phân tích nhân tử (Polynomial Factorization), Thuật toán Meet-in-the-Middle, Xác thực chữ ký số ECDSA.
* **Mục tiêu:** Khôi phục một đa thức bí mật $P(X)$ bậc $d = 42$ trên trường hữu hạn $\mathbb{F}_p$ ($p = 17179869143$), sau đó xác thực chữ ký ECDSA để lấy flag.

Hệ thống cung cấp một file `archive.json` chứa:
1. Số nguyên tố $p = 17179869143$ và bậc của đa thức $d = 42$.
2. 42 cặp điểm đo `trace`: mỗi cặp $[u, \text{reading}]$ thỏa mãn:
   $$\text{reading} \equiv P(u) \cdot P(u^{-1}) \pmod p$$
3. 1 điểm đo xuôi `forward`: $[t, \text{reading}] = [89, 11033196826]$, nghĩa là:
   $$P(89) \equiv 11033196826 \pmod p$$
4. Quy trình commissioning chuẩn hóa: $P(1) = 1 \pmod p$.
5. Khóa công khai ECDSA (`public_key_pem`), chữ ký số (`receipt_der_b64`) và phần thân flag bị che (`flag_mask_b64`).

---

## 2. Phân tích bài toán cho người mới bắt đầu

### Vấn đề gặp phải
Đa thức $P(X)$ có bậc $d = 42$, nghĩa là có $43$ hệ số chưa biết:
$$P(X) = c_0 + c_1 X + c_2 X^2 + \dots + c_{42} X^{42}$$
Thông thường, để tìm 43 hệ số ta cần 43 phương trình tuyến tính $P(x_i) = y_i$. Nhưng ở đây ta chỉ có $P(1) = 1$ và $P(89) = 11033196826$. Còn 42 dữ kiện còn lại lại có dạng phi tuyến:
$$P(u) \cdot P(u^{-1}) = \text{reading}$$

### Ý tưởng đột phá: Đa thức đối xứng $H(X)$
Xét biểu thức đối xứng qua phép nghịch đảo:
$$G(X) = P(X) \cdot P(X^{-1})$$
Khi nhân $G(X)$ với $X^d$, ta được một đa thức đại số chuẩn $H(X)$:
$$H(X) = X^d \cdot P(X) \cdot P(X^{-1})$$
* Bậc của $H(X)$ là $2d = 84$.
* Khi khai triển tích, ta nhận thấy các hệ số của $G(X)$ đối xứng qua số mũ 0:
  $$G(X) = A_0 + \sum_{m=1}^{d} A_m (X^m + X^{-m})$$
  trong đó $A_m = \sum_i c_i c_{i+m}$.
* Đa thức $H(X)$ có dạng:
  $$H(X) = A_d + A_{d-1} X + \dots + A_1 X^{d-1} + A_0 X^d + A_1 X^{d+1} + \dots + A_d X^{2d}$$

### Chuyển đổi về hệ phương trình tuyến tính
Với mỗi điểm đo $u$ trong `trace`:
$$G(u) = A_0 + \sum_{m=1}^{d} A_m (u^m + u^{-m}) \equiv \text{reading} \pmod p$$
* Chú ý rằng các giá trị $u^m + u^{-m}$ đều là số đã biết!
* Chỉ có các ẩn số $A_0, A_1, \dots, A_d$ là cần tìm.
* Ta có 42 phương trình từ 42 cặp `trace`, cộng thêm điều kiện $P(1) = 1 \implies G(1) = P(1)^2 = 1$:
  $$A_0 + 2 \sum_{m=1}^{d} A_m = 1 \pmod p$$
Tổng cộng ta có đúng **43 phương trình bậc nhất cho 43 ẩn số** $A_0, \dots, A_{42}$! Đây là một hệ phương trình tuyến tính vuông $43 \times 43$ trên trường $\mathbb{F}_p$, hoàn toàn giải được bằng phép khử Gauss thông thường.

---

## 3. Khôi phục đa thức $P(X)$ từ $H(X)$

### Phân tích nhân tử (Factorization)
Sau khi giải ra các hệ số $A_m$, ta xây dựng được đa thức $H(X)$ bậc 84. Vì $H(X) = X^d P(X) P(X^{-1})$, các nghiệm của $H(X)$ luôn xuất hiện theo từng cặp nghịch đảo: nếu $\alpha$ là nghiệm thì $\alpha^{-1}$ cũng là nghiệm.
Phân tích $H(X)$ thành các đa thức bất khả quy trên $\mathbb{F}_p$:
$$H(X) = P_{\text{base}}(X)^2 \cdot \prod_{i=1}^{k} \left( g_i(X) \cdot g_i^*(X) \right)$$
với $g_i^*(X) = X^{\deg g_i} g_i(X^{-1})$ (chuẩn hóa monic).

Khi phân tích thực tế, ta thu được $k = 42$ cặp nhân tử độc lập bậc 1 (hoặc các bậc nhỏ). Để tạo thành đa thức $P(X)$, với mỗi cặp $(g_i, g_i^*)$, ta phải chọn **đúng một trong hai** nhân tử:
$$P(X) \propto P_{\text{base}}(X) \cdot \prod_{i=1}^{42} f_i(X), \quad \text{với } f_i \in \{g_i, g_i^*\}$$
Tổng số cách chọn là $2^{42} \approx 4.4 \times 10^{12}$ tổ hợp. Duyệt tuần tự $2^{42}$ trường hợp là bất khả thi!

---

## 4. Tăng tốc bằng thuật toán Meet-in-the-Middle

Để tìm tổ hợp đúng mà không cần duyệt $2^{42}$ lần, ta tận dụng điểm đọc xuôi $P(89) = 11033196826$:
1. Thay vì nhân đa thức, ta chỉ cần tính giá trị vô hướng của từng nhân tử tại $X = 89$ và $X = 1$:
   $$u_0^{(i)} = \frac{g_i(89)}{g_i(1)} \pmod p, \quad u_1^{(i)} = \frac{g_i^*(89)}{g_i^*(1)} \pmod p$$
2. Chia 42 cặp thành 2 nửa:
   * **Nửa trái (21 cặp):** Duyệt $2^{21} \approx 2 \times 10^6$ tổ hợp, tính tích và lưu vào bảng băm `left_table[prod] = mask`.
   * **Nửa phải (21 cặp):** Duyệt $2^{21}$ tổ hợp, tính giá trị cần tìm ở nửa trái `needed = target * prod_right^(-1) mod p` và tra cứu trong bảng băm.
3. Độ phức tạp giảm từ $2^{42}$ xuống còn $2 \times 2^{21} \approx 4 \times 10^6$ phép tính (chỉ mất vài giây trên máy tính thông thường).

---

## 5. Xác thực chữ ký số ECDSA & Giải mã Flag

Meet-in-the-Middle sẽ tìm ra một số đa thức ứng viên cùng thỏa mãn $P(1) = 1$ và $P(89) = 11033196826$. Để biết chính xác đa thức nào là bản gốc của controller, ta dùng khóa công khai ECDSA (`public_key_pem`) để kiểm tra chữ ký (`receipt_der_b64`) trên bản tin biên lai:

```text
GLACIER-COLD-ECHO-v1
<batch>
<prime> <degree>
<one line per trace pair, in file order>
<t> <forward reading>
<constant coefficient> <coefficient of X> ... <coefficient of X^degree>
```

Đa thức ứng viên thứ 92 (Match #92) vượt qua xác thực chữ ký ECDSA thành công!

Cuối cùng, tính flag:
$$\text{pad} = \text{SHA256}(\texttt{b"cold-echo-flag-pad-v1\textbackslash n"} + \text{receipt\_message})$$
$$\text{flag\_bytes} = \text{base64\_decode}(\text{flag\_mask\_b64}) \oplus \text{pad}[:18]$$
Mã hóa `flag_bytes` sang URL-safe Base64 (bỏ dấu `=`) để thu được flag.

---

## 6. Mã khai thác hoàn chỉnh

Xem mã nguồn thực thi đầy đủ tại [Solve-personal.py](file:///home/kran-rpg/Hacker_Space/CTF/Others-Events/2026/glacierctf_2026/Cold_Echo/Solve-personal.py).

```bash
# Chạy script giải mã
sage Solve-personal.py
```

### Kết quả đầu ra:
```text
[+] Đã giải xong hệ tuyến tính 43x43.
[+] Phân tích H(x) xong: 42 cặp nhân tử độc lập (tổng 4398046511104 tổ hợp).
[+] Khớp thành công chữ ký ECDSA ở nghiệm #92!
[+] Hệ số chuẩn của P(X):
[11782335728, 15050702239, 3797047751, 7416381152, ..., 5926339596]

[+] FLAG: gctf{th3_1c3_k3pt_th3_r3c31pt}
```
