# safeprime

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/27/2026

#### 1. Overview

* ![1795768636979](image/write-up/1795768636979.png)
* `Mục tiêu`: Bypass được số nguyên số an toàn
* `Lỗ hỗng`: Hard-coded Credentials

#### 2. Exploit chain

* Mã nguồn: [Đọc](prob.py)
* ![1795768777261](image/write-up/1795768777261.png)
* Hệ thống cố định 2 số nguyên tố $p_1$, $p_2$
* ![1795768802986](image/write-up/1795768802986.png)
* Ta dễ dàng phân tích được thừa số nguyên tố của $N_1$ và $N_2$
* Khi đó, ta chỉ cần giải mã RSA như bình thường
* Script: [Đọc](solve.py)
* ```
  DH{50aca6c6db15b053c23987a46746afff79cd09cbc77e6ce4a645e46b84d76cf2}
  ```
