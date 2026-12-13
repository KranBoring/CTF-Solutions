# bitcoin-master

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796006920119](image/write-up/1796006920119.png)
* `Mục tiêu`: Tìm hash lá ẩn để merkle lại ra giống merkle hash của server

#### 2. Nền tảng cốt lõi

* Các bạn cần phải dựng được hàm`calculate_merkle_root`
* Link tham khảo: [Đọc](https://www.investopedia.com/terms/m/merkle-tree.asp)

#### 3. Exploit chain

* ![1796007052377](image/write-up/1796007052377.png)
* Ở phần sinh ra các hash lá, bytes được lấy ngẫu nhiên, tuy nhiên, mỗi bytes được đưa vào hàm hash chỉ có độ dài là 2 bytes, ta chỉ cần thử tất cả các trường hợp bytes ($2^{16}$ bytes khác nhau) và kiểm tra hash, nếu merkle hash với bytes đó bằng với merkle hash của server thì ta đã khôi phục thành công đoạn hash ẩn
* Script: [Đọc](solve.py)
* ```
  DH{c5e7d9a9e6a9f5900ca6c07bb557740c23b50152}
  ```
