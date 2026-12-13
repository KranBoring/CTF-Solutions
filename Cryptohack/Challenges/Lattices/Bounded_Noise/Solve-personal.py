#!/usr/bin/env python3
from __future__ import annotations

from ast import literal_eval
from json import load

from Crypto.Util.number import long_to_bytes
from sage.all import GF, Matrix, PolynomialRing, Sequence, vector

Q = 0x10001


def solve_arora_ge(A, b, F):
    """Tuyến tính hóa hệ đa thức triệt tiêu nhiễu trên GF(q) bằng PolynomialRing + Sequence."""
    n = A.ncols()

    # TODO 1: Khởi tạo vành đa thức R trên F với n biến ẩn s_0..s_{n-1}
    # và tạo vector biến s_vars = vector(R, R.gens())
    R = PolynomialRing(F, names=','.join(f's{i}' for i in range(n)))
    s_vars = R.gens()

    # TODO 2: Biểu diễn vector nhiễu e_poly = b - A * s trên vành R
    # Gợi ý: nâng kiểu A, b sang R bằng A.change_ring(R) và vector(R, b)
    e_poly = ...

    # TODO 3: Tạo danh sách đa thức eqs từ đa thức triệt tiêu P(e_i) = 0
    eqs = [...]

    # TODO 4: Rút ma trận hệ số M và danh sách đơn thức monos bằng Sequence(eqs)
    # dùng .coefficients_monomials(sparse=False)
    M, monos = ...
    monos_list = monos.list()

    # TODO 5: Kiểm tra số chiều của không gian hạt nhân phải K = M.right_kernel()
    # (kỳ vọng K.dimension() == 1 vì nghiệm chuẩn hóa theo đơn thức hằng 1 là duy nhất)
    K = ...
    basis_vec = ...

    # TODO 6: Tìm chỉ số của đơn thức hằng R(1) trong monos_list,
    # chia basis_vec cho tọa độ đó để chuẩn hóa hằng số về 1
    idx_one = ...
    sol = ...

    # TODO 7: Tra chỉ số từng biến trong s_vars trên monos_list để trích vector s thuộc F^n
    s = vector(F, [...])
    return s


def main() -> None:
    with open("output.txt") as f:
        data = load(f)

    F = GF(Q)
    A = Matrix(F, literal_eval(data["A"]))
    b = vector(F, literal_eval(data["b"]))

    s = solve_arora_ge(A, b, F)

    # TODO 8: Kiểm chứng lại e = b - A * s chỉ chứa {0, 1},
    # rồi đổi s từ hệ cơ số Q (little-endian) sang số nguyên và long_to_bytes
    flag = ...
    print(flag)


if __name__ == "__main__":
    main()