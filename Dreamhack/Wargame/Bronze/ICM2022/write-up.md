# ICM2022

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795763444132](image/write-up/1795763444132.png)
* `Mục tiêu`: Đảo ngược quá trình mã hóa để tính được $p$
* `Kỹ thuật`: Giải phương trình

#### 2. Nền tảng cốt lõi

* Các bạn cần biết code 1 số thư viện chi phép giải phương trình.
* Hoặc là các bạn giải tay =)))

#### 3. Exploit chain

* Quá trình mã hóa $p$ như sau:

$$
\frac{p}{n + 1} \cdot key1^{n+1} - \frac{p}{n + 1} \cdot key2^{n+1} = q
$$

* Ta có thể đặt nhân tử chung hoặc là để nguyên dạng phương trình như trên và thử lần lượt key1 từ 1 - 94 để tìm các thư viện tự tìm lại $p$
* Điều kiện của $p$ phải là 1 số nguyên (ta chỉ lấy nghiệm nguyên, bỏ qua các nghiệm hữu tỷ)
* Hoặc là các bạn biến đổi thẳng, đưa $p$ về 1 vế.

$$
\to \frac{p(key1^{n+1} - key2^{n+1})}{n + 1} = q \\
$$

$$
\to p = \frac{q(n + 1)}{key1^{n+1} - key2^{n+1}}
$$

* Khi đó, ta cũng sẽ thử lần lượt key1 và chỉ lấy nghiệm dương, nhưng không cần sử dụng các thư viện giải phương trình
* Script: [Đọc](solve.py)
* ![1795740016363](image/write-up/1795740016363.png)
* Lưu ý rằng nội dung của cờ phải là 1 số
* ```
  DH{10112210997116104}
  ```
