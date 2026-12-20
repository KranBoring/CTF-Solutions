# Typhone

#### Cryptography - Ngày viết: 12/20/2026

#### 1. Overview

* *Erm..., không có ảnh challenge*
* Bài này mình giải tay cỡ 4 tiếng là xong (")>
* `Mục tiêu`: Giải mã ciphertext

#### 2. Phân tích lỗ hỗng

* Mã nguồn server: [Đọc](challenge_typhon.py)
* FLAG được mã hóa như sau:
* ```Python
  FLAG = b"CSCV2026{REDACTED}"
  MASTER = hashlib.sha256(kL + kP + kS + key_cc + key_rat + key_bd + key_cop).digest()
  VN = secrets.token_bytes(12)
  Vc = AES.new(MASTER, AES.MODE_GCM, nonce=VN)
  VC, VT = Vc.encrypt_and_digest(FLAG)
  ...
  #Trong json file
  ...,
  "Ω":{"N":VN.hex(),"C":VC.hex(),"T":VT.hex()}
  }
  ```
* Để giải mã được ciphertext, ta cần khôi phục được **kL, kP, kS, key_cc, key_rat, key_bd, key_cop !**

#### 3. Exploit chain

##### 3.1. Khôi phục kL (`α, γ`)

###### 3.1.1. Nền tảng cốt lõi

* Khôi phục được tham số LCG từ đầu ra.

  * Bài tham khảo: **Lo-Hi Card Game - Cryptohack** - [Link bài](<https://cryptohack.org/challenges/misc/#:~:text=Toggle-,Lo%2DHi%20Card%20Game,-120%20pts%20%C2%B7>) - [Write-up](../../../../Cryptohack/Challenges/Misc/Lo-Hi_Card_Game/write-up.md)
* Hastad’s Broadcast Attack.

  * Bài tham khảo: **Endless Emails - Cryptohack** - [Link bài](<https://cryptohack.org/challenges/rsa/#:~:text=%C2%B7%2011%20Solutions-,Endless%20Emails,-150%20pts%20%C2%B7>) - [Write-up](../../../../Cryptohack/Challenges/RSA/Endless_Emails/write-up.md)
* AES GCM Keystream Reuse / Two-Time Pad.

  * Bài tham khảo: **Symmetry - Cryptohack** - [Link bài](https://aes.cryptohack.org/symmetry/) - [Write-up](../../../../Cryptohack/Course/Symmetric_Cryptography/Symmetry/write-up.md)
* Sinh keystream từ LFSR 32-bit.

  * Bài tham khảo: **cryptomaze - Medium - PicoCTF** - [Link bài](https://learn.cylabacademy.org/library/716?page=1&category=2&difficulty=2) - [Write-up](../../../../PicoCTF/Medium/cryptomaze/write-up.md)

###### 3.1.2. Phân tích lỗ hỗng

* ```Python
  LM = 2**127-1; La = secrets.randbits(126)|1; Lc = secrets.randbits(126); Ls = secrets.randbits(126)
  def lcg():
      global Ls
      Ls = (La * Ls + Lc) % LM
      return Ls
  lo = [lcg() for _ in range(5)]
  x5 = lcg()
  k0 = hashlib.sha256(L2B(x5, 16)).digest()[:16]
  s1 = secrets.token_bytes(15)
  Mh = B2L(s1)
  Hn = []; Hc = []
  for _ in range(3):
      while True:
          p=getPrime(64);q=getPrime(64);n=p*q
          if n>Mh and math.gcd(3,(p-1)*(q-1))==1:break
      Hn.append(n);Hc.append(pow(Mh,3,n))
  bp=b"".join(L2B(v,16) for v in Hn+Hc)
  aN = secrets.token_bytes(12); ac = AES.new(k0, AES.MODE_GCM, nonce=aN); aC, aT = ac.encrypt_and_digest(bp)
  Kw = hashlib.sha256(s1).digest()[:16]
  while True:
      p=getPrime(128);q=getPrime(128);nw=p*q;pw=(p-1)*(q-1)
      dw=secrets.randbelow(int(nw**0.23)+2)
      if dw<2 or math.gcd(dw,pw)!=1:continue
      ew=inverse(dw,pw);break
  Gk = secrets.token_bytes(16); GN = secrets.token_bytes(12)
  LT = [32,30,26,24]; LS2 = secrets.randbits(32)|(1<<31)
  def lb():
      global LS2;b=LS2&1;fb=0
      for t in LT:fb^=(LS2>>(t-1))&1
      LS2=(LS2>>1)|(fb<<31);return b
  def lB(n):
      v=0
      for _ in range(n*8):v=(v<<1)|lb()
      return v.to_bytes(n,'big')
  lf = lB(8);kL = lB(16)
  P1 = (b"TYPHON::SESSION::v6.0::ts=1724457600::algo=ECDSA::status=OK::").ljust(80,b'\x00')
  P2 = lf + secrets.token_bytes(72)
  g1 = AES.new(Gk,AES.MODE_GCM,nonce=GN);C1,T1=g1.encrypt_and_digest(P1)
  g2 = AES.new(Gk,AES.MODE_GCM,nonce=GN);C2,T2=g2.encrypt_and_digest(P2)
  wc = pow(B2L(Gk),ew,nw)
  gd = json.dumps({"nw":nw,"ew":ew,"wc":wc,"gn":GN.hex(),"c1":C1.hex(),"t1":T1.hex(),"c2":C2.hex(),"t2":T2.hex(),"p1":P1.hex()}).encode()
  gN = secrets.token_bytes(12);gc = AES.new(Kw, AES.MODE_GCM, nonce = gN);gC, gT = gc.encrypt_and_digest(gd)
  ```
* Để khôi phục được **kL**, ta cần phải khôi phục được **lf** dùng để làm trạng thái khởi đầu của LFSR, sinh ra **kL**
* Để khôi phục được **lf**, ta cần khôi phục được **P2**
* Để khôi phục được **P2**, ta cần biết **P1, C1, C2**
* Để biết được **P1, C1, C2**, ta cần khôi phục được **s1** (sinh ra **Kw**)
* Để khôi phục được **s1**, ta cần phải khôi phục được **k0**
* Để khôi phục được **k0**, ta cần khôi phục được tham số **LCG**, sau đó tính được **x5**

###### 3.1.3. Exploit chain

* Ta dựa vào list **out**, gồm 5 số giả ngẫu nhiên liên tiếp từ **LCG** của challenges.

$$
\begin{aligned} 
  x_0 &\equiv (a \cdot \text{seed} + c) \pmod p \\ 
  x_1 &\equiv (a \cdot x_0 + c) \pmod p \\ 
  x_2 &\equiv (a \cdot x_1 + c) \pmod p \\ 
  x_3 &\equiv (a \cdot x_2 + c) \pmod p \\ 
  x_4 &\equiv (a \cdot x_3 + c) \pmod p 
\end{aligned}
$$

* Ta đặt:

$$
\begin{aligned}
  d_1 &\equiv x_1 - x_0 \pmod p \\
  d_2 &\equiv x_2 - x_1 \pmod p
\end{aligned}
$$

* Khi đó, **a, c** khôi phục lại được bằng cách:

$$
\begin{aligned}
  d_2 \equiv a \cdot d_1 \pmod p \to &a \equiv d_2 \cdot d_1^{-1}  \pmod p \\
  &c \equiv x_1 - x_0 \cdot a  \pmod p
\end{aligned}
$$

* Ta sinh ra **x5**, tìm được **k0**, ta giải mã được AES GCM của `α`
* Ta thu được **Hn** và **Hc**, với $e = 3$, có 3 bản mã và 3 modulus cùng 1 plaintext là **Mh** (chính là **s1**), ta dùng đòn tấn công Hastad’s Broadcast để khôi phục **s1**

$$
\begin{gathered}
c_1 \equiv M_h^3 \pmod{n_1} \\
c_2 \equiv M_h^3 \pmod{n_2} \\
c_3 \equiv M_h^3 \pmod{n_3} \\
\text{Sử dụng Định lý số dư Trung Hoa:} \\
C \equiv M_h^3 \pmod{n_1 n_2 n_3} \\
\text{Vì } M_h^3 < n_1 n_2 n_3 \text{ nên } C = M_h^3\text{, khai căn bậc 3 trên } \mathbb{Z} \text{ thu được } M_h
\end{gathered}
$$

* Ta khôi phục được **s1**, ta giải mã AES GCM của `γ`
* Bởi vì **C1, C2** mã hóa chung key và nonce, nên keystream (KS) sinh ra là giống nhau.
* $P_2 = P_1 \oplus C_1 \oplus C_2 = P_1 \oplus P_1 \oplus KS \oplus P_2 \oplus KS = P_2$
* Ta lấy 8 bytes đầu tiên của $P_2$ là khôi phục được **lf**.
* Sau đó, ta chỉ cần sinh thêm 20 bytes, từ trạng thái **lf[32:],** sau đó, bỏ đi 4 bytes đầu tiên bởi vì nó chính là bytes trạng thái **lf[32:]**, 16 bytes còn lại là **kL**

##### 3.2. Khôi phục kP (`δ`)

###### 3.2.1. Nền tảng cốt lõi

* Tấn công Pohlig–Hellman khi modulus $p$ là 1 số nguyên tố có $p - 1$ trơn
  * Bài tham khảo: **Very Smooth - Hard - PicoCTF** - [Link bài](https://learn.cylabacademy.org/library?page=6&category=2) - [Write-up](../../../../PicoCTF/Hard/Very_Smooth/write-up.md)
  * Method log sagemath có sẵn tấn công Pohlig–Hellman.

###### 3.2.2. Phân tích lỗ hỗng

* ```Python
  PP = 10743968325151313008582423583445398294547657746978337143459014709152351170902581
  PG = 2;Px = secrets.randbelow(1<<128); PH = pow(PG, Px, PP);kP = L2B(Px, 16)
  pd = json.dumps({"ph_p":PP,"ph_g":PG,"ph_h":PH}).encode()
  pN = secrets.token_bytes(12);pc = AES.new(kL, AES.MODE_GCM, nonce=pN); pC, pT = pc.encrypt_and_digest(pd)
  KE = hashlib.sha256(kP).digest()[:16]
  ```
* Có **kL**, ta giải mã AES GCM của `δ`
* Để khôi phục được **kP**, ta cần biết **Px**

###### 3.2.3. Exploit chain

* **PP** là 1 số nguyên tố có **PP - 1** trơn, ta gọi sagemath, tính log để tìm lại **Px**, sau đó tính được **kP**

##### 3.3. Khôi phục kS (`ζ`)

###### 3.3.1. Nền tảng cốt lõi

* Biết cách thực hiện length extension attack trên các hàm hash có cấu trúc Merkle–Damgård
  * Bài tham khảo: **Textbook-HMAC - Gold 4 - Dreamhack** - [Link bài](https://dreamhack.io/wargame/challenges/1125) - [Write-up](../../../../Dreamhack/Wargame/Gold/Textbook-HMAC/write-up.md)
  * Ta dùng hashpumpy hoặc [repo](https://github.com/stephenbradshaw/hlextend) này để thực hiện length extension attack, tính signature mới.

###### 3.3.2. Phân tích lỗ hỗng

```Python
SS = secrets.token_bytes(32); SM = b"svc=typhon::uid=observer::op=read"
Sm = hashlib.sha256(SS + SM).hexdigest(); Se = b"::uid=root::op=exec"
fM = sha_ext(Sm, len(SS), SM, Se)
assert fM == hashlib.sha256(SS + SM + sp(len(SS) + len(SM)) + Se).digest()
kS = fM[:16]
zd = json.dumps({"sha_mac":Sm,"sha_msg":SM.hex(),"secret_len":len(SS)}).encode()
zN = secrets.token_bytes(12); zc = AES.new(KE, AES.MODE_GCM, nonce=zN); zC, zT = zc.encrypt_and_digest(zd)
```

* Ta có **kP**, ta tính được **KE**, ta giải mã AES GCM của `ζ`
* **fM** chính là signature mới sau khi nối thêm payload là **Se**

###### 3.3.3. Exploit chain

* Ta thực hiện length extension attack với secret_len trong file json, ta tính được signature mới, sau đó trích xuất 16 bytes đầu của signature mới là ta thu được **kS**

##### 3.4. Khôi phục key_cc (`η`)

###### 3.4.1. Nền tảng cốt lõi

* Đơn giản là **key_cc** nằm công khai, ta đọc hiểu luồng code là thu thập được.

###### 3.4.2. Phân tích lỗ hỗng

```Python
Ke = hashlib.sha256(kS).digest()[:16]
key_cc = secrets.token_bytes(16)
def make_cc_log(kb):
    hosts=["ws-alpha","ws-bravo","ws-charlie","ws-delta","ws-echo","ws-foxtrot","ws-golf","ws-hotel",
           "ws-india","ws-juliet","ws-kilo","ws-lima","ws-mike","ws-november","ws-oscar","ws-papa"]
    lines=[]
    base_ts=1724457600
    for i,b in enumerate(kb):
        ts=base_ts+i*secrets.randbelow(300)+10
        h=hosts[i%len(hosts)]
        noise_a=secrets.randbelow(65535)
        noise_b=secrets.randbelow(65535)
        lines.append(f"{ts} BEACON #{b} {h} 192.0.2.{secrets.randbelow(200)+10}:{noise_a} -> 198.51.100.{secrets.randbelow(50)+1}:{noise_b} RTT={secrets.randbelow(900)+10}ms")
    extra=[]
    for _ in range(8):
        ts=base_ts+secrets.randbelow(5000)+5000
        h=hosts[secrets.randbelow(len(hosts))]
        extra.append(f"{ts} KEEPALIVE {h} 192.0.2.{secrets.randbelow(200)+10} -> 203.0.113.{secrets.randbelow(50)+1}")
    import random; random.seed(42)
    all_lines=lines+extra; random.shuffle(all_lines)
    header=f"TYPHON C2 SESSION LOG — {secrets.token_hex(8).upper()}\nGENERATED: {base_ts}\n---\n"
    return (header+"\n".join(all_lines)).encode()
cc_plain = make_cc_log(key_cc)
import re
beacons = re.findall(r'BEACON #(\d+)',cc_plain.decode())
beacons_sorted = [int(x) for x in beacons]
assert len(beacons_sorted) == 16
etaK_enc = secrets.token_bytes(12)
etaC = AES.new(Ke,AES.MODE_GCM,nonce=etaK_enc)
ccC,ccT = etaC.encrypt_and_digest(cc_plain)
```

* Ta có **kS**, ta tính được **Ke**, ta giải mã AES GCM của **`η`**, lấy được **cc_plain**
* Ta biết chính xác $seed = 42$, nên ta có thể biết được *shuffle* trộn các khối BEACON với các khối noise như nào.

###### 3.4.3. Exploit chain

* Ta chỉ cần đảo ngược *shuffle*, sau đó trích xuất từng bytes trong các khối BEACON tại `b` là được, ![1797709968048](image/write-up/1797709968048.png)
* Ta có thể tái sử dụng lệnh `findall` của file chall để khôi phục **key_cc**

##### 3.5. Khôi phục key_rat (`θ`)

###### 3.5.1. Nền tảng cốt lõi

* Đơn giản là **key_rat** cũng nằm công khai, ta đọc hiểu luồng code là thu thập được.

###### 3.5.2. Phân tích lỗ hỗng

* ```Python
  Kcc=hashlib.sha256(key_cc).digest()[:16]
  key_rat=secrets.token_bytes(16)
  def make_rat_config(kb):
      modules=[]
      mnames=["keylogger","screencap","filegrab","shellexec","clipboard","browser_stealer",
              "credential_dump","network_scan","lateral_move","persistence","exfil","c2_rotate",
              "av_evasion","process_inject","memory_scan","log_wipe"]
      for i,b in enumerate(kb):
          modules.append({
              "name":mnames[i%len(mnames)],
              "enabled":bool(secrets.randbits(1)),
              "interval":b,
              "timeout":secrets.randbelow(300)+10,
              "retry":secrets.randbelow(5)+1,
              "params":{"depth":secrets.randbelow(4)+1,"silent":bool(secrets.randbits(1))}
          })
      noise_modules=[]
      for _ in range(6):
          noise_modules.append({
              "name":f"mod_{secrets.token_hex(3)}",
              "enabled":False,
              "interval":secrets.randbelow(256),
              "timeout":secrets.randbelow(300)+10,
              "retry":secrets.randbelow(5)+1
          })
      import random; rng=random.Random(0); all_mods=modules+noise_modules; rng.shuffle(all_mods)
      cfg={
          "schema":"rat-config-v3",
          "build":secrets.token_hex(8),
          "target":"x64-windows",
          "mutex":f"Global\\{secrets.token_hex(8)}",
          "c2":{"host":"192.0.2.1","port":secrets.randbelow(60000)+1024,"proto":"tcp"},
          "crypto":{"algo":"aes256","keyex":"dh2048","cert_pin":secrets.token_hex(32)},
          "modules":all_mods,
          "checksum":hashlib.sha256(json.dumps(all_mods).encode()).hexdigest()
      }
      return json.dumps(cfg,indent=2).encode()
  rat_plain=make_rat_config(key_rat)
  ratdata=json.loads(rat_plain)
  mnames_order=["keylogger","screencap","filegrab","shellexec","clipboard","browser_stealer",
                "credential_dump","network_scan","lateral_move","persistence","exfil","c2_rotate",
                "av_evasion","process_inject","memory_scan","log_wipe"]
  extracted_rat=[]
  for mn in mnames_order:
      for m in ratdata["modules"]:
          if m["name"]==mn:extracted_rat.append(m["interval"]);break
  assert bytes(extracted_rat)==key_rat,f"{bytes(extracted_rat).hex()} != {key_rat.hex()}"
  thetaN=secrets.token_bytes(12);thetaC_=AES.new(Kcc,AES.MODE_GCM,nonce=thetaN)
  ratC,ratT=thetaC_.encrypt_and_digest(rat_plain)
  ```
* Ta có **key_cc**, ta tính được **Kcc**, ta giải mã AES GCM của `θ`
* Tương tự **key_cc**, thậm chí còn nhanh hơn khi ta có thể để ý dòng assert gần cuối.
* ```Python
  mnames_order=["keylogger","screencap","filegrab","shellexec","clipboard","browser_stealer",
                "credential_dump","network_scan","lateral_move","persistence","exfil","c2_rotate",
                "av_evasion","process_inject","memory_scan","log_wipe"]
  extracted_rat=[]
  for mn in mnames_order:
      for m in ratdata["modules"]:
          if m["name"]==mn:extracted_rat.append(m["interval"]);break
  assert bytes(extracted_rat)==key_rat,f"{bytes(extracted_rat).hex()} != {key_rat.hex()}"
  ```
* Ta chỉ cần copy paste đoạn này vào chương trình và chạy, ta sẽ thu được **key_rat = bytes(extracted_rat)**

###### 3.5.3. Exploit chain

* Copy paste đoạn code trên vào chạy tìm ra **extracted_rat**, sau đó **key_rat = bytes(extracted_rat)**

##### 3.6. Khôi phục key_bd (`ι, κ`)

###### 3.6.1. Nền tảng cốt lõi

* Hidden Number Problem , Kannan's Embedding (Lattices).
  * Bài tham khảo: **No Random, No Bias - Cryptohack** - [Link bài](<https://cryptohack.org/challenges/ecc/#:~:text=%C2%B7%2021%20Solutions-,No%20Random%2C%20No%20Bias,-120%20pts%20%C2%B7>) - [Write-up](../../../../Cryptohack/Challenges/Elliptic_Curves/No_Random_No_Bias/write-up.md)
* Kannan's Embedding.
  * Bài tham khảo: **Noise Cheap - Cryptohack** - [Link bài](<https://cryptohack.org/challenges/post-quantum/#:~:text=%C2%B7%20598%20Solves-,Noise%20Cheap,-90%20pts%20%C2%B7>) - [Write-up](../../../../Cryptohack/Challenges/Lattices/Noise_Cheap/write-up.md)
* Boneh–Durfee Attack
  * Bài tham khảo: **Everything is Still Big - Cryptohack** - [Link bài](<https://cryptohack.org/challenges/rsa/#:~:text=Everything%20is%20Still%20Big>) - [Write-up](../../../../Cryptohack/Challenges/RSA/Everything_is_Still_Big/write-up.md)

###### 3.6.2. Phân tích lỗ hỗng

* ```Python
  Krat=hashlib.sha256(key_rat).digest()[:16]
  de=secrets.randbelow(EN);Qe=_mul(de,(EGx,EGy))
  TX=[]
  for i in range(40):
      msg=f"TX_{i:04d}::{secrets.token_hex(8)}".encode()
      z=int.from_bytes(hashlib.sha256(msg).digest(),'big')%EN
      k=secrets.randbelow(1<<128)
      Rx,_=_mul(k,(EGx,EGy));r=Rx%EN;s=pow(k,-1,EN)*(z+de*r)%EN
      TX.append((r,s,z))
  tb=b"".join(r.to_bytes(32,'big')+s.to_bytes(32,'big')+z.to_bytes(32,'big') for r,s,z in TX)
  tN2=secrets.token_bytes(12);tc2=AES.new(kS,AES.MODE_GCM,nonce=tN2);tC2,tT2=tc2.encrypt_and_digest(tb)
  to2=json.dumps({"sha_mac":Sm,"sha_msg":SM.hex(),"secret_len":len(SS),"tx_nonce":tN2.hex(),"tx_ct":tC2.hex(),"tx_tag":tT2.hex()}).encode()
  to2N=secrets.token_bytes(12);to2c=AES.new(Krat,AES.MODE_GCM,nonce=to2N);to2C,to2T=to2c.encrypt_and_digest(to2)
  K_ec=hashlib.sha256(L2B(de,32)).digest()[:16]
  while True:
      p_bd=getPrime(256);q_bd=getPrime(256);n_bd=p_bd*q_bd;phi_bd=(p_bd-1)*(q_bd-1)
      d_bd=secrets.randbelow(int(n_bd**0.27))
      if d_bd<3 or math.gcd(d_bd,phi_bd)!=1:continue
      e_bd=inverse(d_bd,phi_bd)
      if e_bd<n_bd//2:continue
      break
  bd_msg=secrets.token_bytes(16)
  bd_enc=pow(B2L(bd_msg),e_bd,n_bd)
  key_bd=hashlib.sha256(bd_msg).digest()[:16]
  kd=json.dumps({"n":n_bd,"e":e_bd,"c":bd_enc}).encode()
  kdN=secrets.token_bytes(12);kdc=AES.new(K_ec,AES.MODE_GCM,nonce=kdN);kdC,kdT=kdc.encrypt_and_digest(kd)
  ```
* Để khôi phục được **key_bd**, ta cần khôi phục **bd_msg**
* Để khôi phục được **bd_msg**, ta cần **de** để tính ra **K_ec**, giải mã AES GCM lấy được json file
* Để tìm được **de**, ta dựa vào 40 signature `(r, s, z)` *ECDSA* để khôi phục **de**

###### 3.6.3. Exploit chain

* Ta có **key_rat**, ta tính được **Krat**, ta giải mã AES GCM của `ι`
* Ta tiếp tục giải mã AES GCM **tx_ct** bằng key là **kS**, thu được các cặp **(r, s, z)** nối vào nhau, ta tách ra.
* Ta tuyến tính hóa phương trình chữ ký *ECDSA.*
* Đường cong  được sử dụng là *secp256k1*, thông tin bao gồm:

  * Bậc đường cong: $n = EN$
  * Số lượng signature: $m = 40$
  * Điều kiện đi kèm: **$0 \le k_i < B = 2^{128}$**

$$
\begin{gathered}
  s_i \equiv k_i^{-1}(z_i + d_e \cdot r_i) \pmod n \\
  \text{Nhân 2 vế với }k_i \cdot s_i^{-1} \pmod n \text{ để cô lập ẩn nhỏ }k_i \\
  k_i \equiv \underbrace{(r_i s_i^{-1} \bmod n)}_{t_i} \cdot d_e + \underbrace{(z_i s_i^{-1} \bmod n)}_{u_i} \pmod n \\
  \text{Chuyển về đẳng thức trên tập số nguyên }\mathbb{Z} \text{ bằng các thương số } q_i \in \mathbb{Z}: \\
  q_i \cdot n + d_e \cdot t_i + 1 \cdot u_i = k_i \qquad (i = 0, 1, \dots, m - 1)
\end{gathered}
$$

* Dựng ma trận cơ sở $(m + 2) \cdot (m + 2)$ theo Kannan's Embedding, đặt trọng số cân bằng cột **$W_d = \frac{B}{n}$**

$$
M = \begin{pmatrix} n & 0 & \cdots & 0 & 0 & 0 \\
  0 & n & \cdots & 0 & 0 & 0 \\
  \vdots & \vdots & \ddots & \vdots & \vdots & \vdots \\
  0 & 0 & \cdots & n & 0 & 0 \\
  t_0 & t_1 & \cdots & t_{m-1} & B/n & 0 \\
  u_0 & u_1 & \cdots & u_{m-1} & 0 & B 
\end{pmatrix}
$$

* Khi nhân tổ hợp nguyên **$\vec{c} = (q_0, q_1, \dots, q_{m-1}, d_e, 1)$** vào bên trái ma trận **$M$**, ta thu được vector mục tiêu thuộc mạng **$\mathcal{L}(M)$**:

$$
\vec{v} = \vec{c} \cdot M = \left(k_0,\; k_1,\; \dots,\; k_{m-1},\; d_e \cdot \frac{B}{n},\; B\right)
$$

* Mọi tọa độ của **$\vec{v}$** đều bị chặn trên bởi **$B = 2^{128}$**, chuẩn Euclid của nó là **$\Vert{}\vec{v}\Vert{} \le \sqrt{m + 2} \cdot B$**, nhỏ hơn ngưỡng Gaussian Heuristic của mạng **$\mathcal{L}(M)$** rất nhiều, nên các vector sinh ra sẽ ngắn bất thường, ta quét từng vector ngắn nhất có trong mạng cơ sở sau khi rút gọn bằng `LLL`. $d_e = \text{row}[-2] \cdot \frac{n}{B} \pmod n$, kiểm chứng từng $d_e$ bằng cách lấy $d_e$ nhân với điểm sinh $G$, so sánh với public_key, nếu giống nhau, ta khôi phục được **de**
* Ta giải mã AES GCM của `κ`
* Trong vòng lặp while, ta có thể thấy:

  * ```Python
    while True:
        p_bd=getPrime(256);q_bd=getPrime(256);n_bd=p_bd*q_bd;phi_bd=(p_bd-1)*(q_bd-1)
        d_bd=secrets.randbelow(int(n_bd**0.27))
        if d_bd<3 or math.gcd(d_bd,phi_bd)!=1:continue
        e_bd=inverse(d_bd,phi_bd)
        if e_bd<n_bd//2:continue
        break
    ```
* $d_{bd} < N^{0.27}$
* Ta dùng Boneh–Durfee Attack để khôi phục lại được $d_{bd}$
* Có $d_{bd}$, ta giải mã RSA, thu được **bd_msg**, khi đó ta khôi phục lại được **key_bd**

##### 3.7. Khôi phục key_cop (`λ`)

###### 3.7.1. Nền tảng cốt lõi

* Tìm nghiệm nhỏ bằng Định lý coppersmith. Khôi phục $p$ khi biết được 1 nửa số bit cao của $p$
  * Bài tham khảo: **corrupt-key-1 - Hard - PicoCTF** - [Link bài](https://learn.cylabacademy.org/library?page=6&category=2) - [Write-up](../../../../PicoCTF/Hard/corrupt-key-1/write-up.md)

###### 3.7.2. Phân tích lỗ hỗng

* ```Python
  p_cop=getPrime(256);q_cop=getPrime(256);n_cop=p_cop*q_cop;e_cop=65537
  p_top=p_cop>>(256//2)
  ld=json.dumps({"n":n_cop,"e":e_cop,"p_top":p_top,"p_bits":256,"known_bits":128}).encode()
  ldN=secrets.token_bytes(12);ldc=AES.new(key_bd,AES.MODE_GCM,nonce=ldN);ldC,ldT=ldc.encrypt_and_digest(ld)
  key_cop=hashlib.sha256(L2B(p_cop,32)).digest()[:16]
  ```
* Ta có được **key_bd**, ta giải mã AES GCM của `λ`
* Ta biết được 1 nửa số bit cao của $p_{cop}$
* Để tìm được **key_cop**, ta cần tìm được **p_cop**

###### 3.7.3. Exploit chain

* Ta lập hệ phương trình tổng quát

$$
f = (p_{top} << 128) + x \pmod {p_{cop}}
$$

* Để **small_roots** hoạt động hiệu quả, và nghiệm nhỏ (là phần còn lại của $p$) hội tụ đủ, ta quét cạn vài bit cao của $p_{top}$, ở đây là 4 bit cao nhất của $x$ nằm sau $p_{top}$. Ta khôi phục được $p_{cop}$
* Khi đó, ta tính được **key_cop**

##### 3.8. Final:

* Ta khôi phục được đầy đủ **MASTER** key, ta giải mã AES GCM ciphertext cuối cùng và nhận cờ.
* Script: [Đọc](Solve-personal.py)
* ```
  CSCV2026{typh0n_LCG_h4st4d_w13n3r_LFSR_PH_SHA_C2log_RAT_ECDSA_BD_Coppersm1th}
  ```
