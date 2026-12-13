# darimchal_001

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795704536646](image/write-up/1795704536646.png)
* `Mục tiêu`: Reverse mã nguồn C, tìm ra password

#### 2. Nền tảng cốt lõi

* Đọc hiểu cơ bản cấu trúc, syntax của ngôn ngữ C

#### 3. Exploit chain

* Mã nguồn: [Đọc](chall1.c)
* Sự thật là mình ko thể hiểu được mã nguồn này nên đã nhờ gemini tóm tắt giùm =))), thì ta cần nhập 1 chuỗi args sao cho khi xor với `Key` sẽ sinh ra chuỗi bằng với Joker
* Ta chỉ cần lấy Key xor với Joker là ra được password
* Bài này không có form cờ và form cờ bị lỗi khi cờ được chấp nhận trên server không có dâu `_`
* Script: [Đọc](solve.py)
* ```
  pa55uc0
  ```
