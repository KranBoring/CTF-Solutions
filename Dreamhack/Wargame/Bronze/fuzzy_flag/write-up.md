# fuzzy flag

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796022986085](image/write-up/1796022986085.png)
* `Mục tiêu`: Khử nhiễu để lấy được flag

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Mỗi ký tự trong flag sẽ bị dịch chuyển ngẫu nhiên 0-51 ký tự trong bản mã ASCII
* Xác suất để randbelow = 0 khoảng 2%, ta lặp lại kết nối server nhiều lần (Khoảng 300 lần), mỗi lần, ở mỗi vị trí sẽ lưu kết quả thấp nhấp sau mỗi lần reconect
* Script: [Đọc](solve.py)
* Ở đây mình chạy 350 lần cho chắc, trừ hao những lần connect thất bại
* ![1796023161162](image/write-up/1796023161162.png)
* tie đổi thành the, ta thu được cờ
* ```
  YISF{my_two_s0luti0ns:_0ne_where_tie_average_0f_rand0m_numbers_remains_constant,_and_an0ther_where_the_upper_and_1ower_bounds_of_random_numbers_remain_c0nstant.What_method_d1d_you_use?}
  ```
