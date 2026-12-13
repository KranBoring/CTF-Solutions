# LRT-I

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 12/10/2026

#### 1. Overview

* ![1796899476165](image/write-up/1796899476165.png)
* Bài này có cách giải unintended solve :v
* `Mục tiêu`: Khôi phục secret và giải mã ciphertext

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Như ta có thể thấy =))))
* ![1796899533694](image/write-up/1796899533694.png)
* Ta có ngay secret mà không cần phải làm gì hết, cờ được mã hóa bằng phép xor, ta chỉ cần xor ciphertext với secret là thu được cờ
* Nếu giải theo cách chính thống
* ![1796899592650](image/write-up/1796899592650.png)
* secret được chia dư với từng phần tử trong moduli, ta khôi phục secret  bằng cách giải hệ bằng crt :v
* Script: [Đọc](solve.py)
* ```
  DH{pr1de_0f_daeje0n_un1vers1ty_lee_d0nghye0k}
  ```
