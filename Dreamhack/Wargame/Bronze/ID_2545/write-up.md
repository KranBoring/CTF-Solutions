# 이세계에 도착했는데 나는 또 초등학교 수학 문제를 풀어야 한다고?! (아니, 무리무리!!)

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796392672540](image/write-up/1796392672540.png)
* ```
  Lớp của Danbi sắp có một chuyến đi thực tế đến một trang trại địa phương, và cả lớp quyết định mang theo táo cùng quýt để làm đồ ăn nhẹ.
  Số táo và quýt mà các học sinh mang đến được chia vào hai thùng, A và B, với các thông tin cụ thể như sau:

  - Tỉ lệ giữa số táo và số quýt trong thùng A là 2 : 3.
  - Tỉ lệ giữa số táo và số quýt trong thùng B là 4 : 7.

  Sau khi kiểm đếm số trái cây trong cả hai thùng, giáo viên nhận xét:

  “Tổng số quýt trong cả hai thùng nhiều hơn tổng số táo là 107 quả.
  Ngoài ra, tỉ lệ giữa tổng số trái cây trong thùng A và tổng số trái cây trong thùng B là 5 : 32.
  À, vì thầy đã sắp xếp lại các loại trái cây trong thùng vài lần nên các ghi chép có thể hơi phức tạp một chút.
  Danbi, em thử xem kỹ lại tệp `fruit_log.txt` mà em đã tổng hợp xem sao?”

  Danbi đã tập hợp các ghi chép về số trái cây trong các thùng—theo thông tin từ giáo viên—vào một tệp có tên là `fruit_log.txt`.
  ```
* Mình không biết mục đích của đề bài là gì khi mà giải mã không hề liên quan gì đến số táo quýt trong đề.
* `Mục tiêu`: Giải mã ciphertext

#### 2. Exploit chain

* Fruit log: [Đọc](fruit_log.txt)
* Ta copy shipping_code lên cyberchef để giải mã.
* ![1796392869232](image/write-up/1796392869232.png)
* Chuyển đổi kết quả output sang bytes, sau đó xor từng bytes với $107$ là được =))))))))))))))))))))))))
* Script: [Đọc](solve.py)
* ```
  B1N4RY{t4ng3r1n3_enc0d1ng_m4dness}
  ```
* Nếu các bạn có giải hệ phương trình tìm số quả quýt và táo thì hộp A có 22 quả táo và 33 quả quýt, hộp B có 128 quả táo và 224 quả quýt
