# likeb64

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795675665232](image/write-up/1795675665232.png)
* `Mục tiêu`: Dựa vào hint để xác định loại thuật toán mã hóa, giải mã ciphertext

#### 2. Nền tảng cốt lõi

* Base32 gồm các ký tự: `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef`

#### 3. Exploit chain

* Cơ bản, ciphertext chỉ bị mã hóa base32 tự chế, ta thay các ký tự thuộc `abcdef`thành `234567`, sau đó dùng b32decode là được
* Script: [Đọc](solve.py)
* ```
  DH{a9a8a8fc724c76b1916bfe64e63b8d024a94c05cc196a60e473ddfba855c90f2}
  ```
