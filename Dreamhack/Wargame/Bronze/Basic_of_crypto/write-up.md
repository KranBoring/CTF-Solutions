# Basic of crypto

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796116924248](image/write-up/1796116924248.png)
* `Mục tiêu`: Phá mã custom cipher và giải mã ciphertext
* `Kỹ thuật`: Brute force

#### 2. Exploit chain

* Mã nguồn server: [Đọc](chall.py)
* Ta cần chọn một list $H$ và list $M$ phù hợp để giải mã ciphertext, bởi vì ta đã biết format của cờ, nên ta có thể cố định 4 phần tử trong $M$ và 2 phần tử trong $H$
* Ta còn 4 phần tử $M$ thứ tự chưa biết và 6 phần tử $H$ chưa biết, ta brute force số cách chọn ra list $M$ và list $H$ - $4! \cdot 6! = 17,280$ cách chọn
* Nếu flag thỏa mãn các điều kiện sau:
* ![1796117218281](image/write-up/1796117218281.png)
* Thì ta chọn list $M$ và list $H$ đó để giải mã ciphertext
* Script: [Đọc](solve.py)
* ```
  DH{Bruteforcing_is_the_fundamental_of_cracking_the_cryptography}
  ```
