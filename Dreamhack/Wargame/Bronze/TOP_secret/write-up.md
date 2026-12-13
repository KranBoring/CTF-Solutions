# TOP secret!

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/27/2026

#### 1. Overview

* ![1795774311493](image/write-up/1795774311493.png)
* `Mục tiêu`: Giải mã ciphertext
* `Kỹ thuật`: Khai căn bậc 5 để khôi phục key

#### 2. Exploit chain

* Mã nguồn: [Đọc](prob.py)
* ![1795774366009](image/write-up/1795774366009.png)
* Ta dễ dàng nhận ra $enc2$ rất bé so với $N$, bởi vì $key$ chỉ dài 4 bytes và không được đệm padding
* Ta khai căn bậc 5 trực tiếp enc2 và chuyển sang bytes, là ta thu được $key$, ta chỉ cần viết hàm decrypt cho `Vigenere_Cipher`theo base 256 là xong
* Script: [Đọc](solve.py)
* ```
  DH{2e6763c2c3090fd047c5f5bccb5c00c0f52385517786bbdc6559b158ffde60f7}
  ```
