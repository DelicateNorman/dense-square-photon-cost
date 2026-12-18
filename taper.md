# Smooth masks with controlled Fourier tails

On a unit transition let the angle increase from zero to $\pi/2$ by integrating a positive multiple of
$$
           \exp(-1/x-1/(1-x))\quad(0<x<1),
$$
extended by zero for the integrand and by constants for the angle outside. This gives smooth complementary tapers as used on pp. 10–11. For the scaled masks $a$ of p. 11,
$$
 \|a^{(j)}\|_\infty\le C_1^{j+1}(j!)^2 w^{-j},\qquad j\ge0.       \tag{8}
$$
Here is a direct justification. At $0<x<1$ put $r=\min(x,1-x)$ and take complex disks of radius $r/4$. The integrand there is bounded by $C e^{-c/r}$ by taking real parts. Its analytic primitive with the prescribed real value extends to each disk. Its variation from that value is at most $Cr e^{-c/r}$, hence so is the variation of its sine and cosine, with an adjusted constant. Apply the Cauchy estimate to that difference for derivatives of order $j\ge1$. Maximizing $r^{-j}e^{-c/r}$ bounds it by $c^{-j}j!$. This also gives smooth extension at both endpoints. Scaling yields (8).

For $p=0,1$, support of length at most $L$ inside $[-L,L]$ and the product rule give
$$
 |k_a^{(p)}(t)|\le C_2 L^{1+p}\exp(-c_3\sqrt{w|t|}).
$$
Indeed integrate by parts $j$ times in the transform with factor $(2ix)^p$. The bound after extracting $L^{1+p}$ is at most $C^{j+1}(j!)^2/(w|t|)^j$. Use $j=\lfloor c\sqrt{w|t|}\rfloor$ with small $c>0$ and $j!\le j^j$, or the trivial bound at small arguments. All estimates apply also to $b$.

In particular integrals on $|t|\ge w$ with any fixed polynomial weights cost at most a polynomial in $L$ times $e^{-c_4 w}$, by substituting $\sqrt{w|t|}$. Taking $M$ large in $w=M\log L$ absorbs the finitely many powers needed here and on the next two pages.
