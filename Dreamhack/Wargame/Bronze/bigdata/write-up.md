# bigdata

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796350237717](image/write-up/1796350237717.png)
* Bài này rất là dễ, tuy nhiên, điều khiến bài này ở Bronze 1 không phải độ khó bài này mà là độ khó tối ưu bằng thông, tốc độ gửi qua socket.
* `Mục tiêu`: Khôi phục key, giải mã ciphertext
* `Kỹ thuật`: Tối ưu socket, TCP pipelining

#### 2. Exploit chain

* Mã nguồn server: [Đọc](bigdata.py)
* Bài này đơn giản là ta thu thập $1000000$ số trong data của server để khôi phục lại key để giải mã ciphertext
* Tuy nhiên, nếu như ta gửi nhận giải 1 cách tuần tự, thì ta sẽ giải mất rất lâu.
* ![1796350401942](image/write-up/1796350401942.png)
* First blood của bài này mất tận 21 tiếng đồng hồ
* Thay vào đó, ta chia nhỏ $1000000$ thành $10$ khoảng, mỗi khoảng, ta ghép tất cả các dòng $idx + {\n}$ với nhau và gửi đi ngay trong 1 lần gửi duy nhất, khi ấy, ta chỉ cần đọc dữ liệu server gửi về liên tục mà không bị ngắt.
* Script: [Đọc](solve.py)
* ```
  DH{You can send multiple lines in one payload! I recently learned that haha.}
  ```
* Các bạn có thể thử làm qua các bài Oracle Padding Attack trên Cryptohack và tối ưu nó bằng TCP pipelining để hiểu hơn cách tối ưu này.
