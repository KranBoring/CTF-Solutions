# Insecure Seed

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796002374287](image/write-up/1796002374287.png)
* `Mục tiêu`: Khôi phục $a$ để bypass server
* `Lỗ hỗng`: Không gian $a$ nhỏ

#### 2. Exploit chain

* Mã nguồn server: [Đọc](seed.py)
* ![1796002438383](image/write-up/1796002438383.png)
* Khi khai báo 1 đối tượng seed, $a$ là 1 bytes ngẫu nhiên
* Để lấy được cờ, thì ta cần nhập lên server 1 đoạn key sao cho seed của server xor với $a$ bằng key của mình
* Bởi vì $a$ chỉ cỡ 256 giá trị bytes khác nhau, ta chỉ cần thử từng bytes cho đến khi in ra cờ là được
* Script: [Đọc](solve.py)
* ```
  DH{th3s_1s_insecure_seed!!}
  ```
