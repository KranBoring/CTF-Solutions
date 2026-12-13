# Watermelon

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/10/2026

#### 1. Overview

* ![1796880027828](image/write-up/1796880027828.png)
* `Mục tiêu`: Khôi phục flag

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* ![1796880069609](image/write-up/1796880069609.png)
* Như ta có thể thấy, $a = p$, ta dễ dàng phân tích được $N$, việc sau đó chỉ là giải mã ciphertext
* Script: [Đọc](solve.py)
* ```
  DH{Do_Not_Eat_Watermelon_with_Beer_}
  ```
