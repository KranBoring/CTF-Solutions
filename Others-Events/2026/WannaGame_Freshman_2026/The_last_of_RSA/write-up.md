# The last of RSA - Author: Duc

### Crypto - Ngày viết: 12/13/2026

#### I. Overview

* ![1797140839449](image/write-up/1797140839449.png)
* Đây là bài thứ 6 mình giải trong giải, bài first solve thứ 4, bài solo solve thứ 2, và cũng là bài mà solve của mình là uninteded solve theo lời author =))))))))))))
* Riêng write-up này, mình sẽ chia ra uninteded solve và inteded solve của bài này.

#### II. Uninteded solve

##### 1. Nền tảng cốt lõi

* Để giải theo hướng này, chúng ta cần có 1 chút kiến thức về lập trình thi đấu (cp) và giải tích =))))
* Kỹ thuật được sử dụng trong solve này là chặt nhị phân. [Đọc](https://wiki.vnoi.info/algo/basic/Binary-Search)
* Giải tích, ta cần hiểu tính biến thiên của 1 hàm số phụ thuộc theo 1 biến. Nói đơn giản là hàm đồng biến, nghịch biến mà ta đã học ở cấp 3 và trong môn giải tích (")>
* Mình giải bài này theo cách này bởi vì lấy cảm hứng từ 1 bài trên Dreamhack
  * Bài **Super Safe Prime - Dreamhack**: [Link bài](https://dreamhack.io/wargame/challenges/2931) - [Link write-up](../../../../Dreamhack/Wargame/Bronze/Super_Safe_Prime/write-up.md)

##### 2. Phân tích lỗ hỗng

* Mã nguồn chall: [Đọc](chall.py)
* Ta được cung cấp 3 giá trị lần lượt là $n, x, ct$
* $ct$ được mã hóa bằng key là số nguyên tố $p$ của $n$, có nghĩa là để lấy được cờ, ta cần phải phân tích được $n$ để lấy được $p$
* Giá trị $x$ khởi đầu là $1$ có độ chính xác bit sau dấu thập phân là 512 bit
* Giá trị $y$ là một số nguyên tố kế tiếp gần nhất tính từ giá trị `abs(p - q)`, với $n = q \cdot p$
* ```Python
  for itr in range(10_000):
      x = (6*x**7 + y) / (7*x**6)
  ```
* Sau đó, giá trị $y$ tham gia vào vòng lặp tuần hoàn này với giá trị $x$

##### 3. Ý tưởng khai thác

* Nếu ta xem vòng lặp for 10 ngàn vòng biến đổi liên tục x đó là 1 black box - hay là 1 hàm số mà giá trị $x$ trả ra phụ thuộc vào $ y$, lưu ý rằng $x$ không phải là ẩn, bởi vì ta đã biết giá trị $x$ khởi đầu là $1$
* $f(y) = x_y$
* Có 1 tính chất của hàm số này đó chính là, nếu như $y$ tăng, giá trị $x_y$ cũng tăng theo :v, hay hàm $f$ chính là 1 hàm đồng biến
* Bởi vì hàm $f$ đồng biến trên toàn miền xác định của $y$, nên với mỗi giá trị $y$, hàm $f$ chỉ ra 1 giá trị $x_y$ duy nhất
* Với giá trị $x$ đã cho, ta có được $f(y) = x$ với ẩn là $y$ và $y$ là duy nhất
* Ta chặt nhị phân trên khoảng xác định của $y$ theo đề bài là khoảng $[0, 2^{512}]$
* Với mỗi giá trị $mid$ ta xét, nếu $x_{mid} < x$ thì $mid < y$ và ngược lại, ta chặt nhị phân cho đến khi $x_{mid} \approx x$ với độ chính xác sau dấu thập phân là 512 bit

##### 4. Exploit chain

* Quy trình như sau:
  * Ta khai báo các giá trị $n, x, ct$
  * Ta thực hiện chặt nhị phân để tìm giá trị gần đúng của $y$
  * Gọi $z$ là số nguyên tố trước $y$, bởi vì $z <|p - q| < y$, ta quét giá trị trong khoảng z đến y
  * Khi đến đúng giá trị $|p - q|$, ta mũ 2 số lên được $q^2 - 2pq + p^2$, ta cộng thêm $4n$ sẽ thành $q^2 + 2pq + p^2 = (q + p)^2$
  * Ta khai căn bậc 2 thu được $s =q + p$, khi đó, ta lập được phương trình bậc 2 Vi-et là $x^2 - s \cdot x + n$ với nghiệm là $q$ và $p$, ta giải hệ phương trình và giải mã $ct$ bằng cả 2 $q$ và $p$ (ta không biết chính xác giá trị nào là $p$ nên cần thử cả 2 nghiệm tìm được) và lấy được cờ
* Script tool cá nhân: [Đọc](unintended/Solve-personal.py)
* Script bình thường: [Đọc](unintended/solve.py)
* ```
  W1{im_too_lazy_to_make_a_crypto_challenge_again}
  ```

#### III. Inteded solve

##### 1. Nền tảng cốt lõi

* Sau khi first solve bài này thì anh Đức có lại và xem solve của mình :v. Và khi đó anh có nói cho mình biết về Newton's method
* Các bạn xem qua Newton's method trước khi giải qua cách này: [Đọc](https://en.wikipedia.org/wiki/Newton%27s_method)
* Nói 1 cách dễ hiểu, Newton's method là phương pháp tìm nghiệm xấp sĩ của phương trình $f(x) = 0$, khi không thể rút ra nghiệm trực tiếp từ phương trình.

##### 2. Phân tích lỗ hỗng

* Về phần này thì không khác gì ở mục Uninteded solve.
* Tuy nhiên, khi đổi góc nhìn về bài này, mình đã được mối quan hệ giữa Newton's method với vòng lặp for trong chall
* ```Python
  for itr in range(10_000):
      x = (6*x**7 + y) / (7*x**6)
  ```
* Cho phương trình $f(x) = x^7 - y$ với $f'(x) = 7x^6$, khi đó ta có:

$$
x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)} = x_k - \frac{x_k^7 - y}{7x_k^6} = \frac{7x_k^7 - (x_k^7 - y)}{7x_k^6} = \frac{6x_k^7 + y}{7x_k^6}
$$

* Với $x_0 = 1$ theo đề bài

##### 3. Ý tưởng khai thác

* Khi $k$ tiến đến $10000$, giá trị $x_{10000}$ hội tụ ngặt với nghiệm của phương trình $f(x) = x^7 - y = 0$, ta dễ dàng biết được nghiệm của phương trình $f$ là $\sqrt[7]{y}$, hay $x_{10000}$ = $\sqrt[7]{y}$
* Ta chỉ cần mũ 7 giá trị $x$ là ta sẽ thu được giá trị $y$ với độ phức tạp là $O(1)$ :V

##### 4. Exploit chain

* Quy trình như sau:

  * Ta khai báo các giá trị $n, x, ct$
  * Ta tính $y = x^7$
  * Gọi $z$ là số nguyên tố trước $y$, bởi vì $z <|p - q| < y$, ta quét giá trị trong khoảng z đến y
  * Khi đến đúng giá trị $|p - q|$, ta mũ 2 số lên được $q^2 - 2pq + p^2$, ta cộng thêm $4n$ sẽ thành $q^2 + 2pq + p^2 = (q + p)^2$
  * Ta khai căn bậc 2 thu được $s =q + p$, khi đó, ta lập được phương trình bậc 2 Vi-et là $x^2 - s \cdot x + n$ với nghiệm là $q$ và $p$, ta giải hệ phương trình và giải mã $ct$ bằng cả 2 $q$ và $p$ (ta không biết chính xác giá trị nào là $p$ nên cần thử cả 2 nghiệm tìm được) và lấy được cờ
* Script tool cá nhân: [Đọc](intended/Solve-personal.py)
* Script bình thường: [Đọc](intended/solve.py)
* ```
  W1{im_too_lazy_to_make_a_crypto_challenge_again}
  ```

#### IIII. `Bối cảnh giải`

* Đây là bài ngốn nhiều thời gian của mình nhất. Ngốn thời gian không phải do bài khó, mà do mình chưa hiểu các python và sagemath hoạt động như nào =))))))
* Các bạn có thể vào thư mục [ingame](ingame) để thấy file .py của mình =)))
* Khi mình chuyển giá tị $x$ từ file output vào bài giải của mình, có một giới hạn luôn khiến các số mất đi đuôi số thập phân, khiến bài làm của mình luôn kiếm ra giá trị cách xa giá trị $y$ ban đầu.
* ![1797150124569](image/write-up/1797150124569.png)
* ![1797150139988](image/write-up/1797150139988.png)
* Mình chả hiểu chuyện gì xảy ra, mình cứ thử đi thử lại nhiều lần nhưng không thể khắc phục được, mặc dù lúc đó solve của mình đã hoàn thiện và chỉ cần chạy là ra cờ.
* Loay hoay hơn 1 tiếng đồng hồ, mình quyết định bỏ file .py và qua viết bằng file .sage
* Và may mắn là file .sage thực sự giữ lại hoàn toàn độ chính xác giá trị của $x$ =))))))))))
* ![1797150315673](image/write-up/1797150315673.png)
* ![1797150358577](image/write-up/1797150358577.png)
* Sau đó mình mới tìm ra được cờ.
* Khi về nhà và viết write-up này, mình đã hiểu được lý do và đây cũng là kinh nghiệm xương máu của mình :v
* Khi khai báo RealField trong python, nếu số $x$ không được bọc trong dấu `'' hay ""`, giá trị số thực đó sẽ bị ép qua float của python trước khi thực sự đi vào RealField, float của python chỉ có độ chính xác 53 bit thay vì 512 bit của RealFieal (")> , khi đổi qua sage để viết, trình phiên dịch của sage đã tự động bọc giá trị $x$ trong nháy đơn.
* ![1797150656828](image/write-up/1797150656828.png)
* Vì thế , khi chạy bên sage, giá trị $x$ mới giữ nguyên được giá trị mà được khai báo trong RealField =))))), và đó là lúc mình giải được câu này :V
