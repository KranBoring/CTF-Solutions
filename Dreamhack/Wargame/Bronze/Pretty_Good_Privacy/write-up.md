# Pretty Good Privacy

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796093922390](image/write-up/1796093922390.png)
* `Mục tiêu`: Phân tích thừa số nguyên tố $N$ khi 2 số nguyên tố là 2 số nguyên tố liên tiếp
* `Kỹ thuật`: Fermat's attack

#### 2. Nền tảng cốt lõi

* Các bạn cần biết fermat_attack là gì: [Đọc](<https://viblo.asia/p/mat-ma-rsa-phan-4-r1QLx6EO4Aw#:~:text=challenge%20Square%20Eyes-,4.%20Fermat%20attack,-Trong%20tr%C6%B0%E1%BB%9Dng%20h%E1%BB%A3p>)
* RFC 4880: [Đọc](https://www.rfc-editor.org/info/rfc4880/#section-9.1)

#### 3. Exploit chain

* Ta trích xuất thông tin của enc.asc và pub.asc
* ```Shell
  gpg --list-packets --verbose enc.asc
  gpg --list-packets --verbose pub.asc
  ```
* Ta lấy các thông tin như $N = pkey[0]$ và $e = pkey[1]$, sau đó, thực hiện fermat attack trên $N$ để thu được các thừa số nguyên tố
* Ta giải mã ciphertext và thu được key
* ![1796094360567](image/write-up/1796094360567.png)
* Key bắt đầu từ sau bytes \x00, ta tách ra và lấy thông key bao gồm:
* ![1796094391731](image/write-up/1796094391731.png)
* Khi đó
* ```
  gpg --override-session-key "9:D589F45347A0134971A3B6371E29EDC735661DEC35ECD612D358355F3F84F0EE" --decrypt enc.asc
  ```
* ![1796094441710](image/write-up/1796094441710.png)
* ```
  acsc{RSA is fine, unless you implement it badly}
  ```
