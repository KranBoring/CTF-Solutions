# 🍊귤귤귤귤귤귤귤귤

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796090231700](image/write-up/1796090231700.png)
* `Mục tiêu`: Dịch ngược mã nguồn để viết hàm giải mã ciphertext

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Với mỗi bytes ký tự cờ, sẽ được chuyển đổi thành 4 ký tự escape và kèm với 1 trái quýt ở đầu bytes đó =))))
* Khi dùng `print(repr(data))`, ta có thể dễ dàng nhìn thấy được:
* ![1796090392273](image/write-up/1796090392273.png)
* Với mỗi hàng sẽ có 8 ký tự, ta sẽ đọc mỗi hàng, mỗi hàng được lấy 5 ký tự mỗi lần xét, sau đó đưa vào hàm để đảo ngược mã hóa và ta thu được bytes gốc
* Script: [Đọc](solve.py)
* ```
  B1N4RY{gyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyulgyul}
  ```
