# Compressing the reference for a dense square alphabet

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Supplement to [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902)

For a single oscillator with $[a,a^\dagger]=1$ write $N=a^\dagger a$, $W_z=\exp(za^\dagger-\bar z a)$. Put $L=\sqrt{\pi n}$ and $s=\pi/L$, with $n$ a positive integer. Write $m_r(n)$ for the infimum of $\operatorname{Tr}(N\rho)$ over density operators of rank at most $r$ with
$$
             \operatorname{Tr}(\rho W_z)=0
             \quad (0\ne z\in s(\mathbb Z+i\mathbb Z)).
$$
This is the least mean photon cost for perfect discrimination with a retained reference of dimension at most $r$; $r=\infty$ removes the cap.

**Theorem.** There are absolute constants $A,B$ such that for all sufficiently large $n$ and all integers $A(\log n)^2\le k\le n$,
$$
 0\le \sqrt n\,\big(m_{n+k}(n)-m_\infty(n)\big)
         \le B\,k^{-1/4}\sqrt{\log k}.                         \tag{1}
$$
In particular a reference of dimension $n+\lceil A(\log n)^2\rceil$ preserves the first correction to $\pi n/6-1/2$. This improves the sufficient overhead $O(\sqrt n\log n)$ of the [main note](https://github.com/DelicateNorman/dense-square-photon-cost/blob/2f379530a6502d41e27bb763d829514375c81f1f/proof.pdf). We use its pp. 1–13, **before** frequency discretization.

The construction first counts directions escaping a single phase-space cell in either coordinate. After excluding these, area bounds the remaining dimension. We then show that spectral truncation can be corrected on the whole grid at negligible photon cost. An approximate displacement zero would not suffice here.

The question for the minimum feasible dimension $n+1$ remains open in this argument. The logarithmic overhead is an upper bound; we have no matching necessity assertion.
