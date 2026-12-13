# Write-up: El Clásico (GlacierCTF 2026)

## 1. Giới thiệu bài toán & Mục tiêu

* **Chủ đề:** Mật mã Không tri thức (Zero-Knowledge Proofs - ZKP), Mạch số học R1CS / Groth16 trên BN254, Đường cong Elliptic mô phỏng (Non-native Field Emulation - BLS12-381), Lỗ hổng phép cộng chưa hoàn chỉnh (Incomplete Addition Law) & Tự đồng cấu GLV (Gallant-Lambert-Vanstone).
* **Mục tiêu:** Vượt qua kiểm tra của hệ thống chứng minh ZK-SNARK (Groth16) để server chấp nhận và trả về cờ (flag).

---

## 2. Kiến trúc bài toán: Hệ thống chứng minh ZK hoạt động thế nào?

Để người mới bắt đầu dễ hình dung, hãy tưởng tượng hệ thống này như một bài toán "Giải đố và Chứng minh":

1. **Server đóng vai trò Người thẩm định (Verifier):**
   * Server chọn ngẫu nhiên một điểm mục tiêu $A = (a, b)$ nằm trên đường cong elliptic **BLS12-381**.
   * Cung cấp tọa độ $(a, b)$ cho người chơi qua `GET /challenge`.
2. **Người chơi đóng vai trò Người chứng minh (Prover):**
   * Nhiệm vụ của người chơi là tìm một số nguyên $s$ và một điểm $P = (p_x, p_y)$ trên BLS12-381 sao cho khi tính $Q = [s]P$, điểm $Q = (Q_x, Q_y)$ thỏa mãn một phương trình đại số kỳ lạ:
     $$
     (Q_x - a)^3 \equiv (Q_y + b)^2 \pmod p
     $$
   * Điều kiện phụ: $Q_x \not\equiv a \pmod p$, $0 < s < r$, $s \not\equiv 0 \pmod 9$ và điểm $P$ phải nằm trong nhóm con chuẩn $G_1$ của BLS12-381.
   * Người chơi phải tạo ra một bằng chứng toán học **Groth16 Proof** chứng minh rằng mình có bộ $(s, P)$ thỏa mãn mạch, rồi gửi lên `POST /submit`.

---

## 3. Nghịch lý toán học: Tại sao bài này tưởng chừng "Bất khả thi"?

### 3.1. Phương trình đường cong kỳ dị (Cuspidal Curve)

Nhìn vào phương trình ràng buộc của đề bài:

$$
(X - a)^3 = (Y - (-b))^2
$$

Trong hình học đại số, đây là phương trình của một **đường cong bậc 3 có điểm lùi (Cuspidal Cubic)**, với đỉnh nhọn tại điểm $(a, -b)$.

Trong khi đó, đường cong chuẩn của BLS12-381 có phương trình:

$$
Y^2 = X^3 + 4 \pmod p
$$

Nếu $Q$ là một điểm hợp lệ trên BLS12-381, xác suất để $Q$ đồng thời rơi đúng vào đường cong điểm lùi kia đối với một điểm ngẫu nhiên $A = (a, b)$ là xấp xỉ bằng $0$.

### 3.2. Lỗ hổng thiết kế: "Mạch quên kiểm tra điểm đầu ra!"

Đọc kỹ mã nguồn hàm kiểm tra mạch trong file `challenge.go`:

```go
curve.AssertIsOnCurve(&c.P)      // Kiểm tra P có thuộc đường cong BLS12-381
curve.AssertIsInSubgroup(&c.P)   // Kiểm tra P có thuộc nhóm con G1

q := curve.ScalarMul(&c.P, &c.S) // Tính q = [s]P

// Ràng buộc kiểm tra phương trình:
// (Q.x - a)^3 = (Q.y + b)^2 mod p
fp.AssertIsEqual(fp.Mul(fp.Mul(dx, dx), dx), fp.Mul(dy, dy))
```

**Thiếu sót chí mạng:** Mạch kiểm tra $P$ nằm trên đường cong, nhưng **KHÔNG HỀ KIỂM TRA** điểm đầu ra $Q$ có thuộc đường cong hay không (`curve.AssertIsOnCurve(&q)` bị bỏ qua)!

Nếu ta có thể "đánh lừa" hàm tính toán `curve.ScalarMul` để nó xuất ra một điểm $Q$ giả mạo (không nằm trên đường cong), ta hoàn toàn có thể chọn tọa độ của $Q$ tùy ý để thỏa mãn phương trình!

---

## 4. Lỗ hổng sâu sắc: Phép cộng chưa hoàn chỉnh & Phép chia `0 / 0`

### 4.1. Phép cộng điểm trên đường cong Elliptic (Addition Law)

Để cộng hai điểm $P_1(x_1, y_1)$ và $P_2(x_2, y_2)$ trên đường cong Weierstrass $y^2 = x^3 + 4$:

1. Tính hệ số góc đường thẳng đi qua 2 điểm:

   $$
   \lambda = \frac{y_2 - y_1}{x_2 - x_1} \pmod p
   $$
2. Tính hoành độ và tung độ điểm tổng:

   $$
   x_3 = \lambda^2 - x_1 - x_2 \pmod p
   $$

   $$
   y_3 = \lambda(x_1 - x_3) - y_1 \pmod p
   $$

**Vấn đề:** Nếu $x_1 = x_2$, mẫu số $x_2 - x_1 = 0$! Trong toán học chuẩn, ta phải rẽ nhánh (nếu $y_1 = -y_2$ thì ra điểm vô cực $\mathcal{O}$; nếu $y_1 = y_2$ thì dùng tiếp tuyến - phép nhân đôi điểm).

### 4.2. Incomplete Arithmetic trong mạch ZK (R1CS)

Trong mạch Zero-Knowledge, việc rẽ nhánh `if / else` đòi hỏi rất nhiều cổng logic phụ, làm mạch phình to và chạy chậm. Vì vậy, thư viện `gnark` (phiên bản `v0.16.4`) mặc định bật tùy chọn:

$$
\texttt{cfg.IncompleteArithmetic = true}
$$

Nghĩa là mạch **bỏ qua hoàn toàn việc kiểm tra $x_1 \neq x_2$**, mặc định công thức $\lambda = \text{Div}(y_2 - y_1, x_2 - x_1)$ luôn dùng được!

Trong mạch số học, phép chia $\lambda = \frac{U}{V}$ được biểu diễn bằng ràng buộc nhân:

$$
\lambda \cdot V = U \pmod p
$$

Bây giờ, hãy xem điều gì xảy ra nếu kẻ tấn công cố tình tạo ra tình huống $U = 0$ và $V = 0$:

$$
\lambda \cdot 0 \equiv 0 \pmod p
$$

Phương trình này **ĐÚNG VỚI MỌI GIÁ TRỊ $\lambda \in \mathbb{F}_p$**!
Kẻ chứng minh (Prover) được quyền **tự do chọn bất kỳ giá trị $\mu \in \mathbb{F}_p$ nào để gán cho $\lambda$**!

---

## 5. Tự đồng cấu GLV và Cách kích hoạt va chạm `0 / 0`

Hàm `curve.ScalarMul(&c.P, &c.S)` trong `gnark` sử dụng thuật toán GLV (Gallant-Lambert-Vanstone) kết hợp thuật toán Halo để tăng tốc độ nhân vô hướng:

1. Đường cong BLS12-381 có ánh xạ tự đồng cấu:
   $$
   \phi(x, y) = (\omega x, y) = [\lambda_{\text{GLV}}] (x, y)
   $$

   với $\omega^3 \equiv 1 \pmod p$ và $\lambda_{\text{GLV}}^2 + \lambda_{\text{GLV}} + 1 \equiv 0 \pmod r$.
2. Số mũ $s$ được phân rã thành hai số ngắn $128$-bit:
   $$
   s \equiv \sigma_1 s_1 + \sigma_2 \lambda_{\text{GLV}} s_2 \pmod r
   $$
3. Tại bước cuối cùng của vòng lặp nhân vô hướng (bước `i = 0`), gnark luôn gọi một phép cộng điểm:
   $$
   \text{Acc}_1 + (-\Phi(Q'))
   $$

   trong đó $\text{Acc}_1 = [s_1] Q' + [s_2 + 2] \Phi(Q')$.
4. Nếu ta chọn $s$ sao cho:
   $$
   [s_1] Q' + [s_2 + 2] \Phi(Q') = \mathcal{O} \iff s \equiv -2\sigma_2 \lambda_{\text{GLV}} \pmod r
   $$

   thì hai điểm tại phép cộng cuối cùng sẽ **trùng nhau hoặc đối nhau**, dẫn đến cả tử số và mẫu số của hệ số góc $\lambda$ đều bằng $0$ ($0 / 0$)!

Điểm va chạm tại bước cuối chính là:

$$
T = (T_x, T_y) = [-\sigma_2 \lambda_{\text{GLV}}] P
$$

---

## 6. Biến $\mu$ thành chìa khóa: Rút gọn về Đa thức bậc 4

Khi phép chia $\frac{0}{0}$ xảy ra, ta chọn hệ số góc tự do bằng một giá trị $\mu \in \mathbb{F}_p$.
Tọa độ đầu ra $Q = (Q_x, Q_y)$ của hàm `ScalarMul` sẽ được tính toán trực tiếp từ công thức cộng điểm với $T$:

$$
Q_x(\mu) = \mu^2 - 2T_x \pmod p
$$

$$
Q_y(\mu) = -\mu^3 + 3T_x\mu - T_y \pmod p
$$

Bây giờ, thay $Q_x(\mu)$ và $Q_y(\mu)$ vào phương trình mục tiêu của đề bài:

$$
(Q_x - a)^3 \equiv (Q_y + b)^2 \pmod p
$$

$$
\big((\mu^2 - 2T_x) - a\big)^3 \equiv \big((-\mu^3 + 3T_x\mu - T_y) + b\big)^2 \pmod p
$$

Hãy quan sát số mũ cao nhất của $\mu$:

* Vế trái: $(\mu^2)^3 = \mu^6$.
* Vế phải: $(-\mu^3)^2 = \mu^6$.
  **Số hạng $\mu^6$ ở hai vế triệt tiêu hoàn toàn!**

Sau khi khai triển và rút gọn, ta thu được một **phương trình đa thức bậc 4 theo $\mu$** trên trường $\mathbb{F}_p$:

$$
C_4 \mu^4 + C_3 \mu^3 + C_2 \mu^2 + C_1 \mu + C_0 \equiv 0 \pmod p
$$

trong đó:

* $C_4 = -3a$
* $C_3 = 2(b - T_y)$
* $C_2 = 3T_x^2 + 12aT_x + 3a^2$
* $C_1 = -6T_x(b - T_y)$
* $C_0 = -(2T_x + a)^3 - (b - T_y)^2$

Việc tìm nghiệm của một đa thức bậc 4 trên trường hữu hạn $\mathbb{F}_p$ là bài toán cực kỳ dễ dàng và có thể giải trong vài mili-giây bằng SageMath!

---

## 7. Quy trình khai thác hoàn chỉnh (Exploit Workflow)

Quy trình giải bài gồm 2 phần độc lập:

```
[Server]
   │
   ├─► GET /challenge ──► Nhận điểm mục tiêu A = (a, b)
   │
[Phần 1: SageMath Script]
   │  1. Chọn vector ngắn GLV để tính s = (-2 * σ2 * λ) mod r
   │  2. Duyệt P = [m]G, tính T = [-σ2 * λ]P
   │  3. Dựng phương trình bậc 4 theo μ, tìm nghiệm μ ∈ GF(p)
   │  4. Kiểm tra điều kiện Q_x(μ) ≠ a
   │
   ▼ Xuất bộ 4 số: (s, p_x, p_y, μ)
   │
[Phần 2: Go Prover]
   │  1. Nạp khóa chứng minh 88MB từ pk.hex
   │  2. Chèn hint giải chia 0/0 trả về giá trị μ
   │  3. Sinh proof bằng groth16.Prove
   │
   ▼ Xuất JSON {"s": ..., "p_x": ..., "p_y": ..., "proof_hex": ...}
   │
   └─► POST /submit ──► Nhận Flag!
```

### Phần 1: Script SageMath tìm tham số (`find_params.sage`)

```python
from sage.all import *

# 1. Tham số BLS12-381
z = -0xd201000000010000
p = (z - 1)**2 * (z**4 - z**2 + 1) // 3 + z
r = z**4 - z**2 + 1
lambda_glv = 0xac45a4010001a40200000000ffffffff % r

Fp = GF(p)
Fr = GF(r)
E = EllipticCurve(Fp, [0, 4])
G = E.gens()[0]

# 2. Vector ngắn GLV: chọn sigma_2 sao cho s2 chẵn
sigma_2 = -1
s = int((-2 * sigma_2 * lambda_glv) % r)
assert s % 9 != 0, "s không được chia hết cho 9"

def solve_for_target(a, b):
    a = Fp(a)
    b = Fp(b)
    R = PolynomialRing(Fp, 'mu')
    mu = R.gen()

    # Duyệt các bội số m của điểm sinh G
    for m in range(1, 1000):
        P = m * G
        T = int((-sigma_2 * lambda_glv) % r) * P
        Tx, Ty = Fp(T[0]), Fp(T[1])

        # Đa thức bậc 4
        C4 = -3 * a
        C3 = 2 * (b - Ty)
        C2 = 3 * Tx**2 + 12 * a * Tx + 3 * a**2
        C1 = -6 * Tx * (b - Ty)
        C0 = -(2 * Tx + a)**3 - (b - Ty)**2

        poly = C4 * mu**4 + C3 * mu**3 + C2 * mu**2 + C1 * mu + C0
        roots = poly.roots(multiplicities=False)

        for sol in roots:
            Qx = sol**2 - 2 * Tx
            if Qx != a:
                return {
                    "s": str(s),
                    "p_x": str(P[0]),
                    "p_y": str(P[1]),
                    "mu": str(sol)
                }
    raise Exception("Không tìm thấy nghiệm!")
```

### Phần 2: Sinh Groth16 Proof bằng Go (`prover.go`)

Chương trình Go nạp `pk.hex`, thiết lập hint cho phép chia `0 / 0` trả về giá trị $\mu$, sinh bằng chứng và gửi tới server:

```go
// Đoạn can thiệp hint trong gnark khi gặp 0 / 0:
// Nếu tử số = 0 và mẫu số = 0, trả về mu
if num.IsZero() && den.IsZero() {
    res.Set(&muVal)
}
```

---

## 8. Bài học rút ra (Takeaways)

1. **Incomplete Arithmetic là con dao hai lưỡi:** Việc tối ưu hóa số lượng cổng ràng buộc trong mạch ZK bằng cách bỏ qua các trường hợp biên ($x_1 = x_2$) có thể tạo ra cửa sau cho phép kẻ tấn công tự do lựa chọn hệ số góc $\lambda = \frac{0}{0}$.
2. **Luôn kiểm tra tính hợp lệ của mọi điểm trung gian:** Nếu mạch của đề bài có thêm một ràng buộc duy nhất `curve.AssertIsOnCurve(&q)`, toàn bộ đòn tấn công gán điểm $Q$ giả mạo này sẽ bị triệt hạ ngay lập tức.
