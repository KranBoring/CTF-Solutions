# lucky-primes

#### Cryptography - Difficulty: Easy - Ngày viết: 12/6/2026

#### 1. Overview

* ![1796526332159](image/write-up/1796526332159.png)
* `Mục tiêu`: Giải mã ciphertext khi RSA cấu hình sai
* `Kỹ thuật`: Tách thừa số nguyên tố của $N$ khi biết bội số  $k \cdot \phi(N)$, ghép nghiệm, khôi phục $flag$ khi $\gcd(e, \phi(N)) \neq 1$

#### 2. Exploit chain

* Sau một khoảng thời gian research thì tôi biết được rằng $N$ là một số Carmichael, tính chất khiến nó bị phá vỡ là $N-1$ đóng vai trò như 1 bội số của phi N
* Biết được bội số của phi, ta dễ dàng phân tách được $N$
* ![1796526858162](image/write-up/1796526858162.png)
* `Lưu ý`: Đây là toolkit cá nhân của tôi, không sử dụng AI trong quá trình giải bài
* Sau khi phân tích được $N$, bởi vì $\gcd(e, \phi(N)) \neq 1$, nên ta không thể giải RSA như cách bình thường, mà phải giải thông qua CRT
* ![1796527035434](image/write-up/1796527035434.png)
* Format cờ là `x3c{...}`, nên tôi chỉ cần lọc những plaintext chứa cờ thôi.
* Script:
* ```Python
  #!/usr/bin/env python3
  from more_itertools import first_true
  from CTF_Crypto_Attack.RSA import factorize_n_given_phi, rsa_roots_crt
  from CTF_Crypto_Attack.Util import parsers

  def main() -> None:
  	n, c = parsers('output.txt').values()
  	fs = factorize_n_given_phi(n, n - 1)
  	print(first_true(rsa_roots_crt(c, e=6, factors=fs, type=bytes), pred= lambda p: b'x3c{' in p)) 
  if __name__ == "__main__":
  	main()
  ```
* ```
  x3c{Easy_peasy_lemon_squeezy_rsa_breaky}
  ```
