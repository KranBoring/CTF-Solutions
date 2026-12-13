# SingleByteXor

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795666179877](image/write-up/1795666179877.png)
* `Mục tiêu`: Giải mã ciphertext

#### 2. Nền tảng cốt lõi

* Biết phép xor là gì?
* Tính chất: $ a \oplus a = 0$

#### 3. Exploit chain

* Bởi vì message đã bị xor với 1 ký tự khóa, nên ta chỉ cần thử mọi loại (256 khóa khác nhau) khóa sao cho đầu của message là format cờ `DH{`là ta giải mã được cờ.
* Script: [Đọc](solve.py)
* ```
  DH{tHe_k1LleR_1s_dReAm}
  ```
