"""Integrate the rotated envelope in physical coordinates (position in units of s)."""

from fractions import Fraction as F
from flint import arb, acb, ctx

ctx.prec = 144
pi = arb.pi()
i = acb(0, 1)


def val(q):
    return arb(q.numerator) / q.denominator


def check(n):
    r = n + 1
    h = F(1, 2)
    stop = r * h
    start = stop - 1
    # Enumerate the two occupied triples from the unrotated pulse.
    centers = [(j, a, (j - h) * r + a * n) for j in (0, 1) for a in (0, 1, -1)]
    cuts = {c + b for j, a, c in centers for b in (-h, 0, h)}
    cuts.update([-stop, -start, start, stop])

    def old(m, x):
        if abs(m) > stop:
            return acb(0), acb(0)
        if abs(m) < start:
            return acb(1), acb(0)
        sign = 1 if m > 0 else -1
        t = (sign * x - val(start)) * pi / 2
        return t.cos(), -sign * pi * t.sin() / 2

    def pulse(m, x, broken=False):
        for j, a, c in centers:
            if abs(m - c) >= h or (broken and j == 1):
                continue
            # Physical central component x-a*n; use the original pulse at all three points.
            t = x - val(c)
            slope = (1 if m < c else -1) * arb(7) / 10
            angle = arb(7) / 20 + slope * t
            C, S = angle.cos(), angle.sin()
            sq = arb(2).sqrt()
            if a == 0:
                row = (C, S / sq, S / sq)
                dr = (-S, C / sq, C / sq)
            else:
                row = (-S / sq, (C + a) / 2, (C - a) / 2)
                dr = (-C / sq, -S / 2, -S / 2)
            w, dw = acb(0), acb(0)
            for b, z, dz in zip((0, 1, -1), row, dr):
                shift = (b - a) * n
                u, du = old(m + shift, x + shift)
                w += z * u
                dw += slope * dz * u + z * du
            return w, dw
        return old(m, x)

    def integ(knots, func):
        points = sorted(knots)
        y = acb(0)
        for a, b in zip(points, points[1:]):
            mid = (a + b) / 2

            def f(x, analytic):
                return func(mid, x)

            y += acb.integral(f, val(a), val(b))
        return y

    def overlap(u, v, broken=False):
        def integrand(m, x):
            return (
                pulse(m, x, broken)[0]
                * pulse(m - u, x - u, broken)[0]
                * (i * pi * v * (2 * x - u) / n).exp()
                / n
            )

        return integ(cuts | {z + u for z in cuts}, integrand)

    for m in (0, 1, 2):
        for v in (0, 1, -2):
            z = overlap(m * r, v)
            target = int(m == 0 and v == 0)
            assert z.contains(target) and abs(z - target) < arb("1e-29")
    # Still normalized, but one of the surviving displacements is no longer zero.
    z = overlap(0, 0, True)
    assert z.contains(1) and abs(z - 1) < arb("1e-29")
    defect = abs(overlap(r, 0, True))
    assert defect * n > arb("1e-3")

    def energy(m, x):
        y, dy = pulse(m, x)
        return pi * x * x * y * y / (n * n) + dy * dy / (4 * pi)

    d = integ(cuts, energy) - pi * n / 12
    assert d.imag.contains(0) and d.real.rad() < arb("1e-27")
    print(f"n={n}: d={d.real.str(15)}, broken |moment|*n={(defect * n).str(11)}")
    return d.real


# The six physical intervals have fixed length in these coordinates; after folding,
# d is exactly affine in 1/n: leading constant plus position remainder.
data = {n: check(n) for n in (2, 3, 8, 31, 211)}
a = (211 * data[211] - 2 * data[2]) / 209
b = 2 * (data[2] - a)
for n, d in data.items():
    assert (d - a - b / n).contains(0)
assert arb("0.128281") < a < arb("0.128282")
assert arb("0.36736") < b < arb("0.36737")
print("direct constant:", a.str(20), "coefficient of 1/n:", b.str(20))
