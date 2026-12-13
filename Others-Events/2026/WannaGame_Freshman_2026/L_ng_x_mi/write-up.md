# Làng xì mi - Author: `VuiVe`

#### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797162126486](image/write-up/1797162126486.png)
* Đây là bài thứ 5 mình giải trong giải :v
* `Mục tiêu`: Tấn công RSA khi biết cấu trúc của $n$ và $m$, giải mã ciphertext
* `Lỗ hỗng`: Cấu trúc giữa $n$ và $m$ cho phép tách thành tích của 2 số nguyên tố khác
* `Kỹ thuật`: Fermat's Attack

#### 2. Nền tảng cốt lõi

* Vì bài này cần hiểu bản chất của `Fermat's Attack`, mình khuyến khích các bạn giải các bài dưới đây trước khi giải bài này.
  * Bài **Infinite Descent - Cryptohack**: [Link bài](<https://cryptohack.org/challenges/rsa/#:~:text=Toggle-,Infinite%20Descent,-50%20pts%20%C2%B7>) - [Link write-up](../../../../Cryptohack/Challenges/RSA/Infinite_Descent/write-up.md) 

#### 3. Ý tưởng khai thác

* Mình nhận ra rằng, ta chỉ cần nhân 2 số $n$ và $m$ với nhau, sau đó thực hiện `Fermat's Attack`là sẽ tách ra được cặp số mới.
* Lý do cho điều đó, như trong source code ta có thể thấy rằng:
  * $p < q$
  * $a < b$
  * $n = p \cdot a$
  * $m = q \cdot b$
  * Khi tích $n$ và $m$: $n \cdot m = p \cdot a \cdot q \cdot b$, ta thực hiện `Fermat's Attack`, bởi vì tích $p \cdot b > p \cdot a$, $q \cdot a < q \cdot b$.
  * Lúc này đây, khoảng cách $n = p \cdot a$ so với $m = q \cdot b$ - ($q \cdot b - p \cdot a$) sẽ lớn hơn so với tích mới là $p \cdot b$ và $q \cdot a$ - ($q \cdot a - p \cdot b$)
  * Mà `Fermat's Attack` sẽ ưu tiên tách cặp số thỏa mãn căn bậc 2 gần nhất và trả về kết quả, khi đó, kết quả trả về là $p \cdot b$ và $q \cdot a$
* Lúc này đây, ta chỉ cần tính gcd giữa các giá trị, tách được toàn bộ $p, q, a ,b$, và sau đó, ta chỉ cần giải mã RSA và thu được cờ.

#### 4. Exploit chain

* Quy trình:

  * Thực hiện `Fermat's Attack`trên tích $n \cdot m$
  * Tính gcd giữa các giá trị và thu được $p, a$
  * Giải mã RSA $c1$ và thu được cờ.
* Script tool cá nhân: [Đọc](Solve-personal.py)
* Script bình thường: [Đọc](solve.py)
* ```
  W1{hay_can_than_lao_ga_kho}
  ```

#### 5. Bối cảnh giải

* Đây là bài khá là hay =))), khi mà lúc đầu mình nhìn vào cách sinh số $a, b, p ,q$ , mình đã nghĩ là chắc bài này chỉ cần dùng `Fermat's Attack`là xong (")>
* Nhưng mà trớ trêu là mình chưa đọc kỹ đề, vào code luôn thì không tích được $n$ hay $m$, khi đó mình mới nhận ra không thể giải bằng cách bình thường (")>
* Sau đó, mình bỏ qua bài này và giải bài `Hidden_Chain` trước, rồi mới quay lại xử lý bài này.
* Mình thử `Fermat's Attack` trên cặp tích $n \cdot m$ và tách được thành 2 số khác so với $n, m$ ban đầu, lúc này mình kiểu, ủa gì đây, sau lại khác $n,m$ vậy (")>
* Mình mới nhận ra rằng chỉ cần tính gcd giữa 2 số vừa tính ra với $n$ và $m$ là thu được toàn bộ $a, b, p ,q$. Nhưng do mình không biết, cái nào là $a, b, p ,q$, nên mình đặt 4 giá trị vừa tìm ra được thành $a, b, c, d$, rồi tính tổ hợp từng cặp 2 số rồi thử giải mã $c1$, nếu giải mã thành công thì in ra :v
* Ở bài này, mình đánh giá mình khá là chậm hiểu khi mà lơ ngơ không biết giá trị hàm `Fermat`trả ra là gì =))), may mà vẫn giải được (")>
