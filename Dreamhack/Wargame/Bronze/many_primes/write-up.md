# many primes

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796343768694](image/write-up/1796343768694.png)
* `Mục tiêu`: Phân tích RSA, giải mã ciphertext.
* `Kỹ thuật`: factor

#### 2. Exploit chain

* Các bạn chỉ cần đưa $N$ lên factordb hoặc dùng hàm factor của sagemath để phân tích $N$ là được
* Sau đó chỉ cần giải mã như RSA thông thường.
* Script: [Đọc](solve.py)
* ```
  DH{607bf0b239c83a8ff069bd619c9b47c69471207e74ca9cf68cef274891f544f9}
  ```
