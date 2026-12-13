# freq

#### Dreamhack - Cryptography - Difficulty: Bronze 3 - Ngày viết: 12/4/2026

#### 1. Overview

* ![1796393792926](image/write-up/1796393792926.png)
* `Mục tiêu`: Giải mã cipher
* `Kỹ thuật`: frequency analysis attack, [quipqiup.com](https://quipqiup.com/)

#### 2. Exploit chain

* Ta copy text trong cipher.txt lên [quipqiup.com](https://quipqiup.com/).
* ![1796393882046](image/write-up/1796393882046.png)
* `There are no capital letters in the flag. Simply write "simple substitution cipher" in that format. Remember to insert underscores between the words.`
* ```
  dh{simple_substitution_cipher}
  ```
