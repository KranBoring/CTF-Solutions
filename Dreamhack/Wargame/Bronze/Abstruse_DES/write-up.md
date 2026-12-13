# Abstruse DES

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796052047295](image/write-up/1796052047295.png)
* `Mục tiêu`: Khai thác lỗi giao thức mã hóa DES
* `Lỗ hỗng`: DES sinh key schedule bỏ qua bit cuối cùng của mỗi bytes khóa

#### 2. Nền tảng cốt lõi

* Các bạn cần biết những điểm yếu chết người của DES, khiến nó bị loại bỏ khỏi giao thức mật mã hiện đại và thay thế bằng AES

#### 3. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* ![1796052243642](image/write-up/1796052243642.png)
* Trước hết, ta sẽ thu thập encrypt của flag.
* Phân tích mã nguồn đoạn decrypt message của server cho thấy, mỗi bytes của khóa sẽ được xor với 1 số nguyên sau cho lớn hơn 0 và bé hơn 256
* Bởi vì key DES sẽ không thay đổi nếu bị lật bit cuối cùng của mỗi bytes (có nghĩa là các bytes khóa xor với 1 sẽ sinh ra key schedule không khác gì với key ban đầu)
* Quy trình:
  * ![1796052419724](image/write-up/1796052419724.png)
  * ![1796052430923](image/write-up/1796052430923.png)
* Ta copy đoạn encrypted message lên cyberchef để giải mã hex
* ![1796052487047](image/write-up/1796052487047.png)
* ```
  DH{bc3d558b6174e7d1:xCDiKFKl9qhpqO88C/kWBQ==}
  ```
