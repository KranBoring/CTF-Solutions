# Almost Random

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/10/2026

#### 1. Overview

* ![1796903282276](image/write-up/1796903282276.png)
* `Mục tiêu`: Đoán số tiếp theo của rng random python

#### 2. Exploit chain

* Hàm random trong python sử dụng `mt19937`, ta có thể dự đoán số tiếp theo nếu như biết được 624 số ngẫu nhiên 32 bit được sinh ra liên tiếp
* Ta chỉ cần gửi payload lên server, thu thập 624 mẫu, rồi tạo ra `rng`để sinh ra số tiếp theo và đoán được số tiếp theo của server.
* Các bạn có thể dùng đoạn crack seed để giải bài này. [Xem](https://github.com/anneouyang/MT19937/blob/master/code/clone_mt19937.py)
* Script: [Đọc](solve.py)
* ```
  DH{822387abb9c4fe333a4c176864370292981622356102e0aed81f004143b2a250}
  ```
