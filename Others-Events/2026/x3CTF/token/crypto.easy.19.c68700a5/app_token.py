#!/usr/bin/env python3

from base64 import urlsafe_b64encode, urlsafe_b64decode
from itertools import cycle
from zlib import crc32


def xor(data: bytes, key: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(data, cycle(key)))


def encode_token(data: bytes, key: bytes) -> str:
    cksum = crc32(data)
    raw = str(cksum).encode("utf8") + b"!!" + data
    return urlsafe_b64encode(xor(raw, key)).decode("utf8")


def decode_token(token: str, key: bytes) -> bytes:
    try:
        decoded = urlsafe_b64decode(token)
    except Exception:
        raise Exception("invalid base64")

    raw = xor(decoded, key)

    try:
        idx = raw.index(b"!!")
    except Exception:
        raise Exception("delimiter not found")

    try:
        cksum = int(raw[:idx])
    except Exception:
        raise Exception("checksum not numeric")

    data = raw[idx + 2 :]
    if crc32(data) != cksum:
        raise Exception("checksum mismatch")

    return data
