# baby LCG

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/3/2026

#### 1. Overview

* ![1796301351060](image/write-up/1796301351060.png)
* `Mục tiêu`: Đoán 4 số ngẫu nhiên tiếp theo để lấy được flag
* `Kỹ thuật`: Đại số tuyến tính, khôi phục các thông số LCG để sinh ra các số ngẫu nhiên tiếp theo.

#### 2. Exploit chain

* Ta có 4 số sau:

$$
x_1 = ax_0 + b \bmod m \\\\
x_2 = ax_1 + b \bmod m \\\\
x_3 = ax_2 + b \bmod m \\\\
x_4 = ax_3 + b \bmod m \\\\
$$

* Khi đó, ta khôi phục lại $a = (x_3 - x_2) \cdot (x_2 - x_1)^{-1} \bmod m$ và $b = x_2 - ax_1 \bmod m$, ta nhập $seed = x_4$ vào class LCG và $a,b$ vừa tính được để dự đoán tiếp 4 số tiếp theo.
* Script: [Đọc](solve.py)
* ```
  DH{easy_peasy_lcg:eA7ydpIl6+CYOFSSYYk8WA==}
  ```
