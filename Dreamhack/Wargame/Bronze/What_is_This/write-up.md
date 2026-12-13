# What is This???

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795763473551](image/write-up/1795763473551.png)
* `Mục tiêu`: Giải mã file bất thường

#### 2. Nền tảng cốt lõi

* Tập các ký tự của base64 bao gồm 26 ký tự thường và 26 ký tự hoa và 10 ký tự số và thêm 2 dấu `+/`

#### 3. Exploit chain

* Khi đọc sơ bộ qua file, ta nhận ra ngay là các ký tự đều nằm trong bảng base64, ta decode baseq64 nhiều lần cho đến khi nhận được cờ
* Script: [Đọc](solve.py)
* ```
  DH{hellobase64}
  ```
