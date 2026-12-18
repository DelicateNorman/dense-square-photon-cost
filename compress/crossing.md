# Two elementary approximations

Throughout, approximation errors are in operator norm. All estimates are uniform in (3). Translations, reflections, adjoints, Fourier interchange and multiplication by contractions preserve the bounds, including the rank bound.

**Two short intervals.** For multipliers of norm at most one on intervals of lengths at most $4w$, their product, one in each coordinate, has an approximation of rank $O(w^2+\log L)$ with error $o(L^{-31})$. In the mixed kernel separate out the phases of the interval centers. The remaining $e^{2ixy}$ has $|2xy|\le8w^2$. Retain $r=\lceil 64(w^2+\log L)\rceil$ Taylor terms. Each separates, and the integral remainder on real arguments is bounded by $(8w^2)^r/r!\le(8ew^2/r)^r$. The Hilbert–Schmidt error is at most $4w/\sqrt\pi$ times this bound.

**One sharp crossing.** Approximate
$$
     1_{[0,2w]}(X)\,1_{[0,L]}(Y)\,1_{(-\infty,0)}(X).
$$
Write $u=-x'>0$. The kernel is $(e^{2iL(x+u)}-1)/(2\pi i(x+u))$. Discard $0<x<L^{-70}$: its squared Hilbert–Schmidt norm is at most $L^{-70}L/\pi$ by Plancherel on a full row. Cover the remaining interval by consecutive doublings $[d,2d]$, trimming the last. There are $O(\log L)$ slabs. On each expand
$$
 \frac1{x+u}=\frac1{3d/2+u}
       \sum_{j=0}^{r-1}\left(\frac{3d/2-x}{3d/2+u}\right)^j
         +\text{remainder}, \qquad r=\lceil40\log L\rceil.
$$
The remainder is bounded by $3^{-r}/(x+u)$; the integral of $(x+u)^{-2}$ over the slab and $u>0$ is at most $\log 2$. Both numerator terms separate. The total rank is $O(\log^2 L)$, with error $o(L^{-31})$. In particular we do not split the numerator at the singular endpoint before discarding the small strip.
