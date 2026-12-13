from Crypto.Util.number import bytes_to_long

A = 2**216
B = 3**137
p = A*B - 1

F.<i> = GF(p**2, modulus=[1, 0, 1])
E = EllipticCurve(F, [0, 6, 0, 1, 0])

P, Q = E.torsion_basis(A)
m = bytes_to_long(b"x3c{???????????????????}")

R = P + m*Q
phi = E.isogeny(R, algorithm="factored", model="montgomery")

X = 256*E.torsion_basis(A)[0] + E.torsion_basis(B)[0]
phi_X = phi(X)

print(f"P = E{P.xy()}")
print(f"Q = E{Q.xy()}")
print(f"phi_X = {phi_X.xy()}")