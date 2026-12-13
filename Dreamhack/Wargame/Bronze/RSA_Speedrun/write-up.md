# RSA Speedrun

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796346969592](image/write-up/1796346969592.png)
* `Mục tiêu`: Hoàn thành thử thách factor $N$ 10 lần liên tiếp để lấy được cờ

#### 2. Exploit chain

* Mã nguồn thử thách: [Đọc](prob.py)
* Các số cấu tạo $N$ rất bé, ta có thể sử dụng trực tiếp factor của sagemath rất là nhanh để giải lần lượt các số $N$
* Sau khi phân tích thành công $N$, giải mã RSA rồi gửi $m$ đi dưới dạng số nguyên và tiếp tục cho đến khi in ra cờ (có 10 lần thử thách)
* Script: [Đọc](sovle.py)
* ```
  DH{FactorDB_is_useful_for_small_RSA_keys!}
  ```
