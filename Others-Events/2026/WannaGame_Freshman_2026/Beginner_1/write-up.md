# Beginner 1 - Author: `R1muru`

#### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797159857444](image/write-up/1797159857444.png)
* Đây là bài đầu tiên mình giải, cũng như là bài first solve đầu tiên của mình :v
* `Mục tiêu`: Khôi phục flag

#### 2. Exploit chain

* Ta nhận ra ngay rằng khi xor 3 giá trị $f, g, e$ với nhau.

$$
f \oplus g \oplus e = (FLAG \oplus b \oplus d \oplus e) \oplus (b \oplus d) \oplus e = FLAG
$$

* Ta sẽ thu được cờ (")>
* Script tool cá nhân: [Đọc](Solve-personal.py)
* Script bình thường: [Đọc](solve.py)
* ```
  W1{r_in_X0r_m34ns_RiCkRoLl}
  ```

#### 3. Bối cảnh giải

* Bài này khi mình bật source của đề lên và thấy phép xor, mình không nhìn đề nữa mà chuyển sang code thiệt nhanh phép xor với 3 giá trị $f,g,e$, và first solve ngay sau đó (")>
* Mình làm vậy bởi vì mình linh cảm chỉ cần xor là ra cờ =)))), nên mình code cái rẹt và thu được cờ ngay lập tức :v, mình chả biết cấu trúc $f, g ,e$ là gì cả, mà xor ra cờ rồi thì thôi (")>, mình chuyển qua bài Beginer tiếp theo :v
