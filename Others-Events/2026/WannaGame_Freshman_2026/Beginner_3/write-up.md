# Beginner 3 - Author: `R1muru`

#### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797161231036](image/write-up/1797161231036.png)
* Bài này là bài thứ 3 mình giải trong giải, bài này thì được bạn khác first solve trước mình :((((, bài này mình mất khoảng 2 phút sau bài beginner 2 để giải xong :v
* `Mục tiêu`: Giải mã 2 lớp RSA
* `Lỗ hỗng`: 2 modulus $N_1$ và $N_2$ chia sẽ với nhau chung 1 thừa số nguyên tố
* `Kỹ thuật`: Tìm ước chung giữa $N_1$ và $N_2$

#### 2. Exploit chain

* Quy trình sẽ là như sau:

  * Tìm ước chung lớn nhất của $N_1$ và $N_2$ rút ra được $p$
  * Tính $r$ và $q$
  * Giải mã RSA đúng thứ tự lần lượt 2 lần và ta thu được cờ
* Script tool cá nhân: [Đọc](Solve-personal.py)
* Script bình thường: [Đọc](solve.py)
* ```
  W1{ch1ck3n_1s_d3lici0us_f8u34y7}
  ```

#### 3. Bối cảnh giải

* Errm, nó chỉ là giải mã RSA thôi mà nhỉ (")>
