# X-Time Pad

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/29/2026

#### 1. Overview

* ![1795966549938](image/write-up/1795966549938.png)
* `Mục tiêu`: Khai thác Oracle, giải mã ciphertext
* `Lỗ hỗng`: Sử dụng chung 1 key để sinh ra keystream

#### 2. Nền tảng cốt lõi

* Đọc hiểu python tốt
* Xor 2 số giống nhau tự triệt tiêu nhau

#### 3.  Exploit chain

* Mã nguồn server: [Đọc](xtp.py)
* Ta chỉ cần gửi 1 bản mã lên server encryot, khi đó ta nhận được: $pt \oplus key \oplus const$
* Flag của ta đang bị encrypt có dạng: $flag \oplus key$
* Bởi vì $pt, const$ ta biết, ta dễ dàng khôi phục lại flag bằng cách: $flag \oplus key \oplus pt \oplus key \oplus const \oplus const \oplus pt = flag$
* Script: [Đọc](solve.py)
* ```
  DH{94fa53454c853ace51d618f4dbff73971d07d6292e376cdbdcd93a90cbceb0d1}
  ```
