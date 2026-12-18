"""Exact finite example: spectral cutoff, operator correction and dual zeros."""

from sympy import I, Matrix, Rational, diag, eye, zeros


def weyl(shift, mode):
    # Cyclic dimension 8. Only even modes occur, so phases lie in Q(i).
    assert mode % 2 == 0
    w = zeros(8)
    for j in range(8):
        w[(j + shift) % 8, j] = I ** ((j * mode // 2) % 4)
    return w


def grid_sum(e):
    return sum((w * e * w.H for w in grid), zeros(8))


def bad(e):
    return [
        (u, v)
        for u in range(0, 8, 2)
        for v in range(0, 8, 2)
        if (u or v) and (e * weyl(u, v)).trace().expand() != 0
    ]


def verify(e):
    assert e.trace() == 2 and e.rank() == 2
    assert grid_sum(e) == eye(8)
    assert bad(e) == []


grid = [weyl(u, v) for u in (0, 4) for v in (0, 4)]
# Columns within one character: common parity, common shift-by-4 sign.
# The unnormalized character transform has Gram matrix 2I.
h = zeros(8)
for j in range(4):
    for a in (0, 1):
        x = j // 2 + 2 * a
        h[x, 2 * j + a] = 1
        h[x + 4, 2 * j + a] = (-1) ** j
assert h.T * h == 2 * eye(8)
for w in grid:
    diagonal = h.T * w * h / 2
    assert diagonal.is_diagonal()
    assert all(
        diagonal[2 * j, 2 * j] == diagonal[2 * j + 1, 2 * j + 1] for j in range(4)
    )


def physical(a):
    return h * a * h.T / 2


def trial(p, q):
    blocks, little, inverse, squares = [], [], [], []
    for j, t in enumerate([p, p, q, q]):
        c, s = Rational(t * t - 1, t * t + 1), Rational(2 * t, t * t + 1)
        z = j + 2
        u = Matrix([[z * z - 1, -2 * z], [2 * z, z * z - 1]]) / (z * z + 1)
        assert c * c + s * s == 1 and u.T * u == eye(2)
        blocks.append(u * diag(c, 1) / 2)
        little.append(u * Matrix([(-1) ** j * s, 0]) / 2)
        inverse.append(u * diag(1 / c, 1) * u.T)
        squares.append(s * s)
    v, f = Matrix.vstack(*blocks), Matrix.vstack(*little)
    assert v.T * f == zeros(2, 1)
    e0, r = physical(v * v.T), physical(f * f.T)
    e = e0 + r
    # Enforce a genuine spectral cut, including the threshold convention.
    cut = Rational(1, 4)
    assert 0 < r.trace() <= cut and r.rank() == 1
    assert v.T * v == diag(1 - r.trace(), 1) and 1 - r.trace() > cut
    assert grid_sum(e) == eye(8) and bad(e) == []
    t = grid_sum(r)
    g = physical(diag(*inverse))
    assert t != r and g * e0 != e0 * g
    assert g * (eye(8) - t) * g == eye(8)
    assert all(g * w == w * g for w in grid)
    assert t.trace() == sum(squares)
    fixed = g * e0 * g
    verify(fixed)
    # Independent characterization: each two-row block is now half a rotation.
    tight = diag(*inverse) * v
    for j in range(4):
        a = tight[2 * j : 2 * j + 2, :]
        assert 4 * a * a.T == eye(2)
    faults = [e0, 2 * e0 / e0.trace(), g * e0, (eye(8) + t / 2) * e0 * (eye(8) + t / 2)]
    for faulty in faults:
        assert grid_sum(faulty) != eye(8) and bad(faulty)
    print(
        f"p,q={p},{q} tail={r.trace()} broken zeros={[len(bad(a)) for a in faults]} restored=0/15 broken"
    )


for parameters in [(4, 5), (9, 17), (31, 73), (123, 211)]:
    trial(*parameters)
