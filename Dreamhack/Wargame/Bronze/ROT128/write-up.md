# ROT128

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795661000534](image/write-up/1795661000534.png)
* `Mục tiêu`: Giải mã ciphertext

#### 2. Nền tảng cốt lõi

* Các bạn càn biết chữ ký của header của png.
* ![1795661080586](image/write-up/1795661080586.png)
* Hiểu được thuật toán mã hóa và viết hàm đảo ngược

#### 3. Ý tưởng khai thác

* Mã nguồn server: [Đọc](rot128.py)
* Server lấy từng bytes của bức ảnh `flag.png`, sau đó dịch chuyển đi 128 đơn vị và lấy module 256, ta chỉ cần trích từng bytes của `encfile`, sau đó di chuyển ngược lại 128 đơn vị module 256 là được :v

#### 4. Exploit chain

* Ta đảo ngược quá trình rot 128, sau đó, ta dán vào file flag.png để tạo ra hình ảnh và nhận được cờ
* Script: [Đọc](solve.py)
* ![1795660914961](image/write-up/1795660914961.png)
* PNG: [Xem](flag.png)
* ```
  DH{y0u_So1ved_basic_cryp7o_How_wa5_1t?}
  ```
