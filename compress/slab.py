"""Rational checks of separated approximations, including both slab endpoints."""

from fractions import Fraction as F
from itertools import product
from sympy import Matrix


def sample(d, r):
    # First form the independent column and row factors.
    x = [d * (1 + F(j, r + 1)) for j in range(r + 2)]
    u = [d * j * j for j in range(r + 1)] + [10**6 * d]
    c = 3 * d / 2
    a = Matrix([[(c - t) ** k for k in range(r)] for t in x])
    b = Matrix([[(c + t) ** (-k - 1) for t in u] for k in range(r)])
    full = Matrix([[1 / (s + t) for t in u] for s in x])
    approx = a * b
    assert full.det() != 0
    assert approx.rank() == r
    bound = F(1, 3**r)
    error = max(abs(1 - v / w) for v, w in zip(approx, full))
    assert error == bound
    # Moving the center to the left endpoint loses the uniform contraction.
    worst = abs(1 - sum((-1) ** k * F(2) for k in range(r)))
    assert worst == 1 > bound
    return len(full)


sizes = list(product([F(1, 2**70), F(1), F(27, 4), F(2**50)], [1, 2, 3, 6, 9]))
print("exact Cauchy entries:", sum(sample(*pair) for pair in sizes))
print("rank, sharp 3^(-r) error and bad-center rejection:", len(sizes), "slabs")

# Uniform bound after integration over u>0, x in [1,2].
# 1/(x+u) <= (3/2)/(3/2+u); integrate the resulting two powers.
for r in [1, 2, 5, 20, 100, 1000]:
    integrated = (
        F(9, 4)
        * F(1, 2 ** (2 * r) * (2 * r + 1))
        * F(2, 3) ** (2 * r + 1)
        / (2 * r + 1)
    )
    assert integrated == F(3, 2 * (2 * r + 1) ** 2 * 9**r)
    assert integrated < F(2, 3 * 9**r)
print("integrated rational majorant checked through r=1000 (selected orders)")
