"""Numerical controls on the two-variable argument, not a proof of separation."""

import numpy as np

tau = 2 * np.pi
p = np.pi / 2


def frame(n, t, y, wind=1):
    # k=1 pulse, translated by half a sampling step to put the switch on [0,1].
    r = n + 1
    carriers = (np.arange(r) - n / 2) / r
    modes = np.exp(
        1j * tau * (np.arange(r)[:, None] + t - n / 2) * carriers[None, :]
    ) / np.sqrt(r)
    u = modes[:-1].copy()
    a, b = np.sin(p * t), np.cos(p * t)
    other = np.exp(-1j * tau * wind * y) * modes[n]
    u[0] = a * modes[0] + b * other
    ut = u * (1j * tau * carriers)
    ut[0] += p * (b * modes[0] - a * other)
    uy = np.zeros_like(u)
    uy[0] = -1j * tau * wind * b * other
    return u, ut, uy


def check(n, wind):
    nodes, weights = np.polynomial.legendre.leggauss(18)
    identity = np.eye(n)
    D = np.eye(n + 1)
    seam = curvature = kinetic = position = wrong_sign = 0.0
    for y in (np.arange(7) + 0.125) / 7:
        start = frame(n, 0, y, wind)[0]
        end = frame(n, 1, y, wind)[0]
        expected = np.roll(start, -1, axis=0)
        expected[-1] *= np.exp(1j * tau * y)
        seam = max(seam, np.linalg.norm(end - expected))
        for node, wt in zip(nodes, weights):
            t = (node + 1) / 2
            u, ut, uy = frame(n, t, y, wind)
            assert np.linalg.norm(u @ u.conj().T - identity) < 1e-12
            q = D - u.conj().T @ u
            qt = -ut.conj().T @ u - u.conj().T @ ut
            qy = -uy.conj().T @ u - u.conj().T @ uy
            w = wt / 14
            curvature += w * np.trace(q @ (qt @ qy - qy @ qt)) / (1j * tau)
            kinetic += w * np.linalg.norm(ut) ** 2 / (4 * np.pi)
            x = (np.arange(n) + t) / n - 0.5
            position += np.pi * w * np.linalg.norm(x[:, None] * u + 1j * uy / tau) ** 2
            wrong_sign += (
                np.pi * w * np.linalg.norm(x[:, None] * u - 1j * uy / tau) ** 2
            )

    assert abs(curvature - wind) < 1e-12
    if wind != 1:
        assert seam > 0.5
        return
    assert seam < 1e-12
    ex = position - np.pi * n / 12
    ey = kinetic - np.pi * n / 12
    assert abs(ex - np.pi / n * (0.5 - 2 / np.pi**2)) < 1e-12
    assert abs(ey - np.pi / 16 + np.pi * n / (12 * (n + 1) ** 2)) < 1e-12
    assert abs(wrong_sign - position) > 1
    print(f"n={n}, curvature={curvature.real:.10f}, Dx={ex:.10f}, Dy={ey:.10f}")


def aliases(n, M):
    # Periodicize the t-rows in the eigenbasis of S_y, then use finite Fourier sums.
    a = np.fft.fftfreq(M) * M
    loss = 0.0
    for y in (np.arange(10) + 0.5) / 10:
        xi = ((np.arange(n) + y) / n + 0.5) % 1 - 0.5
        F = np.exp(1j * tau * np.arange(n)[:, None] * xi) / np.sqrt(n)
        rows = []
        for t in np.arange(M) / M:
            u = frame(n, t, y)[0]
            rows.append(np.exp(-1j * tau * xi[:, None] * t) * (F.conj().T @ u))
        v = np.fft.fft(rows, axis=0) / M
        wt = np.pi * a[:, None] * (a[:, None] + 2 * xi[None, :])
        loss += np.sum(wt * np.sum(abs(v) ** 2, axis=2)) / 10
    # Midpoint instead of exact average of pi*sum xi^2: residual pi/(12*n*10^2).
    return loss - np.pi / (12 * n * 100)


for size in [1, 2, 3, 4, 7, 10]:
    for winding in (1, 0, -1, 2):
        check(size, winding)
print("18 orthonormal but incorrectly glued frames rejected")
for size in (2, 5):
    expected = np.pi / 16 - np.pi * size / (12 * (size + 1) ** 2)
    vals = [aliases(size, M) for M in (64, 256, 1024)]
    print(f"n={size}, Fourier Dy at 64,256,1024:", *(f"{x:.8f}" for x in vals))
    assert abs(vals[2] - expected) < 0.0005
    assert abs(vals[2] - expected) < abs(vals[1] - expected) < abs(vals[0] - expected)
