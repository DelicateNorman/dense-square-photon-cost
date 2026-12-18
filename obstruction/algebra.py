"""Exact algebra controls: complementary projections, minors and Fourier square."""

import sympy as s

z, w = s.symbols("z w", nonzero=True)


def star(f):
    return f.T.applyfunc(
        lambda a: s.cancel(a.subs({z: 1 / z, w: 1 / w}, simultaneous=True))
    )


def reduce(m):
    return m.applyfunc(s.cancel)


def curv(h):
    # Logarithmic derivatives; both factors of 2 pi i are suppressed.
    t = z * h.diff(z)
    y = w * h.diff(w)
    return s.expand(s.trace(h * (t * y - y * t)))


def determinant(h):
    pairs = [(0, 1), (0, 2), (1, 2)]
    return reduce(s.Matrix([[h.extract(i, j).det() for j in pairs] for i in pairs]))


v = s.Matrix([(1 + z) / 2, 3 * w * (1 - z) / 10, 4 * (1 - z) / 10])
assert s.cancel((star(v) * v)[0]) == 1
line = v * star(v)
h = reduce(s.eye(3) - line)
assert reduce(h * h - h) == s.zeros(3) and s.trace(h).expand() == 2
d = determinant(h)
assert reduce(d * d - d) == s.zeros(3) and s.trace(d).expand() == 1
g = s.Matrix([4 * (1 - 1 / z) / 10, -3 * (1 - 1 / z) / (10 * w), (1 + 1 / z) / 2])
assert reduce(g * star(g) - d) == s.zeros(3)
c = curv(h)
assert c == curv(d) == -curv(line) and c != 0
assert c.coeff(z, 0).coeff(w, 0) == 0
assert reduce(h[:2, :2] ** 2 - h[:2, :2]) != s.zeros(2)
assert d[0, 0].subs(z, 1) == 0 and g[2].subs(z, 1) == 1
print("rank-two projector and determinant curvature:", c)


# Discrete orthogonality after a shift; 2x2 and support reaching order two fail.
def test(grid, width):
    modes = [(a, b) for a in range(-width, width + 1) for b in range(-width, width + 1)]
    return all(
        (a - c) % grid or (b - d) % grid
        for a, b in modes
        for c, d in modes
        if (a, b) != (c, d)
    )


assert test(3, 1) and not test(2, 1) and not test(3, 2)
print("nine distinct characters; undersampling and second-order alias detected")
