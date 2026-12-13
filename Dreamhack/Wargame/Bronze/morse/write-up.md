# morse?

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/10/2026

#### 1. Overview

* ![1796865062795](image/write-up/1796865062795.png)
* `Mục tiêu`: Giải mã morse.txt

#### 2. Exploit chain

* ![1796865103298](image/write-up/1796865103298.png)
* Ta nhận thấy rằng có nhiêu dấu cách và dấu tab được lưu trên mỗi hàng của file, ta chỉ cần translate các dấu cách thành `.` và dấu tab thành `-`và đưa lên morse code giải mã là được.
* Kết quả trả về là 1 chuỗi hex, ta đưa lên cyberchef giải mã.
* ![1796865253173](image/write-up/1796865253173.png)
* ```
  dh{this_is_empty_but_full}
  ```
