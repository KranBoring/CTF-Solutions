# gatsby

#### Dreamhack - Cryptography - Difficulty: Bronze 1 - Ngày viết: 12/3/2026

#### 1. Overview

* ![1796299178623](image/write-up/1796299178623.png)
* `Mục tiêu`: Phá mã `substitution`, khôi phục cuốn sách về trạng thái gốc để lấy được cờ.
* `Kỹ thuật`: Tool quipqiup

#### 2. Exploit chain

* Mã nguồn server: [Đọc](gatsby.py)
* Cuốn sách gốc đã bị mã hóa `substitution`
* ![1796299283874](image/write-up/1796299283874.png)
* Tại cuối đoạn sách, có 1 đoạn mã Base64 đã bị mã hóa `substitution`, ta cần khôi phục mã Base64 về trạng thái gốc để lấy được cờ.
* Ta copy 1 đoạn cuối sách lên [đây](https://quipqiup.com/) để giải mã
* ![1796299370664](image/write-up/1796299370664.png)
* Ta thu được mã Base64 `REh7SDR2M195MFVfSDM0ckRfYWIwdTdfMWlwMGdyNE0/P30=`
* ![1796299405727](image/write-up/1796299405727.png)
* ```
  DH{H4v3_y0U_H34rD_ab0u7_1ip0gr4M??}
  ```
