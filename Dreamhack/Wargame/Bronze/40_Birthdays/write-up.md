# 40 Birthdays

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/27/2026

#### 1. Overview

* ![1795773287043](image/write-up/1795773287043.png)
* Đây là bài đầu tiên mình sử dụng nghịch lý ngày sinh nhật trong CTF
* `Mục tiêu`: Tìm 2 msg cho ra cùng 1 hash sha256 từ index 12-17

#### 2. Exploit chain

* Ta lưu các giá trị hash vào 1 dict gọi là hash_table
* Sau mỗi lần hash msg, ta xem thử key hash có nằm trong dict hay không.
* Ta sẽ tìm được 1 colision đầu tiên sau cỡ $2^{20}$ bước
* Script: [Đọc](solve.py)
* ![1795773465322](image/write-up/1795773465322.png)
* Ta netcat đến server:
* ![1795773477858](image/write-up/1795773477858.png)
* ```
  DH{4f5abd8e1667959edf3e143e38c10beda47bc262198ea2e3ffce2c637d708843}
  ```
