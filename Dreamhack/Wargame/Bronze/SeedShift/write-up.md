# SeedShift

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796346232966](image/write-up/1796346232966.png)
* `Mục tiêu`: Giải mã ciphertext được mã hóa bằng Stream custom
* `Kỹ thuật`: Brute force seed

#### 2.Exploit chain

* Bởi vì seed chỉ dài 3 bytes, ciphertext được xor với keystream sinh ra từ seed, ta chỉ cần khôi phục lại seed và xor ciphertext với keystream là được.
* Script: [Đọc](solve.py)
* ```
  DH{Krypt0S33d_C0nqu3r0r}
  ```
