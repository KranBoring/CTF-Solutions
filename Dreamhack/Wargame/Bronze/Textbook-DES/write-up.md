# Textbook-DES

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796025045932](image/write-up/1796025045932.png)
* `Mục tiêu`: Giải mã ciphertext
* `Lỗ hỗng`: Cho máy khách tùy ý tùy chỉnh chế độ mã hóa Triple Des (trừ chế độ DED)

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Flag được mã hóa bằng Triple Des truyền thống với 2 key, và lần lượt mã hóa EDE.
* Ở phần encrypt message, ta có quyền chọn thứ tự chế độ, chỉ có chế độ giải mã DED là bị chặn
* Ta sẽ lần lượt encrypt ciphertext theo thứ tự mode `DEE, DEE, DDD`.
* Quá trình flag biến đổi sẽ như sau:

  * Ban đầu: $E_{k1}(D_{k2}(E_{k1}(flag)))$
  * Encrypt lần 1: $E_{k1}(E_{k2}(D_{k1}(E_{k1}(D_{k2}(E_{k1}(flag)))))) = E_{k1}(E_{k1}(flag))$
  * Encrypt lần 2: $E_{k1}(E_{k2}(D_{k1}(E_{k1}(E_{k1}(flag))))) = E_{k1}(E_{k2}(E_{k1}(flag)))$
  * Encrypt lần 3: $D_{k1}(D_{k2}(D_{k1}(E_{k1}(E_{k2}(E_{k1}(flag)))))) = flag$
* Và ta giải mã được ciphertext mà không cần sử dụng chế độ DED
* Script: [Đọc](solve.py)
* ```
  DH{a9988f8eb8eb3e3a92656ca77738cf4ed1ac38bc04757b00071ac804342a27b8}
  ```
