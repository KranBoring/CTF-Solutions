# Affe!n

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795707950556](image/write-up/1795707950556.png)
* Đây là bài nối tiếp từ ByteCaesar
* `Mục tiêu`: Giải mã ciphertext
* `Kỹ thuật`: Brute force key

#### 2. Nền tảng cốt lõi

* Các bạn cần biết Affine cipher là gì: [Đọc](https://en.wikipedia.org/wiki/Affine_cipher)

#### 3. Exploit chain

* Ta chỉ cần thử mọi cặp khóa và thử giải mã ciphertext
* Nếu có format cờ trong ciphertext và tất cả các ký tự đều in được (0x20 <= char <= 0x7e) thì đó là cặp key đúng để giải mã ciphertext
* Ta lọc dữ liệu và lấy cờ
* Script: [Đọc](solve.py)
* Mình đang tập sử dụng các thư viện trong python để rút ngắn code nên đọc sẽ hơi khó =))))
* ```
  DH{3fcd60d46ff03b6fcd3a6d4c71805b131f8f48af5ffdf4fb4b9ab7cf5a09a4ef}
  ```
