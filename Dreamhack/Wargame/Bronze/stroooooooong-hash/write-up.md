# stroooooooong-hash

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796058091108](image/write-up/1796058091108.png)
* `Mục tiêu`: Nhập đúng liên tiếp 100 mật khẩu liên tiếp khi hash bằng với hash của mật khẩu mẫu server
* `Lỗ hỗng`: Meet in the middle, hash collision

#### 2. Nền tảng cốt lõi

* Các bạn cần hiểu phương pháp brute force meet in the middle để giảm không gian tìm kiếm
* Có nhiều dữ liệu khác nhau sau khi băm tạo ra cùng 1 mã băm gọi là hiện tượng hash collision

#### 3. Exploit chain

* Mã nguồn server: [Đọc](deploy/prob.py)
* ![1796058305986](image/write-up/1796058305986.png)
* Server dùng 1 hàm băm tự chế.
* Soi xét kỹ ta thấy rằng, tính từ vòng  for thứ 2, mẫu dữ liệu trước 2 bytes đầu tiên của hashed_msg bị cắt đi, làm cho đầu vào tính từ vòng for thứ 2 chỉ có 2 bytes ý nghĩa đầu của hashed_msg ở vòng for đầu tiên
* Ta chọn vòng for thứ 2 để thực hiện meet in the middle để giảm không gian tìm kiếm.
* Quy trình:
  * Bước đầu tiên, ta sẽ brute force 2 bytes ($2^{16}$ giá trị khác nhau), tìm ra 2 bytes sau khi sử lý hoàn loạt hàm băm sẽ tạo ra hàm băm giống với server
  * Bước 2, ta sẽ brute force mọi bytes, cho đến khi xuất hiện 1 mẫu bytes mà được padding, encrypt AES ECB nhiều lần có đầu ra 2 bytes đầu tiên của dãy là 2 bytes ta tính ở bước 1
  * Ta thu được password ở stage hiện tại
  * Lặp lại 100 lần là ta thu được cờ
* Script: [Đọc
  ](solve.py)
* ![1796058589727](image/write-up/1796058589727.png)
* ```
  DH{d56909ccde407939125c943488ea1b03aac5817befba95bb96930e2acf638c99}
  ```
