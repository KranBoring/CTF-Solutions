# Common things between us

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796111921436](image/write-up/1796111921436.png)
* `Mục tiêu`: Giải mã ciphertext
* `Kỹ thuật`: Ước chung lớn nhất

#### 2. Exploit chain

* Mã nguồn server: [Đọc](chal.py)
* Server tạo ngẫu nhiên 999 pt khác nhau ngẫu nhiên có độ dài bytes bằng flag, flag bị xor với 999 pt ngẫu nhiên đó
* Server tạo 1000 số $N$ khác nhau chia sẽ chung thừa số nguyên tố, mỗi $N$ có tối đa 4 thừa số nguyên tố
* Với mỗi pt (bao gồm cả flag), bị mã hóa RSA
* Bởi vì các $N$ chia sẻ thừa số nguyên tố với nhau, ta quét cạn tất cả $N$ và phân tích trọn vẹn tất cả 1000 $N$, ta giải mã RSA từng phần tử pt, sau đó, xor dồn 999 pt đầu và xor với ciphertext cuối cùng để thu được flag
* Script: [Đọc](solve.py)
* ```
  DH{36e999d28e15c1a508f6d28fe3574cc5cc5b87c934411e844b172ce8494ef2d3}
  ```
