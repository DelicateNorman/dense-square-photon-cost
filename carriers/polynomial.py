"""Certify the two rotation coefficients using exact polynomial integrals."""

from math import factorial
from sympy import Rational as Q, Poly
from sympy.abc import x


def atan(q, count):
    return sum((-1) ** i * q ** (2 * i + 1) / (2 * i + 1) for i in range(count))


pi0, pi1 = Q("3.14159265358979323846"), Q("3.14159265358979323847")
assert pi0 < 16 * atan(Q(1, 5), 16) - 4 * atan(Q(1, 239), 5)
assert pi1 > 16 * atan(Q(1, 5), 17) - 4 * atan(Q(1, 239), 4)
rt0, rt1 = Q("1.41421356237309504880"), Q("1.41421356237309504881")
assert rt0**2 < 2 < rt1**2
eta = Q(7, 20)
one = Poly(1, x, domain="QQ")
u = Poly(x, x, domain="QQ")
angle = eta * (1 - 2 * u)


def series(arg, odd, up):
    return sum(
        (-1) ** j * arg ** (2 * j + odd) * Q(1, factorial(2 * j + odd))
        for j in range(8 + int(up))
    )


def integral(poly):
    anti = poly.integrate()
    return anti.eval(Q(1, 2)) - anti.eval(0)


def bounds(up):
    # All products inside the integrals are of nonnegative factors.
    p, q = (pi1, pi0) if up else (pi0, pi1)
    z, y = (rt1, rt0) if up else (rt0, rt1)
    a = series(p * u * Q(1, 2), 1, up)
    b = series(q * u * Q(1, 2), 0, up)
    s = series(angle, 1, up)
    dc = one - series(angle, 0, not up)
    d = p / 16 - eta / (2 * z) + (5 - 2 / p) * eta**2 / (4 * q)
    h = p / 4 - 2 / p
    for sign in (1, -1):
        A, B = (a, b) if sign == 1 else (0 * one, one)
        far = A * s * (1 / y) + B * dc * Q(1, 2)
        d += 4 * p * integral(far**2)
        h += 4 * p * integral((Q(1, 2) - sign * u) * (B**2 * dc + z * A * B * s))
    return d, h


d0, h0 = bounds(False)
d1, h1 = bounds(True)
assert Q("0.12828168881294") < d0 < d1 < Q("0.12828168881295")
assert Q("0.36736066239735") < h0 < h1 < Q("0.36736066239736")
print("proved 0.12828168881294 < constant < 0.12828168881295")
print("proved 0.36736066239735 < position coefficient < 0.36736066239736")
coarse = (
    pi1 / 16
    - eta / (2 * rt1)
    + (5 - 2 / pi1) * eta**2 / (4 * pi0)
    + pi1**3 * eta**2 / 480
    + pi1**2 * eta**3 / (80 * rt0)
    + pi1 * eta**4 / 20
)
assert d1 < coarse < Q("0.1292")
assert 4 * pi1 / 120 + 40 * 256 / Q(120**2) < 1
assert pi0 / 2 - 2 * Q(26, 100) > 1 and Q(26, 100) - Q(26, 100) ** 3 / 6 > Q(1, 4)
print("coarse estimate, angle and width thresholds passed")
