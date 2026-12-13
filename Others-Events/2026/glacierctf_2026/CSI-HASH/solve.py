from __future__ import annotations

BLOCK_SIZE = 32


def forge_second_preimage(challenge_msg: str) -> str:
    """Tách chuỗi 32-byte ASCII thành 2 khối 32-byte có tổng từng byte bằng challenge_msg."""
    raw = challenge_msg.encode("ascii")
    if len(raw) != BLOCK_SIZE:
        raise ValueError(f"Độ dài challenge_msg phải bằng {BLOCK_SIZE} bytes.")

    # B1[i] = 32 (' '), B2[i] = raw[i] - 32 nằm trọn trong dải ASCII in được [33..90]
    block_1 = bytes([32] * BLOCK_SIZE)
    block_2 = bytes(b - 32 for b in raw)
    forged = (block_1 + block_2).decode("ascii")

    if forged == challenge_msg:
        raise ValueError("Payload tạo ra bị trùng với challenge_msg.")
    return forged


if __name__ == "__main__":
    sample_challenge = input("Challenge: ").strip()
    print(forge_second_preimage(sample_challenge))