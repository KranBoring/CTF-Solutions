# 감귤 안전하게 포장하기

#### Dreamhack - Cryptography - Difficulty: Bronze 2 - Ngày viết: 12/3/2026

#### 1. Overview

* ![1796310149408](image/write-up/1796310149408.png)
* `Mục tiêu`: Khôi phục ma trận $M$ và vector $V$, giải mã ciphertext
* `Kỹ thuật`: Đại số tuyến tính

#### 2. Exploit chain

* Mã nguồn server: [Đọc](prob.py)
* Ta có 8 sample để khôi phục $M$ và $V$
* Ta triệt tiêu $V$ bằng cách lấy cặp $(p_1, c_1)$ từ lần lượt cho các cặp còn lại

$$
M(p_i - p_1) = c_i - c_1 \pmod m
$$

* Đặt $\Delta p_k = p_{k+1} - p_1$ và $\Delta c_k = c_{k+1} - c_1$, ta xếp 6 vector cột $\Delta p_k$ cạnh nhau để tạo thành ma trận $\Delta P$, tương tụ với ma trận $\Delta C$

$$
\Delta P = \begin{bmatrix} \Delta \mathbf{p}_1 & \Delta \mathbf{p}_2 & \cdots & \Delta \mathbf{p}_6 \end{bmatrix}_{6 \times 6}, \qquad \Delta C = \begin{bmatrix} \Delta \mathbf{c}_1 & \Delta \mathbf{c}_2 & \cdots & \Delta \mathbf{c}_6 \end{bmatrix}_{6 \times 6}
$$

* Khi đó ta có $M \cdot \Delta P = \Delta C \pmod m \to M = \Delta C \cdot \Delta P^{-1} \pmod m$
* Sau đó ta tính được $V = c_1 - Mp_1$
* Khôi phục được $M$ và $V$, ta đảo ngược các phép tuyến tính mã hóa flag, giải mã ciphertext
* Script: [Đọc](solve.py)
* ```
  B1N4RY{L1n3ar_A1g3bra_1s_Essentia1}
  ```
