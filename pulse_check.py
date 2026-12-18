"""Directly integrate p. 5's modulated pulses, including their weak derivatives."""

from fractions import Fraction as F
from flint import acb, arb, ctx

ctx.prec = 160
pi = arb.pi()
imag_unit = acb(0, 1)


def val(x):
    return arb(x.numerator) / x.denominator


def trial(n, k):
    R = n + k
    u = F(n - k, 2 * n)
    v = F(n + k, 2 * n)
    cuts = [-v, -u, u, v]

    def envelope(m, x):
        if abs(m) > v:
            return acb(0), acb(0)
        if abs(m) <= u:
            return acb(1), acb(0)
        a = pi * n / (2 * k)
        sign = 1 if m > 0 else -1
        t = (sign * x - val(u)) * a
        return t.cos(), -a * sign * t.sin()

    def integ(freq, r, f):
        return acb.integral(f, val(freq), val(r))

    def overlap(j, freq, wrong=False):
        z = F(j, n)
        p = sorted(set(cuts + [t + z for t in cuts]))
        total = acb(0)
        for x, y in zip(p, p[1:]):
            m = (x + y) / 2
            if abs(m) > v or abs(m - z) > v:
                continue

            def integrand(t, flag):
                a = envelope(m, t)[0]
                b = envelope(m - z, t - val(z))[0]
                return a * b * (2 * pi * imag_unit * freq * (t - val(z) / 2)).exp()

            base = integ(x, y, integrand)
            for h in range(R):
                total += (
                    base
                    * (-pi * imag_unit * (2 * h - R + 1) * j / (R + int(wrong))).exp()
                    / R
                )
        return total

    checked = 0
    for j in sorted({0, 1, n, R - 1, R, R + 1}):
        for freq in (-2, 0, 1):
            expected = int(j == freq == 0)
            z = overlap(j, freq)
            assert z.contains(expected) and abs(z - expected) < arb("1e-34")
            checked += 1
    assert abs(overlap(1, 0, True)) > arb("1e-5")
    total = acb(0)
    for h in range(R):
        for x, y in zip(cuts, cuts[1:]):
            if x == y:
                continue
            m = (x + y) / 2

            def energy(t, flag):
                a, b = envelope(m, t)
                p = pi * n * (2 * h - R + 1) / R
                return pi * n * t * t * a * a + (b * b + p * p * a * a) / (4 * pi * n)

            total += integ(x, y, energy) / R
    predicted = (
        pi * n / 6
        + pi / (16 * k)
        + pi * k * k / n * (arb(1) / 4 - 2 / pi**2)
        - pi * n / (12 * R * R)
    )
    assert total.overlaps(predicted) and abs(total - predicted) < arb("1e-32")
    return checked


if __name__ == "__main__":
    cases = [(1, 1), (2, 1), (2, 2), (3, 1), (5, 2), (7, 7), (11, 1), (18, 4)]
    print(
        len(cases),
        "pulse energies,",
        sum(trial(n, k) for n, k in cases),
        "moments,",
        len(cases),
        "wrong spacings detected",
    )
