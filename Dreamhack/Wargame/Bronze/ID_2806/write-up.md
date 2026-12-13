# 이동혁 놀아주기 🌱

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796091544841](image/write-up/1796091544841.png)
* `Mục tiêu`: Giải mã ciphertext

#### 2. Exploit chain

* key được encrypt thông qua 2 số x và y, tuy nhiên, key được encypt thông qua phép nhân và 2 số x,y nguyên tố cùng nhau, ta chỉ cần lấy $\gcd(a, b)$ là ta sẽ thu được key
* Script: [Đọc](solve.py)
* ```
  DH{donghyeok_stole_my_usb}
  ```
