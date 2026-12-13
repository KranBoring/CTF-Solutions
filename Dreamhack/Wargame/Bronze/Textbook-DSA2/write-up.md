# Textbook-DSA2

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796049167059](image/write-up/1796049167059.png)
* `Mục tiêu`: Giả mạo chữ ký xác thực $r, s$ bằng cách khai thác tính va chạm của quy trình xác thực

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* ![1796049252125](image/write-up/1796049252125.png)![1796049259878](image/write-up/1796049259878.png)
* Mình nhận ra điểm đáng ngờ khi mà $q$ chỉ là 1 số nguyên tố $160$ bit mà không phải 1 con số khác
* $h$ chính là $msg$ nhưng đã chia lấy dư cho $q$
* Trong trường số module $q$, có nhiều giá trị cùng đại diện cho 1 phần tử trong trường, ví dụ như $msg, msg + 2q, ..., msg + kq$, và tương tự với số âm
* Việc số module $q$ chỉ dài $160$ bit - $20$ bytes, mà $token$ lại dài $32$ bytes, nên giả sử ta gửi $msg$, $msg$ sẽ bị chia lấy dư cho module $q$
* Ta chỉ cần chia trước module $q$ cho $msg$ và gửi lên server, lúc này, giá trị $h = token \bmod q$, nhưng đã không bị chặn nữa, và ta thu được cờ.
* Script: [Đọc](solve.py)
* ```
  DH{21cdfa23dd517f5f16c1f27f15d935e8bc73a58fb3d25b15b26069b28c71d3dd}
  ```
