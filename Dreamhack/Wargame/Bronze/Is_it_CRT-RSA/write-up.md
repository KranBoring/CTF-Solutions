# Is it CRT-RSA?

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/3/2026

#### 1. Overview

* ![1796266151910](image/write-up/1796266151910.png)
* Đây là 1 bài khá hay, và thuần giải toán :v
* `Mục tiêu`: Giải mã ciphertext trong mã hóa custom RSA
* `Kỹ thuật`: Lập phương trình vi-et

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Ta có được các dữ kiện như sau:

  * $d_p = p_2 - p_1$
  * $d_q = q_2 - q_1$
  * $n_1 = p_1q_1$
  * $n_2 = p_2q_2$
* Khi đó ta có được mối quan hệ giữa $p_2$ theo $p_1$ và $q_2$ theo $q_1$
* $p_2 = d_p + p_1$
* $q_2 = d_q + q_1$
* Ta có:
* $n_2 = p_2q_2 = (d_p + p_1)(d_q + q_1) = d_pd_q + d_pq_1 + d_qp_1 + p_1q_1 \\ \to s = n_2 - d_pd_q - n_1 = d_pq_1 + d_qp_1$
* Ta lập phương trình bậc 2 vi-et với 2 nghiệm là $d_pq_1$, $d_qp_1$
* $x^2 - s \cdot x + n_1 \cdot d_q \cdot d_p = 0$
* Ta lọc từng nghiệm và khôi phục lại được $q_1$ và $p_1$, sau đó là $q_2, p_2$, lúc này, ta giải mã RSA như thường
* Script: [Đọc](solve.py)
* ```
  GoN{d_iN_dpdq_1s_n0T_d1ff}
  ```
