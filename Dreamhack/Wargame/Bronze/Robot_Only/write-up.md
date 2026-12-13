# Robot Only

#### Dreamhack - Cryptography - Difficulty: Bronze 4 - Ngày viết: 11/26/2026

#### 1. Overview

* ![1795687686060](image/write-up/1795687686060.png)
* Đây là 1 bài cơ bản về crack hàm random trong python
* `Mục tiêu`: Khôi phục lại trạng thái của hàm random của server, đánh bạc thằng 100% và đủ tiền lấy cờ (")>

#### 2. Nền tảng cốt lõi

* Các bạn cần biết cách mà hàm random sinh ra số và cách clone chúng. [Đọc](https://github.com/anneouyang/MT19937#part-iii-clone-an-mt19937-rng-from-its-output)

#### 3. Exploit chain

* Mã nguồn sòng bạc =))) : [Đọc](robot_only.py)
* Để lấy được cờ, ta cần đánh bạc thắng và có số dư `10,000,000,000$`để mua cờ
* Để có số dư `10,000,000,000$`, ở mỗi lượt chơi, ta sẽ bet toàn bộ số tiền ban đầu là `500$`, sau mỗi round thắng là ta sẽ x2 tiền
* Mà để thắng được liên tục và không thua lần nào, ta cần bypass hay là dự đoán trước đầu ra của hàm random của server.
* ![1795688301898](image/write-up/1795688301898.png)
* Trước khi được phép tham gia vào bet, ta cần phải verified với server là robot trước khi bắt đầu chơi.
* ![1795688419962](image/write-up/1795688419962.png)
* Để có thể crack được hàm random in các số vừa khít 32 bit, ta cần biết được trạng thái của hàm random ban đầu, hay có nghĩa là ta cần biết đầu ra 624 khối 32 bit khác nhau liên tiếp.
* Lúc verified, ta chỉ cần trả lời sai cho đến khi thu thập đủ thông tin về trạng thái nội bộ của hàm random, sau đó mới xác thực robot, khi đã có được trạng thái hàm random của server, ta chỉ cần clone nó và đánh bạc với winrate là 100% =))))
* Script: [Đọc](solve.py)
* ```
  DH{0086b1776b2b2dac7aebb790ec005ecf2bcce345c52225f03bb177b47a357a40}
  ```
