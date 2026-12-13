# Textbook-DH

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795672524208](image/write-up/1795672524208.png)
* `Mục tiêu`: Sử dụng thủ thuật Man in the Middle Attack để tấn công, làm sai lệch khóa để giải mã tin nhắn giữa Alice và Bob

#### 2. Nền tảng cốt lõi

* Bài này nền tảng giao thức là Diffie Hellman, các bạn cần biết qua giao thức này trước khi làm bài này.

#### 3. Exploit chain

* Mã nguồn: [Đọc](challenge.py)
* Ở bối cảnh bài này, ta có thể điều chỉnh tùy ý khóa được gửi đến Alice và Bob, bằng cách thay đổi giá trị khóa còn bằng 1, khóa chung ở cả 2 bên lúc này sẽ là:
* $1^x \bmod p = 1$
* Ta tính được khóa chung của cả Alice và Bob
* Script: [Đọc](solve.py)
* ```
  DH{6625fe941be9a9ad76f0ca7b3250d83d2f8f33ccee8aa5a55a605a3a8e9b7104}
  ```
