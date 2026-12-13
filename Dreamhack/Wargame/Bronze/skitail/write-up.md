# skitail

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 12/10/2026

#### 1. Overview

* ![1796893458354](image/write-up/1796893458354.png)
* Đây là 1 bài khá là hay :v
* `Mục tiêu`: Giải mã ciphertext

#### 2. Exploit chain

* ![1796897423971](image/write-up/1796897423971.png)
* ![1796897431545](image/write-up/1796897431545.png)
* Ta tưởng tượng rằng các ký tự được viết tuần tự lên từng mặt, sau đó đọc hết tất cả ký tự ở 1 mặt ghép lại vào các mặt còn lại, ta sẽ thu được cờ.
* 1 cách giải thích dễ hiểu hơn để viết code, là ta `phân phát`chuỗi trong ảnh thành 6 chuỗi, sau đó ghép các chuỗi lại với nhau là ta thu được cờ.
* Script: [Đọc](solve.py)
* ```
  dh{the_scytale_cipher_is_spaartaa!!}
  ```
