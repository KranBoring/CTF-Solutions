# No shift please!

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/27/2026

#### 1. Overview

* ![1795767442310](image/write-up/1795767442310.png)
* `Mục tiêu`: Khai thác lỗ hỗng AES mất bước Shiftrows
* `Lỗ hỗng`: Mất tính khuếch tán của 1 khối, các bytes chỉ tương tác với nhau qua cột

#### 2. Nền tảng cốt lõi

* Trong AES, có 4 bước mã hóa sau:
  * Add round key: Xor key được mở rộng với ciphertext, tạo tính bí mật gắn trực tiếp với khóa master
  * Shiftrows: Dịch chuyển cuốn chiếu hàng thứ i sang i ô, tạo tính khuếch tán theo hàng ngang
  * Mixcolumn: Trộn các bytes ở cùng cột, tạo tính khuếch tán theo hàng dọc
  * Sub bytes: Thay thế bytes, tạo tính phi tuyến tính
* Khi mất bước shiftrows, các bytes chỉ bị trọn nhau ở bước mixcolumn, làm cho bản mã sau khi sinh ra không được trộn cả 16 bytes mà chỉ trộn mỗi 4 bytes.

#### 3. Exploit chain

* Mã nguồn server: [Đọc](chall.py)
* Ta được cung cấp 1 oracle cho phép giải mã và mã hóa các bytes ta gửi lên và chặn giải mã secret
* Bởi vì AES bị lỗi nên các bytes theo hàng dọc chỉ khuyếch tán cho nhau, ta tách bản mã ra làm 2 phần , add thêm vài bytes 0 để đủ độ dài 16 bytes, sau đó ta gửi lên server để giải mã, cuối cung là tách các bản rõ và thu lại secret, gửi lên server để nhận cờ.
* Script: [Đọc](solve.py)
* ```
  DH{This_is_actually_pretty_safe_for_a_4btye_cipher.._But_unsafe_ofc}
  ```
* Như nội dung của flag đã nói lên tất cả =))), mỗi 4 bytes thì được bảo vệ, nhưng cả khối thì không
