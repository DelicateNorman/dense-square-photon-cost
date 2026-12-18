"""First check of the corner bounds, using rational elementary series."""

from fractions import Fraction as Q


def atan(z):
    v = sum((-1) ** j * z ** (2 * j + 1) / (2 * j + 1) for j in range(16))
    return v, v + z**33 / 33


def log1(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    L = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(32))
    return L, L + 2 * z**65 / (65 * (1 - z * z))


def log(x):
    k = 0
    while x > 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    v = log1(x)
    return tuple(v[j] + k * log1(Q(2))[j if k >= 0 else 1 - j] for j in range(2))


def bounds():
    a = atan(Q(1, 5))
    b = atan(Q(1, 239))
    left, r = 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]
    d = Q(3, 500)
    t = [d + Q(j, 2) for j in range(5)]
    num = sum(c * x * log(x)[int(c < 0)] for c, x in zip([1, -2, 0, 2, -1], t))
    v = num / (2 * r)
    c = v * v / (2 * log(Q(1003, 3))[1] / 5 + 10 * log(Q(2))[1] / left)
    b = Q(9, 10)
    up = 3 * r / (32 * b) + b**3 * (Q(1, 2) - 2 / r**2) / left + b / 8
    assert v > Q(78864, 10**6) and c > Q(1372, 10**6) and up < Q(509, 1000)
    print(
        "rational: overlap bound ~",
        float(v),
        "lower bound ~",
        float(c),
        "upper bound ~",
        float(up),
    )


if __name__ == "__main__":
    bounds()
