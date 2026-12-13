# S-Box Address

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796343122153](image/write-up/1796343122153.png)
* `Mục tiêu`: Giải mã ciphertext

#### 2. Exploit chain

* ![1796343326109](image/write-up/1796343326109.png)
* Ta biết trước 1 phần bản rõ của cờ, nên ta có thể khôi phục lại 1 đoạn ngắn của key.
* ![1796343378809](image/write-up/1796343378809.png)
* Ta thử với key dài 8 bytes là `b'1q2w3e4\x00'`
* ![1796343427799](image/write-up/1796343427799.png)
* Script: [Đọc](solve.py)
* ```
  B1N4RY{39-26 Pungyeong-ro 170beon-gil, Gwangsan-gu, Gwangju, KR}
  ```
