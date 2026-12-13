# ByteCaesar

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795676317403](image/write-up/1795676317403.png)
* `Mục tiêu`: Giải mã ciphertext
* `Kỹ thuật`: Brute force key

#### 2. Exploit chain

* Bản nâng cấp caesar này đã khiến không gian khóa tăng lên 255 khóa khác nhau, bằng cách thử mọi loại khóa, ta dễ dàng tìm lại được message gốc
* Script: [Đọc](solve.py)
* ```
  DH{37bdfc823523deca663c737a6c6e24fc561da4dd515f097cf8a48d417a3fb4ca}
  ```
