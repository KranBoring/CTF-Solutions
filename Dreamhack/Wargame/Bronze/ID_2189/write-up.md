# 서비스 이용 약관

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 12/1/2026

#### 1. Overview

* ![1796088155441](image/write-up/1796088155441.png)
* `Mục tiêu`: Giải mã điều khoản sử dụng bị mã hóa

#### 2. Exploit chain

* File bị mã hóa: [Đọc](output.txt)
* File đã bị mã hóa hex, ta copy lên cyberchef để giải mã
* ![1796088248028](image/write-up/1796088248028.png)
* Lướt xuống cuối trang, ta sẽ thấy được cờ
* ![1796088266214](image/write-up/1796088266214.png)
* Nhưng đây là cờ fake =)))
* ![1796088288405](image/write-up/1796088288405.png)
* Vì đây là văn bản tiếng Hàn, việc giải mã bằng utf-8 sẽ khiến kết quả hiển thị bằng các chữ cái tiếng anh hoặc những chữ cái được hỗ trợ mà không hiển thị trực tiếp tiếng hàn
* ![1796088355553](image/write-up/1796088355553.png)
* Ta đổi sang chế độ EUC Korean
* ![1796088379704](image/write-up/1796088379704.png)
* ```
  DH{Do_Y0u_Know_EUC-KR_enc0ding?}
  ```
