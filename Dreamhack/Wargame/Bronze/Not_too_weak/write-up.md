# Not too weak

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 11/30/2026

#### 1. Overview

* ![1796050830842](image/write-up/1796050830842.png)
* `Mục tiêu`: Giải mã ciphertext trong giao thức custom DES
* `Lỗ hỗng`: Không kiểm tra khóa được nhập, semi weak key của DES

#### 2. Nền tảng cốt lõi

* Các bạn cần biết lỗ hỗng key của DES: [Đọc](https://en.wikipedia.org/wiki/Weak_key)

#### 3. Exploit chain

* Ta sẽ sử dụng cặp semi weak key của DES để encrypt flag 2 lần. Bằng cách này, ta sẽ sử dụng 2 key khác nhau liên tiếp (sử dụng 2 key giống nhau trong 1 lần chạy server sẽ bị chặn)
* Cặp semi key mình chọn là $011F011F010E010E$ và $1F011F010E010E01$
* Quy trình sẽ là như sau:
  * ![1796051039132](image/write-up/1796051039132.png)
  * ![1796051051819](image/write-up/1796051051819.png)
* Ta copy đoạn enc(hex) lên cyberchef giải mã
* ![1796051081253](image/write-up/1796051081253.png)
* ```
  DH{a4c1f7ca44dbfe813abcc804aea40e3002a793a41b24}
  ```
