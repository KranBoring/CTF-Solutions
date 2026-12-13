# Nando in the Middle

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/2/2026

#### 1. Overview

* ![1796178073201](image/write-up/1796178073201.png)
* `Mục tiêu`: Tấn công man in the middle để đọc flag
* `Lỗ hỗng`: Kiểm tra điều kiện inturrupt không chặt
* `Kỹ thuật`: Đồng dư

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* ![1796178164197](image/write-up/1796178164197.png)
* Ở bài này, ta đã bị chặn các số $k$ có bậc $0, 1, 2$ trên trường hữu hạn modulus $p$ (như là $k = 0, 1 , p - 1$)
* ![1796178238395](image/write-up/1796178238395.png)
* Sau khi ta interrupt, số $k$ ta gửi đi sẽ được kiểm tra với $g$ của Alice và Bob, nếu bằng $2$ thì chặn ngay vì nếu gửi $k = 2$ thì khóa công khai = khóa bí mật. Tuy nhiên, phép bằng chưa bao giờ là phép kiểm tra đủ chắc chắn và an toàn, nhất là các số , mật mã tính trên trường hữu hạn. Khi lúc này đây, ta chỉ cần gửi $p + 2$, ta sẽ vượt qua được lớp kiểm tra và cho phép 2 bên tính toán khóa bí mật chung = khóa công khai của tương ứng Alice và Bob
* Script: [Đọc](solve.py)
* ```
  DH{6e3b74f89d47e4884fef570b324441c75f4ae4090a0709b880200fa43a4ed299}
  ```
