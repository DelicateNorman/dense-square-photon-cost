"""Independent integral checks of the corner constants."""

from flint import acb, arb, ctx

ctx.prec = 176
pi = arb.pi()


def integrate(f, a, b):
    z = acb.integral(f, a, b)
    assert z.imag.contains(0)
    return z.real


def run():
    d = arb(3) / 500
    # Integrate the two half-box differences after the inner integral.
    V = integrate(
        lambda x, flag: (1 + 1 / (4 * (x + d) * (x + d + 1))).log(analytic=flag), 0, 1
    ) / (2 * pi)
    A = integrate(lambda x, flag: 1 / x, arb(3) / 1000, arb(1003) / 1000)
    # Evaluate the integral of 1/x replacing the log after parts.
    B = integrate(lambda x, flag: 1 / x, 1, 2) * 2 / pi
    c = V**2 / (2 * A / 5 + 5 * B)
    b = arb(9) / 10
    f = integrate(lambda x, flag: (pi * x / (2 * b)).cos() ** 2, -b, b)
    h = integrate(
        lambda x, flag: (pi * x / (2 * b)).sin() ** 2 * (pi / (2 * b)) ** 2, -b, b
    )
    J = 2 * integrate(lambda x, flag: x * (pi * x / (2 * b)).cos() ** 2, 0, b)
    upper = 3 * h / (8 * pi) + f * J / pi + f * (f * h).sqrt() / (4 * pi)
    assert V > arb("0.078864") and c > arb("0.001372") and upper < arb("0.509")
    print("overlap", V, "lower", c, "upper", upper)


if __name__ == "__main__":
    run()
