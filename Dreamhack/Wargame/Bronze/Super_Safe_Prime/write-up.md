
# Super Safe Prime

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/3/2026

#### 1. Overview

* ![1796293697148](image/write-up/1796293697148.png)

* `Mục tiêu`: Phá mã custom RSA, giải mã ciphertext
* `Lỗ hỗng`:  $N$ phụ thuộc vào 1 biến
* `Kỹ thuật`: Binary Search

#### 2. Nền tảng cốt lõi

* Các bạn cần biết thuật toán chặt nhị phân

#### 3. Exploit chain

* Mã nguồn server: [Đọc](chal.py)
* Ta có cấu trúc của $N = p \cdot (2p^3 + 2\lfloor\sqrt{p}\rfloor + 1)$
* Lúc này, độ lớn của khóa công khai $N$ phụ thuộc vào độ lớn của $p$, ta có hàm số như sau: $f(x) = x \cdot (2x^3 + 2\lfloor\sqrt{x}\rfloor + 1)$ với $f(p) = N$
* Ta chỉ cần tìm ẩn $p$ là được.
* Với mọi $x_1 < x_2$ nguyên dương, ta có $f(x_1) < f(x_2)$, vì thế, hàm $f$ là hàm đơn điệu tăng ngặt, phương trình $f(x) = N$ có duy nhất 1 nghiệm là $p$
* $p$ có kích thước 512 bit, ta chặt nhị phân trong đoạn $[2^{511}, 2^{512} - 1]$
* Script: [Đọc](solve.py)
* ```
  DH{Sup3r_S4fe_Need5_an_Ind3pend3nt_Pr1me:IUVYSL4Mx32oRGJlTUsnKw==}
  ```

#### 4. Cách giải 2

* Khi $p$ tiến tới vô hạn, giá trị của $N$ lớn xấp xĩ $2p^4$, hay $\lfloor\frac{N}{2}\rfloor$ lớn xấp xĩ $p^4$
* Khi $p$ tăng 1 đơn vị, $\lfloor\frac{N}{2}\rfloor$ sẽ tăng thêm $(p+1)^4 - p^4 = 4p^3 + 6p^2 + 4p + 1$ đơn vị
* Giá trị gốc của $\lfloor\frac{N}{2}\rfloor = p^4 + p\lfloor\sqrt{p}\rfloor + \lfloor\frac{p}{2}\rfloor$
* Rõ ràng phần nhiễu của $\lfloor\frac{N}{2}\rfloor$ là $p\lfloor\sqrt{p}\rfloor + \lfloor\frac{p}{2}\rfloor$ nhỏ hơn rất nhiều so với khoảng cách tới lũy thừa bậc 4 kế tiếp là $4p^3 + 6p^2 + 4p + 1$, ta có dòng lập luận sau:

$$
p^4 < \left\lfloor \frac{N}{2} \right\rfloor < (p + 1)^4 \iff p < \sqrt[4]{\left\lfloor \frac{N}{2} \right\rfloor} < p + 1
$$

* Ta lấy căn bậc 4 nguyên của $\lfloor\frac{N}{2}\rfloor$, khi đó: $\left\lfloor\sqrt[4]{\left\lfloor \frac{N}{2} \right\rfloor}\right\rfloor = p$
* Script: [Đọc](solve_another.py)
