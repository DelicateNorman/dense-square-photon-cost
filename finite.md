# Sampling frequency without losing any constraint

Let $w=M\log L$ as on p. 13. For each position mask $a$ write $A$ for the length of its stated support interval. Enlarge this interval symmetrically to an interval $J_a$ of length $D$ where
$$
 D=\frac{\pi}{L}\left\lceil \frac{L(A+2w)}{\pi}\right\rceil .
$$
There is a margin of at least $w$ on each side. On $J_a$ use the periodic Fourier basis $e_j(x)=D^{-1/2}e^{2\pi i jx/D}$, $j\in\mathbb Z$, extended by zero outside. Replace $K=b(Y)a(X)$ of p. 11 by
$$
 \widetilde K=\sum_j b(\pi j/D)\, |e_j\rangle\langle e_j|\,a(X).
$$
This has rank at most $DB/\pi+1$, with $B$ the length of the support interval of $b$. Only the **input** side of the kernel needs derivatives for the photon bound; there the factor $a$ vanishes near the endpoints.

Use exactly the same output decisions and conjugate each whole effect by the same grid displacements as before. For fixed position tile, translations in momentum now shift the Fourier mode indices by integer multiples of $LD/\pi$. They preserve the interval and commute with position multiplication. Each frequency receives weights whose squares sum to one by the mask identity on the line evaluated at that frequency. Thus $\sum \widetilde K^*\widetilde K$ over momentum tiles equals $a(X)^2$ by Fourier completeness on $J_a$. Summing in position proves (2) **exactly**, not asymptotically.

There is one interior choice and there are two seam choices per coordinate contributing to output $(0,0)$. The sum of lengths with these multiplicities is $L-2w+2(4w)=L+6w$. Thus the rank of the new seed is at most
$$
 \frac{(L+12w+3\pi/L)(L+6w)}{\pi}+9
      = n+O(\sqrt n\log n).
$$
The count allows a separate full rank bound for each decision at a tile. The next step is necessary because exact feasibility by itself says nothing about the energy after the replacement.
