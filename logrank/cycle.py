"""Exact finite grid and alias controls. Python 3.12, python-flint and SymPy."""

from flint import fmpz_poly as Poly
from sympy import cyclotomic_poly, Symbol
from itertools import product


def check(n, J):
    H, N = n * J, n * J * J
    x = Symbol("x")
    phi = Poly(
        [int(a) for a in reversed(cyclotomic_poly(N, x, polys=True).all_coeffs())]
    )
    z = Poly([0, 1])
    p = [(z**k) % phi for k in range(N)]

    def phase(k):
        return p[k % N]

    # All amplitudes in units of 1/25. The seam is split into two channels.
    a = [0] * N
    d = [[0] * N for _ in range(2)]
    for y in range(H):
        r = min(y, H - y)
        a[y] = 0 if r == 0 else 15 if r == 1 else 20 if r == 2 else 25
    for r in range(-2, 3):
        k = [5, 4, 3][abs(r)]
        d[0][r], d[1][r] = (3 * k, 4 * k) if r >= 0 else (4 * k, 3 * k)
    for r in range(H):
        assert sum(a[y] ** 2 + sum(u[y] ** 2 for u in d) for y in range(r, N, H)) == 625

    # Compare BDF to aliasing A in momentum, after clearing square roots.
    def wave(y, m):
        return (
            sum((v * phase((J * m - y) * r) for r, v in enumerate(a) if v), Poly([]))
            % phi
        )

    bad = [0, 0]
    for y, m in product(range(H), range(n)):

        def mix(sign):
            return (
                J
                * a[y]
                * sum(
                    (a[j * J] * phase(j * J * (sign * m * J - y)) for j in range(n)),
                    Poly([]),
                )
                % phi
            )

        rhs = a[y] * sum((wave(y + H * t, m) for t in range(J)), Poly([])) % phi
        assert mix(1) == rhs
        bad[0] += int(mix(-1) != rhs)
        bad[1] += int((a[y] * wave(y, m)) % phi != rhs)
    assert min(bad) > 0

    def empty():
        return [[Poly([]) for y in range(N)] for u in range(N)]

    E = empty()
    den = N * H * 25**4 * 25

    # Form outer products of translated columns in the momentum basis.
    def add(table, amp, coef, pos=0, mom=0):
        terms = []
        for y in range(N):
            u, v = amp((y - mom) % N)
            if u:
                terms.append(
                    (y, (u * phase(-pos * y)) % phi, (v * phase(pos * y)) % phi)
                )
        for j, u, _ in terms:
            for k, _, v in terms:
                table[j][k] += coef * ((u * v) % phi)

    def faults(table):
        # Character sum on position translates forces j=k modulo J.
        return sum(
            sum(
                (J * table[(j - H * r) % N][(k - H * r) % N] for r in range(J)),
                Poly([]),
            )
            != Poly([den * int(j == k)])
            for j in range(N)
            for k in range(j % J, N, J)
        )

    for j in range(n):
        add(
            E,
            lambda y: (a[y] * phase(-j * J * y), a[y] * phase(j * J * y)),
            den // (625 * H),
        )
    for m, g in product(range(-(H // 2), (H + 1) // 2), d):
        add(E, lambda y: (g[y] * wave(y, m), g[y] * wave(-y, -m)), 25, mom=H * (m < 0))
    before = faults(E)
    assert before > 0
    # A rotated orthonormal basis split into four sets supplies corner effects.
    for j in range(N):
        if j == N - 1 and N % 2:
            row = {j: 5}
        elif j % 2:
            row = {j - 1: -4, j: 3}
        else:
            row = {j: 3, j + 1: 4}
        for i, g in product(range(2), d):

            def corner(y):
                return tuple(
                    g[y]
                    * sum(
                        (v * d[i][r] * phase(sign * r * y) for r, v in row.items()),
                        Poly([]),
                    )
                    for sign in (-1, 1)
                )

            add(E, corner, H, pos=H * (j % 2), mom=H * ((j // 2) % 2))
    assert faults(E) == 0
    print(
        n,
        J,
        H,
        N,
        "alias entries",
        H * n,
        "wrong sign / no aliases:",
        *bad,
        "missing corner:",
        before
    )


if __name__ == "__main__":
    for n, J in [(3, 3), (4, 3), (5, 3), (4, 4)]:
        check(n, J)
