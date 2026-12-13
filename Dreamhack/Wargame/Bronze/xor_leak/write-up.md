# xor_leak

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 12/9/2026

#### 1. Overview

* ![1796823867640](image/write-up/1796823867640.png)
* `Mục tiêu`: Giải mã ciphertext

#### 2. Exploit chain

* Flag được mã hóa bằng Repeated key xor, với $key = b'leak'$, ta chỉ cần xor với key là giải mã được cờ.
* Script: [Đọc](solve.py)
* ```
  LR{x0r_k3y_c4n_b3_r3c0v3r3d}
  ```
