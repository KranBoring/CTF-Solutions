# [LINE CTF 2021] babycrypto1

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/30/2026

#### 1. Overview

* `Mục tiêu`: Khai thác Oracle để tạo payload vượt qua server
* `Lỗ hỗng`: AES CBC không có tính xác thực và toàn vẹn, server cho phép encrypt bằng IV của mình trước khi bước vào Oracle

#### 2. Nền tảng cốt lõi

* Các bạn cần hiểu được cách vận hành của AES CBC

#### 3. Exploit chain

* Mục tiêu của ta để vượt qua server là phải giả mạo được token + command[1], server cho ta encrypt của token + command[0], bằng cách gửi 16 bytes block kế cuối của khối server cho lên server làm IV và gửi đoạn block cần làm giả là command[1], ta sẽ thu được $C'_k = E_K(\text{pad}(\text{command}[1]) \oplus C_{k-1})$
* ![Symmetric ciphers - Mật mã đối xứng AES (phần 8)](https://images.viblo.asia/1ff3902c-a9c5-421c-b201-05a786a20efe.png)
* Ta chỉ cần cắt 16 bytes cuối chứa command[0] và thay thế bằng ciphertext $C'_{k}$ , server sẽ decrypt ra token + command[1] và ta thu được cờ
* Script: [Đọc ](solve.py)
* ```
  DH{8a380d0456c0e6c160403c48f6a7fbbb7a37e09b}
  ```
