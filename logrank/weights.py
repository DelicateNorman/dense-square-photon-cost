"""Rational finite checks and non-grid Gaussian Poisson tests."""

from fractions import Fraction as Q
from itertools import product
import mpmath as mp


def partition():
    # Discrete quadrature, arbitrary rational probabilities, rational unit vectors.
    pairs = [(Q(1), Q(0)), (Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(0), Q(1))]
    p = [Q(k, 11) for k in (2, 6, 3)]
    rejected = 0
    for v in product(pairs, repeat=3):
        m = [sum(w * a for w, a in zip(p, u)) for u in zip(*v)]
        residual = sum(
            w * sum((a - b) ** 2 for a, b in zip(u, m)) for u, w in zip(v, p)
        )
        independent = (
            sum(
                w * t * sum((a - b) ** 2 for a, b in zip(u, z))
                for (u, w), (z, t) in product(zip(v, p), repeat=2)
            )
            / 2
        )
        assert residual == independent and sum(b * b for b in m) + residual == 1
        rejected += int(sum(b * b for b in m) != 1)
    assert rejected == 60
    print("mask tests and failures without residual:", 64, rejected)


def grid():
    # Scale out s; compare direct and telescoping weights, including distant cells.
    count = 0
    for n in [1, 2, 5, 16, 23]:
        for j in range(-7 * n, 7 * n + 1):
            for h in (Q(0), Q(1, 3), Q(1, 2)):
                u = j + h
                total = 0
                for i in range(n):
                    x = i + u
                    direct = sum(
                        max(0, -x - r * n) + max(0, x - (r + 1) * n) for r in range(10)
                    )
                    t = x % n
                    assert direct == ((x - Q(n, 2)) ** 2 - (t - Q(n, 2)) ** 2) / (2 * n)
                    total += direct
                assert total == sum(
                    max(0, abs(u) - r) for r in range(int(abs(u)) + 1)
                ) - (max(u, 0))
                assert total <= u * u + abs(u)
                count += 1
    print("folded weight sums:", count)


def aliases():
    # Real-line test function; sum samples also outside the nominal interval.
    # The Gaussian transform is analytic; finite ends below are numerical.
    mp.mp.dps = 75
    pi = mp.pi
    largest = mp.mpf(0)
    errors = [0, 0, 0]
    for n in (3, 11, 64, 197):
        L = mp.sqrt(pi * n)
        s = pi / L
        c = L / 3
        for m, b in product([0, 1, n - 1], [mp.mpf(1) / 7, mp.mpf(5) / 6]):
            y = L * b

            def sampled(sign):
                return mp.fsum(
                    mp.exp(-6 * (j * s - c) ** 2 + 2j * j * s * (sign * m * s - y))
                    for j in range(-100, n + 101)
                ) / mp.sqrt(n * L)

            def term(h):
                u = m * s - y + L * h
                return mp.sqrt(s / (6 * pi)) * mp.exp(-u * u / 6 + 2j * c * u)

            calc = sampled(1)
            target = mp.fsum(term(h) for h in range(-32, 33))
            largest = max(largest, abs(calc - target))
            for j, wrong in enumerate((sampled(-1), term(0), target * mp.sqrt(pi))):
                errors[j] += int(abs(calc - wrong) > mp.mpf("1e-18"))
    assert largest < mp.mpf("1e-65") and min(errors) > 0
    print(
        "Gaussian identity: 24 trials, error < 1e-65; wrong phase, no aliases, normalization:",
        errors,
    )


if __name__ == "__main__":
    partition()
    grid()
    aliases()
