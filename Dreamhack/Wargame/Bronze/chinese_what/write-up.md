# chinese what?

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795706803628](image/write-up/1795706803628.png)
* `Mục tiêu`: Khôi phục flag gốc thông qua các phương trình đồng dư
* `Kỹ thuật`: Tìm nghiệm chung bằng crt

#### 2. Nền tảng cốt lõi

* Các bạn cần hiểu và biết cách vận dụng crt trong lý thuyết số, crypto: [Đọc](https://wiki.vnoi.info/algo/math/crt)

#### 3. Exploit chain

* Ta chỉ cần tìm $flag \equiv c \pmod {p1p2p3}$ bằng crt là được
* Script: [Đọc](solve.py)
* ```
  DH{Th3_Ch1n35e_r3m4iNd3r_tHe0r3m_w4s_qu1T3_345y_r1ght??_:)}
  ```
