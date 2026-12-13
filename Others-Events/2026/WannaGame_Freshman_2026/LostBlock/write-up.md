# LostBlock - Author: L1ttl3

#### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797152434929](image/write-up/1797152434929.png)
* Đây là bài thứ 7, cũng như là bài solo solve thứ 3 sau bài `The last of RSA` của anh Đức :v, bài này mình để gần cuối để giải bởi vì code khá là dài và liên quan đến hàm Hash (")>
* `Mục tiêu`: Khai thác lỗ hỗng hàm $H$, khôi phục lại keysteam, giải mã ciphertext
* `Lỗ hỗng`: Hàm $H$ khả nghịch (")>
* `Kỹ thuật`: Osint (")>, đưa hàm $H$ lên vành module để xử lý :V

#### 2. Nền tảng cốt lõi

* Để giải bài này, ta cần phải biến các kiến thức này trước khi giải :V
* Bitwise `and` với giá trị $2^{k} - 1$ chính là phép module $2^k$: [Đọc](https://stackoverflow.com/questions/3072665/bitwise-and-in-place-of-modulus-operator)
* Nghịch đảo nhân trên vành module
* Đảo ngược phép xorshift+: [Đọc](https://stackoverflow.com/questions/62409600/how-to-reverse-xor-shift-operations)

#### 3. Phân tích lỗ hỗng

* Mã nguồn chall: [Đọc](gen.py)
* Keystream xor với flag được sinh ra bằng $index$ và $seed$, $seed$ được in ra dưới dạng $H(seed)$ ở khối có $index$ là $1$
* ```Python
  def H(x):
      for op, a in STEPS:
          if op == "add":
              x = (x + a) & MASK
          elif op == "mul":
              x = (x * a) & MASK
          else:
              x = (x ^ (x >> a)) & MASK
      return x
  ```
* Khi phân tích hàm $H$ của chall, mình đã đổi các phép bitwise của chall thành phép module để dễ nhìn hơn.
* ```Python
  def H(x):
      for op, a in STEPS:
          if op == "add":
              x = (x + a) % M
          elif op == "mul":
              x = (x * a) % M
          else:
              x = (x ^ (x >> a)) % M
      return x
  ```
* Mình nhận ra rằng các bước $mul$ trong $STEP$ với 1 số, nguyên tố cùng nhau với $M$ :v
* ```Python
  STEPS = [
      ("add", 0x9E3779B97F4A7C15),
      ("xrs", 17),
      ("mul", 0x94D049BB133111EB),
      ("xrs", 31),
      ("mul", 0xBF58476D1CE4E5B9),
      ("xrs", 16),
      ("add", 0xDEADBEEFCAFEBABE),
  ]
  ```
* Ở bước $mul$ đầu tiên, đuôi số hex là $B$, đổi sang thập phân là $11$, là 1 số lẻ :v, ở bước $mul$ thứ 2, đuôi số hex là $9$, cũng là 1 số lẻ :v, hiển nhiên là nguyên tố cùng nhau với $M = 2^{64}$
* Điều này có nghĩa, phép nhân có thể đảo ngược được bằng cách nhân nghịch đảo với giá trị số trong $STEP$ ở bước $mul$
* Phép cộng trên module, ta đảo ngược chỉ cần đổi dấu từ `+` thành `-`
* Ở bước $xrs - xorshift+$, ta cũng có thể đảo ngược được (")>
* Vì cả 3 bước add, mull, xsr đều đảo ngược được, ta viết được hàm $H^{-1}$

#### 4. Ý tưởng khai thác

* Phần lớn bài này đã được giải quyết khi mà ta viết được hàm $H^{-1}$
* Ta chỉ cần lấy giá trị $H(seed)$ và tính $H^{-1}(H(seed))$ là ta khôi phục được $seed$ thành công.
* Lúc này, ta chỉ cần sinh ra keystream đã mã hóa flag, xor vào tiếp tục để thu được cờ.

#### 5.  Exploit chain

* Quy trình:

  * Viết hàm nghịch của $H$
  * Tính $H^{-1}(H(seed))$ để khôi phục được $seed$
  * Sinh ra lại keystream và giải mã từng khối bản mã, sau đó ta ghép lại với nhau là thu được cờ
* Script tool cá nhân: [Đọc](Solve-personal.py)
* Script bình thường: [Đọc](solve.py)
* ```
  W1{TH3_G3N3S1S_BL0CK_W4S_N3V3R_SAF3}
  ```

#### 6.`Bối cảnh giải`

* Bài này mình được anh Vuive gợi ý rằng: bitwise `and` chính là phép module (")>, khiến mình nhận ra rằng, cần phải chuyển đổi hàm $H$ lên vành modulus $M$ để giải :v, sau khi hoàn thiện phép đảo của $add$ và $mul$, mình gặp khó khi không biết đảo ngược phép xorshift
* Mình đã phải osint một đoạn trước khi viết code, mình còn không biết xorshift là gì luôn =))))
* May mắn là mình tìm được [bài viết](https://stackoverflow.com/questions/62409600/how-to-reverse-xor-shift-operations) này, ở phần bình luận có hướng dẫn để đảo ngược, mình copy-paste luôn đoạn ở bình luận vào solve của mình để tiếp tục giải tiếp (")>
* Lúc đó chỉ có thế thôi :v, phần khó là đảo ngược $H$ thôi, còn lại chỉ là giải mã từng block cờ :v
