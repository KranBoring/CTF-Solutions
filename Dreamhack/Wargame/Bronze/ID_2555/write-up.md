# 감귤 포장하기

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796087063123](image/write-up/1796087063123.png)
* ![1796087087558](image/write-up/1796087087558.png)
* `Mục tiêu`: Đảo ngược quá trình mã hóa flag

#### 2. Exploit chain

* Ta sẽ đi từ prob3.py
* ![1796087170379](image/write-up/1796087170379.png)
* Ta sẽ translate ciphertext từ MY_TABLE quay về lại STD_TABLE, sau đó, ta decode
* ![1796087207409](image/write-up/1796087207409.png)
* Xor có tính tự triệt tiêu, ta chỉ cần tái sử dụng hàm box là được
* ![1796087235971](image/write-up/1796087235971.png)
* Đây là affine cipher trên 256 phần tử khác nhau - khác so với affine cipher cổ điển chỉ trên 26 ký tự, ta lấy từng bytes - đi 37, sau đó nhân với nghịch đảo 13 trên trường module 256, ta in ra dưới dạng bytes là quá trình đảo ngược thành công.
* Script: [Đọc](sovle.py)
* ```
  B1N4RY{Unp4ck1ng_3_Lay3rs_Succ3ss!}
  ```
