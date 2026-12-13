# WhitenedLedger - Author: L1ttl3

#### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797156575707](image/write-up/1797156575707.png)
* Bài cuối cùng của giải, cũng là bài solo solve cuối cùng của mình (")>
* `Mục tiêu`: Vượt qua lớp bảo vệ vừa được cập nhập, giải mã ciphertext
* `Lỗ hỗng`: Lộ 1 phần bản rõ
* `Kỹ thuật`: Known-Plaintext Attack, khôi được stream $K$

#### 2. Nền tảng cốt lõi

* Bài này được kế thừa toàn bộ từ bài `LostBlock`, bạn cần phải giải thành công bài `LostBlock` trước khi giải bài này.
* Tính chất của phép xor: $a \oplus a = 0$

#### 3. Phân tích lỗ hỗng

* Mã nguồn chall: [Đọc](gen.py)
* Ở bài này, ở 2 khối đầu tiên trước flag là 2 khối `GENESIS!`và `BL0CK#00`
* Tương tự như bài `LostBlock`, để giải mã được toàn bộ bài này, ta cần phải tìm được $seed$, và $seed$ được biểu diễn dưới dạng $H(seed) \oplus K$, với $K$ là 1 số ngẫu nhiên 64 bits
* Để tìm lại $K$, ta cần phải hiểu được hàm `prev_of`
* ```Python
  def prev_of(i):
      if i == 1:
          return H(seed) ^ K
      return H(LE_int(plaintext[i - 1])) ^ K
  ```
* Ở block index 1, giá trị $prev_1 = H(seed) \oplus K$, còn khi sang block index 2, giá trị $prev_2 = H(\text{LE\\_int}(plaintext[1])) \oplus K = H(\text{LE\\_int}(GENESIS!)) \oplus K$
* Ta biết trước khối `GENESIS!`và ta hoàn toàn có thể tự tính $H(\text{LE\\_int}(GENESIS!))$, khi ta lấy $prev_2 \oplus H(\text{LE\\_int}(GENESIS!))$, sẽ thu được giá trị $K$ (")>.

#### 4. Ý tưởng khai thác

* Ở bài `LostBlock`, ta đã viết được hàm $H^{-1}$, lúc này chỉ cần lấy $H^{-1}(prev_1 \oplus K)$ là thu được $seed$ =)))
* Ta giải mã từng khối theo thứ tự tăng dần của index và ta thu được cờ :V
* Ở trong source code, anh L1ttl3 có thêm 1 khối rác giữa giàn các khối real ở index thứ 7.
* ```Python
  blocks.append({
      "index": TAMPER_INDEX,
      "prev": f"{rng.getrandbits(64):016x}",
      "payload": rng.getrandbits(64).to_bytes(8, "big").hex(),
      "self": f"{rng.getrandbits(64):016x}",
  })
  ```
* Nếu như ta kiểm tra file kết quả ledger.json, ta sẽ phát hiện ra 2 sample có chung 1 index 7 nhưng khác các giá trị còn lại =)))
* Nếu như giải mã ra cờ rác thì ta chỉ cần xóa khối index 7 đang hiện diện trong các khối đã sắp xếp trong ledger.json và giải mã lại là ta sẽ nhận được cờ.

#### 5. Exploit chain

* Quy trình:

  * Thu thập khối 1 và khối 2, sau đó sắp xếp các khối trong file json theo thứ tự index tăng dần.
  * Khôi phục lại mặt nạ $K$, sau đó tính được $seed$
  * Giải mã các block, ghép lại với nhau và ta thu được cờ.
* Script tool cá nhân: [Đọc](Solve-personal.py)
* Script bình thường: [Đọc](solve.py)
* ```
  W1{1NV3RT3D_L3DG3R_1S_JUST_4_ST4CK_0F_X0R}
  ```

#### 6. `Bối cảnh giải`

* Hmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm
* Lúc đó mình chỉ kiểu ehhhhhhhhhhhhhhhhhhhh, giải y như Lostblock à (")>
* Ở bài cuối cùng này thực chất nó y hệt bài LostBlock, nó chỉ hơi nhiễu một chút ở $K$ thôi, còn lại thì giải không khác gì LostBlock nên mình cũng chả biết lúc đó mình đã suy nghĩ gì :v, mình chỉ viết code và solve thôi (")>
