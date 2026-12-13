# STREAMer-Prototype

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 11/27/2026

#### 1. Overview

* ![1795764467590](image/write-up/1795764467590.png)
* `Mục tiêu`: Giải mã ciphertext
* `Lỗ hỗng`: Không gian khóa bé

#### 2. Exploit chain

* Mã nguồn mã hóa cờ: [Đọc](prob.py)
* Mã nguồn lớp STREAM: [Đọc](cipher.py)
* Khi đọc method encrypt và decrypt của lớp STREAM, ta nhận thấy rằng decrypt hay encrypt để là cùng 1 phép xor
* Vậy để giải mã, ta chỉ cần tìm seed đúng để sinh ra keystream xor với ciphertext để khôi phục lại cờ
* ![1795764623063](image/write-up/1795764623063.png)
* seed là 1 số ngẫu nhiên dài 16 bits - max là $2^{16}$
* Ta chỉ cần thử mọi seed cho đến khi plaintext có đầu là format cờ là ta thu được cờ
* Script: [Đọc](solve.py)
* ```
  DH{a2e8d10e942df6ca8851ef12b8b8377d44e8451983958dceaed65adcfb6769ab}
  ```
