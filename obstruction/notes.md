# Unrestricted lower bound and context

For every admissible density, even infinite rank, the two marginal laws of $X$ and $Y$ are uniform modulo $L$. Indeed the axial displacements at $ivs$ and $us$ give all their nonconstant Fourier coefficients modulo $L$ as zero, since $sL=\pi$. Squaring after folding to $[-L/2,L/2]$ costs $L^2/12$ for each marginal and cannot increase either second moment. This proves $m_\infty(n)\ge B_n$. Now (1) implies for fixed $k$ that
$$
  \liminf_{n\to\infty}\big(m_{n+k}(n)-m_\infty(n)\big)\ge\delta_k.
$$
For $k=1$ this implies the asserted divergence. The pulse on the previous page is feasible already for $d=1$, whereas $r<n$ is incompatible with the row identity and $r=n$ would give $Q=0$ in (5). Thus $n+1$ is indeed the smallest feasible rank cap at finite energy.

**Relation to other results.** The threshold has Gabor frame counterparts; see [Caragea and Pfander, Theorem 1.5](https://arxiv.org/abs/2609.06255v3) and [Liu, Ma, Pan and Zheng, Theorem B](https://arxiv.org/abs/2612.22392v1). In ordinary modulation units the dual grid has periods $L,L/\pi$ and covolume $n$. Our extra conclusion is a lower bound on the **energy loss** even above the feasibility threshold.

The [earlier carrier estimates](https://github.com/DelicateNorman/dense-square-photon-cost/tree/3b922f7bd32c0b1e50c6c0430a1528ba4517cfff/carriers) restrict the ensemble in a way that (1) does not. The [compression construction](https://github.com/DelicateNorman/dense-square-photon-cost/tree/b946942c791992d78b7e972a81e23946237a274f/compress) uses growing overhead for the stronger scaled comparison. Neither is used to deduce the positive gap.
