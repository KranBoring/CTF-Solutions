# same_nonce_1

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796395927154](image/write-up/1796395927154.png)
* `Mục tiêu`: Giải mã ciphertext
* `Lỗ hỗng`: mã hóa stream cipher trùng nonce
* `Kỹ thuật`: Many-Time Pad Attack

#### 2. Exploit chain

* Mã nguồn server: [Đọc](solve.py)
* Bởi vì nonce được cố định, nên dòng keystream sinh ra giống nhau trong mọi trường hợp.
* Ta gửi 1 bản rõ toàn các bytes 0, khi đó keystream xor với bytes 0 bằng chính keystream, ta xor keystream với ciphertext để thu được cờ.
* Script: [Đọc](solve.py)
* ```
  scpCTF{5e9f0fc6422fb589154a7827204c5720c61347e629df}
  ```
