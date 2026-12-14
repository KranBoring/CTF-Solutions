# Hidden_Chain - Author: `L1ttl3`

### Crypto - Ngày viết: 12/13/2026

#### 1. Overview

* ![1797124470859](image/write-up/1797124470859.png)
* Đây là bài thứ 4 mình giải, bài first solve thứ 3 của mình, cũng như là bài solo-solve đầu tiên :v
* `Mục tiêu`: Khai thác side channel - padding oracle trên AES CBC custom
* `Lỗ hỗng`: Lộ inner key, cho phép khôi phục trạng thái chain_value của server, đưa `AES CBC custom` thành `AES CBC truyền thống`
* `Kỹ thuât`: CBC Padding Oracle Attack, TCP pipelining

#### 2. Nền tảng cốt lõi

* Về mặt kỹ thuật để vượt qua bài này, author đã cố ý để lộ inner key, cho phép ta gỡ lớp mask encrypt thứ 2 các block $C_i$ của server, cho phép phương pháp `CBC Padding Oracle Attack`khôi phục chính xác các ký tự flag, mặc dù nó là `AES CBC custom`, nếu như ta chỉ dùng phương pháp `CBC Padding Oracle Attack` mà không triệt tiêu lớp mask ở các khối phía sau (là các khối flag sau khối inner key ở đầu), ta chỉ khôi phục được inner key, còn các khối phía sau, sẽ giải mã ra các khối bản rõ rác.
* Ở write-up này, mình sẽ không nhắc gì nhiều về `CBC Padding Oracle Attack`, bởi vì kỹ thuật rất dài và lan man, nếu như các bạn chưa biết đến kỹ thuật này thì hãy xem qua write-up của mình, cũng như giải các bài dưới đây trước khi chan bài này nhé =))), còn kỹ thuật`TCP pipelining` sẽ được mình giải thích lại trong write-up này, vì đây là kỹ thuật tối ưu cách truyền dữ liệu qua socket đến server, giúp giảm thời gian giải từ `15-20p` xuống chỉ còn `~10s`, kỹ thuật này không chỉ được dùng trong padding oracle mà còn có thể sử dụng ở các bài dạng khác đỏi hỏi việc gửi nhiều payload liên tục qua socket. Các bài dưới đây trong write-up cũng có sử dụng kỹ thuật `TCP pipelining`, các bạn nên làm các bài dưới đây tối ưu luôn nhé =))))
  * Bài **Pad Thai - Cryptohack**: [Link bài](<https://cryptohack.org/challenges/aes/#:~:text=Toggle-,Pad%20Thai,-80%20pts%20%C2%B7>) - [Link write-up](../../../../Cryptohack/Challenges/Symmetric_Ciphers/Pad_Thai/write-up.md) - `CBC Padding Oracle Attack`, `TCP pipelining`
  * Bài **The Good, The Pad, The Ugly - Cryptohack**: [Link bài](<https://cryptohack.org/challenges/aes/#:~:text=The%20Good%2C%20The%20Pad%2C%20The%20Ugly>) - [Link write-up](../../../../Cryptohack/Challenges/Symmetric_Ciphers/The_Good_The_Pad_The_Ugly/write-up.md) - `CBC Padding Oracle Attack`, `TCP pipelining`, `Xác suất thống kê`
  * Bài **bigdata - Dreamhack**: [Link bài](https://dreamhack.io/wargame/challenges/792) - [Link write-up](../../../../Dreamhack/Wargame/Bronze/bigdata/write-up.md) - `TCP pipelining`

#### 3. Phân tích lỗ hỗng

* Mã nguồn server: [Đọc](server.py)
* Ta mô hình biểu đồ mã hóa của server như sau, đây là AES CBC với các khối $ct$ được mã hóa một lớp nữa là AES ECB
* ![1797130373816](image/write-up/1797130373816.png)`Cho em xin phép dùng ảnh AI bởi vì ảnh vẽ paint của em xấu quá :((((`
* Và dưới đây là AES CBC truyền thống.
* ![1797130848589](image/write-up/1797130848589.png)
* Trong tấn công padding oracle truyền thống, các khối bản mã $C_i = E_k(P_i \oplus C_{i-1})$ được hoàn toàn công khai, và bởi vì các khối $C_i$ tham gia vào quá trình mã hóa, nên ta có thể thực hiện CBC Padding Oracle Attack.
* Tuy nhiên, ở bài này, các khối $V_i = E_{k_1}(P_i \oplus V_{i-1})$ hay chính là $C_i$ của CBC truyền thống đã được encrypt thêm 1 lần nữa bằng AES ECB thành khối $C_i = E_{k_2}(V_i)$ , ta không còn thể can thiệp vào được mã hóa AES CBC sau đó được nếu như không biết được các khối $V_i$
* Ta có 1 khối $V$ duy nhất đó chính là $V_{-1} = IV$, khi mà $IV$ không đi qua $E_{k_2}$

#### 4. Ý tưởng khai thác

* Ta có cấu trúc của $secret$: ![1797131960631](image/write-up/1797131960631.png)
* Với khối $V_{-1} = IV$ trong tay, ta có thể thực hiện được CBC Padding Oracle Attack được và khôi phục được inner_key của server.
* Chuyện này xảy ra được bởi vì ta quan soát hàm `decrypt`sẽ thấy rằng:
* ```Python
  def decrypt(iv: bytes, ciphertext: bytes) -> bytes:
      previous_value, plaintext = iv, b""
      for offset in range(0, len(ciphertext), BLOCK_SIZE):
          chain_value = cipher_k2.decrypt(ciphertext[offset:offset + BLOCK_SIZE])
          plaintext += xor(cipher_k1.decrypt(chain_value), previous_value)
          previous_value = chain_value
      return plaintext
  ```
* Ở biến `chain_value`, server đã decrypt bằng $k_2$ trước khi bước vào CBC decrypt, payload của ta bao gồm  $IV_{fake}$ và $C_0 = E_{k_2}(V_0)$, $C_0$ đi qua $D_{k_2}$ rồi thành $V_0$ =)))), lúc này, oracle của server chả khác gì CBC truyền thống :V, khi tìm được $D_{k_1}(V_0) = P_0 \oplus V_{-1}$, ta chỉ cần xor với $V_{-1} = IV$ và ta khôi phục được inner_key.
* Khi khôi phục được inner_key, ta còn các khối $C_1, C_2,...$, nhưng không biết các khối trạng thái ở giữa trước đó $V_0, V_1,...$, ta lấy inner_key decrypt các khối $C_0 ,C_1,...$ thu được $V_0,V_1,...$, từ đoạn này trở đi, ta chỉ cần nối tiếp sử dụng CBC Padding Oracle Attack và giải mã được toàn bộ $secret$ của server.
* Tuy nhiên, phần lớn thời gian thực hiện CBC Padding Oracle Attack không phải đến từ thuật toán phức tạp, mà đến từ độ trễ khứ hồi mạng (RTT) khi giao tiếp tuần tự kiểu Stop-and-Wait. Việc gửi tuần tự lặp lại quá trình : **Gửi payload lên server -> Chờ gửi -> Server nhận, xử lý và trả về -> Chờ gửi ->Client**, mỗi bytes $secret$ muốn khôi phục được phải gửi $256$ payload khác nhau (nếu như biết trước cấu trúc của $secret$ thì ta có thể giảm số lượng payload), và ta phải lặp lại quá trình đó $4096$ lần cho mỗi khối cần giải mã =))))
* Lúc này, ta có kỹ thuật là TCP pipelining để giải quyết vấn đề này.
  * TCP pipelining là kỹ thuật nhét hàng loạt các payload cách nhau bằng dấu xuống dòng là `'\n'`(giống như khi ta netcat đến server và enter khi gửi payload) thành 1 khối bytes duy nhất, ta gửi lên server khối bytes đó thông qua method `send` của đối tượng `remote` trong thư viện `pwn`
  * Cả loạt payload đó sẽ bay đến server cùng 1 lúc, sau đó sẽ nằm trong `recv buffer` của server.
  * ![1797134622936](image/write-up/1797134622936.png)
  * `sys.stdin.readline()`có cơ chế gặp dấu xuống dòng (enter) sẽ dừng việc đọc `recv buffer` lại, sau đó bên phía server sẽ giải mã AES. Bởi vì các payload đã nằm sẵn trong `recv buffer` của server rồi, nên phía server sẽ xử lý vô cùng nhanh khi mà chỉ cần đọc hết toàn bộ `recv buffer`mà không cần phải chờ độ trễ. Server xử lý xong payload nào, sẽ trả về kết quả và đẩy vào `send buffer` gửi đến Client vào thẳng `recv buffer`.
  * Khi mà loạt payload đã được xử lý xong và nằm đầy đủ trong `recv buffer`của Client, ta chỉ cần dùng vòng for đọc từng dòng trong `recv buffer`là xong :v

#### 5. Exploit chain

* Quy trình khai thác như sau:

  * Ta gửi một lệnh `enc` lên server để lấy được $IV$ và khối bản mã của inner_key và flag
  * Sau đó ta thực hiện tấn công Padding Oracle trên khối $C_0$ để khôi phục lại inner_key
  * Ta giải mã khối $C_0$ bằng inner_key để thu được $V_0$ và tiến hành tấn công Padding Oracle trên khối tiếp theo, lặp lại quá trình cho đến khi khôi phục lại toàn bộ $secret$ và ta thu được cờ
  * Bởi vì ta biết cờ chỉ chứa các ký tự in được và pad, ta thu gọn charset lại chỉ gồm các ký tự in được và pad để rút gọn số lượng payload để giải nhanh hơn từ block $C_1$ trở đi
* Script tool cá nhân: [Đọc](Solve-personal.py)
* ```
  [+] Opening connection to 45.122.249.68 on port 10360: Done
  W1{h1dd3n_m1ddl3_v4lu3_n3v3r_l34v3s_th3_s3rv3r_n0p3}
  Thời gian chạy: 7.43
  [*] Closed connection to 45.122.249.68 port 10360
  ```
* Script bình thường: [Đọc](solve.py)
* ```
  [+] Opening connection to 45.122.249.68 on port 10360: Done
  W1{h1dd3n_m1ddl3_v4lu3_n3v3r_l34v3s_th3_s3rv3r_n0p3}
  Thời gian chạy: 8.28
  [*] Closed connection to 45.122.249.68 port 10360
  ```
* ```
  W1{h1dd3n_m1ddl3_v4lu3_n3v3r_l34v3s_th3_s3rv3r_n0p3}
  ```

#### 6. `Bối cảnh giải`

* Thực tế trong lúc thi, mình không code ra 2 script ở trên :v, mà chỉ là bản gần tối ưu để giải được bài này.
* Script: [Đọc](ingame/Solve-personal.py)
* ```
  [+] Opening connection to 45.122.249.68 on port 10360: Done
  b'W1{h1dd3n_m1ddl3_v4lu3_n3v3r_l34v3s_th3_s3rv3r_n0p3}\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c'
  Thời gian chạy: 13.69
  [*] Closed connection to 45.122.249.68 port 10360
  ```
* `(Trong lúc thi thì giải lâu hơn khi ở tại nhà, lúc đó mình nhớ không nhầm mình phải chờ gần 1p mới xong bài này)`
* Sau khi giải được 3 bài beginer đầu tiên, mình đã đọc nhanh qua 5 bài còn lại thì cảm giác là không có câu nào mà mình nghĩ ra solve ngay lập tức :v. Sau đó, mình đã quyết định chọn bài này giải trước tiên bởi vì:
* ![1797138469169](image/write-up/1797138469169.png)
* Cái này mình không khoe đâu =)))), nhưng mà lúc đó mình khá tự tin là mình đủ khả năng để giải quyết nhanh bài này :v
* Sau khi trace và nắm được cấu trúc của server.py, mình có copy 1 tấm CBC và dùng ứng dụng paint để vẽ thêm =))))
* ![1797138679591](image/write-up/1797138679591.png)
* Lúc đó mình mới nhìn ra rằng, nếu dùng thẳng hàm crack_cbc_padding_oracle thì từ khối $C_1$ trở đi sẽ giải mã sai bởi vì nó không phải là khối đã xor với plaintext.
* Mình có thử chạy server.py nội bộ và in ra thử secret đối chiếu với secret mình giải mã bằng crack_cbc_padding_oracle thì sự thật là inner_key mình đã khôi phục thành công nhưng flag từ khối $C_1$ trở đi thì không.
* Lúc đó khá loay hoay, nhưng mình mới suy nghĩ kỹ lại là, tại sao lại có được inner_key? inner_key đóng vai trò gì để khôi phục lại đúng flag?
* Và lúc mình trả lời được câu hỏi này, cũng là lúc mình hoàn thiện code của mình và solo solve được bài này :V
