from sage.all import (
    EllipticCurve,
    GF,
    Matrix,
    PolynomialRing,
    ZZ,
    is_prime,
)


def get_bls12_381_params():
    """Khởi tạo tham số đường cong BLS12-381 G1 khớp với gnark-crypto."""
    # Tham số sinh z = -0xd201000000010000 của BLS12-381
    z = -0xd201000000010000
    p = (z - 1) ** 2 * (z**4 - z**2 + 1) // 3 + z
    r = z**4 - z**2 + 1
    assert is_prime(p) and is_prime(r)

    Fp = GF(p)
    Fr = GF(r)
    E = EllipticCurve(Fp, [0, 4])

    # Điểm sinh chuẩn G1 của BLS12-381
    gx = Fp(
        0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB
    )
    gy = Fp(
        0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1
    )
    G = E(gx, gy)
    assert r * G == E(0)

    # Căn bậc 3 của đơn vị omega (mod p) và trị riêng GLV lambda (mod r)
    # Trong gnark: phi(x, y) = (omega * x, y) = [lambda](x, y)
    omegas = [w for w in Fp(1).nth_root(3, all=True) if w != 1]
    lambdas = [l for l in Fr(1).nth_root(3, all=True) if l != 1]

    omega, lam = None, None
    for w in omegas:
        phi_G = E(w * gx, gy)
        for l in lambdas:
            if int(l) * G == phi_G:
                omega = int(w)
                lam = int(l)
                break

    # Tìm cơ sở rút gọn của mạng GLV: u + v * lam == 0 (mod r)
    L = Matrix(ZZ, [[r, 0], [lam, 1]]).LLL()
    return p, r, E, G, omega, lam, L


def solve_fake_slope(p: int, Tx: int, Ty: int, a: int, b: int) -> list[int]:
    """Giải đa thức bậc 4 trên GF(p) để tìm hệ số góc giả mu."""
    Fp = GF(p)
    R = PolynomialRing(Fp, "mu")
    mu = R.gen()

    Tx, Ty, a, b = Fp(Tx), Fp(Ty), Fp(a), Fp(b)
    Qx = mu**2 - 2 * Tx
    Qy = -(mu**3) + 3 * Tx * mu - Ty

    poly = (Qx - a) ** 3 - (Qy + b) ** 2
    roots = [int(rt) for rt in poly.roots(multiplicities=False) if (rt**2 - 2 * Tx) != a]
    return roots


if __name__ == "__main__":
    p, r, E, G, omega, lam, glv_basis = get_bls12_381_params()
    print(f"[+] BLS12-381 p bitlen : {p.bit_length()}")
    print(f"[+] BLS12-381 r bitlen : {r.bit_length()}")
    print(f"[+] GLV omega          : {hex(omega)}")
    print(f"[+] GLV lambda         : {hex(lam)}")
    print(f"[+] GLV short basis    :\n{glv_basis}")