#!/usr/bin/env python3
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from itertools import chain, compress
from math import isqrt
import os
import time

from gmpy2 import is_prime as gmp_is_prime, mpz, powmod
from more_itertools import divide

ABC = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_?"
Q = 2**61 - 1

R = [
    1036182377, 1405498356, 2115679018, 752443656, 423730103, 738378143,
    442125482, 706709456, 980890265, 1893918960, 1190242741, 1385369266,
    1113024581, 2072195438, 1699522613, 1438799905, 2041562354, 1080091113,
    144134693, 1896581707, 566001744, 1982140538, 1998350593, 231737096,
    633523483, 1578160201, 1456960107, 583147965, 988228035, 1764398567,
    2051073502, 1505964262, 316190723, 295928219, 1215253095, 1900362678,
    1987017471, 1237121111, 1950996584, 1351888025, 530141261, 479000117,
    1862527042, 1756093654, 1426722069, 2111165891, 575857936, 822161119,
    1733894183, 165645654, 2044592331, 1519300105, 278947752, 591384501,
    1154868727, 1369507734, 434845390, 2064613112, 2026156844, 1048815173,
    1629125065, 561156164, 868879497, 209116593, 1692179620, 842117359,
    2137462850, 1641208490, 1280605992, 861946073, 1665302963, 891035250,
    924734549, 2050273358, 1644509262, 2131734870, 1756101956, 2071684105,
    1983420998, 1431526225, 1894981344, 1718196255, 577509388, 1590720716,
    1606632, 447088588, 314100536, 789221387, 1470864136, 1789219916,
    692653154, 578331924, 135137324, 298426029, 1587534054, 686616308,
    1769042963, 796663458, 1564299064, 1867064960, 978345746, 1575117476,
    725363515, 2136284389, 443019841, 1493074542, 743487611, 1760882338,
    1652780375, 1571744957, 1412471341, 1909670232, 76178248, 839579170,
    914605358, 1181134640, 2112622584, 1173700846, 1993585877, 1570436281,
    1905577285, 983935083, 20498139, 1487288524, 153433834, 586672024,
    1352780491, 530715330, 1330700097, 1209460459, 886949962, 803939609,
    346393533, 651157768, 1187304977, 1171714696, 1748995184, 1760697737,
    463746910, 1310750978, 322761138, 1603041597, 1558996063, 630696876,
    598363381, 681808696, 1962280888, 1198763224, 550436654, 205625151,
    737114581, 487598101, 2042754441, 787181079, 1067080711, 307093059,
    1421096176, 941964465, 1173975163, 424370499, 250865972, 692270584,
    1207858060, 1592079221, 518698102, 2031467298, 663643300, 144941235,
    42123990, 1991942608, 129634041, 1248782183, 1467471847, 1363399769,
    1956060248, 2116520052, 1428673719, 1929266418,
]

LOW = -200_000
HIGH = 200_000
SIZE = HIGH - LOW + 1
SIEVE_LIMIT = 10_000_000

_WORKER_A: mpz = mpz(0)
_TWO: mpz = mpz(2)


def _worker_init() -> None:
    global _WORKER_A
    _WORKER_A = mpz(1337) * (mpz(0x1337) ** 1337)


def _sieve_small_primes(limit: int) -> list[int]:
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if is_p[p]:
            is_p[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return list(compress(range(limit + 1), is_p))


def _sieve_candidates(limit: int = SIEVE_LIMIT) -> list[int]:
    primes = _sieve_small_primes(limit)
    alive = bytearray(b"\x01") * SIZE

    for p in primes:
        start = (-(1337 * pow(0x1337, 1337, p) + LOW)) % p
        if start >= SIZE:
            continue
        if p >= SIZE:
            alive[start] = 0
        else:
            alive[start : SIZE : p] = b"\x00" * ((SIZE - 1 - start) // p + 1)

    return list(compress(range(LOW, HIGH + 1), alive))


def _check_chunk(offsets: list[int]) -> list[int]:
    a = _WORKER_A
    two = _TWO
    found: list[int] = []
    for c in offsets:
        n = a + c
        if powmod(two, n - 1, n) == 1 and gmp_is_prime(n):
            found.append(c)
    return found


def collect(max_workers: int | None = None) -> list[int]:
    t0 = time.perf_counter()
    survivors = _sieve_candidates()
    t1 = time.perf_counter()
    print(f"[+] Sieve <= {SIEVE_LIMIT:,}: {len(survivors):,} ứng viên còn lại ({t1 - t0:.2f}s)")

    workers = max_workers or max(1, (os.cpu_count() or 4) - 2)
    chunks = [list(part) for part in divide(workers * 4, survivors)]
    print(f"[+] Kiểm tra PRP bằng gmpy2 trên {workers} tiến trình...")

    with ProcessPoolExecutor(max_workers=workers, initializer=_worker_init) as pool:
        primes_c = sorted(chain.from_iterable(pool.map(_check_chunk, chunks)))

    t2 = time.perf_counter()
    print(f"[+] Tìm thấy {len(primes_c)} số nguyên tố trong {t2 - t1:.2f}s (tổng {t2 - t0:.2f}s)")
    return primes_c


def mix(s: list[int]) -> str:
    s = sorted(s)
    g = [0] * len(s)
    for i in range(1, len(s) - 1):
        left = (s[i] - s[i - 1]) // 2
        right = (s[i + 1] - s[i]) // 2
        g[i] = (left + 3 * right + 5 * i) % 64
    out: list[str] = []
    m = len(s) - 2
    for x in R:
        h = 0
        for c in s:
            h = (h * x + c) % Q
        i = 1 + h % m
        j = 1 + (h // m) % m
        out.append(ABC[(g[i] + 17 * g[j]) % 64])
    return "".join(out)


def main() -> None:
    s = collect(max_workers=14)
    print("DH{" + mix(s) + "}")


if __name__ == "__main__":
    main()