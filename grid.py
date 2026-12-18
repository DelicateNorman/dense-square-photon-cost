"""Exact Fourier sampling controls for the identities on p. 14 (rational test tapers)."""

from fractions import Fraction as Q
from math import ceil


def seam(x):
    t = max(0, min(1, 8 * abs(x) - 1))
    return 1 - 10 * t**3 + 15 * t**4 - 6 * t**5


def B(x):
    interior = 1 - seam(x) - seam(x - 1) if 0 <= x <= 1 else 0
    return seam(x) + interior


def total(N):
    return sum(B(Q(k) / N) for k in range(-ceil(N), ceil(N) + 1))


if __name__ == "__main__":
    tested = wrong = 0
    for n in range(1, 61):
        # L=one length unit, w=L/8. Two frequency weights share each grid.
        for A in [Q(1, 2), Q(3, 4)]:
            N = ceil(n * (A + Q(1, 4)))
            assert total(N) == N
            for k in range(N):
                y = Q(k, N)
                assert B(y) + B(y - 1) == 1
                tested += 1
            wrong += int(total(N + Q(1, 3)) != N + Q(1, 3))
    print("modes checked", tested, "off-grid trace defects", wrong, "of 120")
    assert wrong >= 110
