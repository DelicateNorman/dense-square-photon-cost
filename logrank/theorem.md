# Logarithmic extra memory for dense displacement discrimination

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [PC-90316](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90316)

Use one oscillator, $N=a^\dagger a$, $[a,a^\dagger]=1$ and $W_z=\exp(za^\dagger-\bar z a)$. For each positive integer $n$ put $L=\sqrt{\pi n}$, $s=\pi/L$. Let $m_r(n)$ be the infimum of $\operatorname{Tr}N\rho$ for signal densities of rank at most $r$ with
$$
           \operatorname{Tr}\rho W_\lambda=0\qquad
           (0\ne\lambda\in s(\mathbb Z+i\mathbb Z)).
$$
Purification gives the formulation with a noiseless reference of dimension at most $r$. Only signal photons count. Allow $r=\infty$.

**Theorem.** There are absolute constants $A,B$ such that for all sufficiently large $n$ and every integer $A\log n\le k\le n$,
$$
 0\le\sqrt n\,(m_{n+k}(n)-m_\infty(n))
             \le B k^{-1/4}\sqrt{\log k}.                    \tag{1}
$$
Thus logarithmic overhead suffices to match the unrestricted first correction. It is necessary in order: even a bounded left side requires $k=\Omega(\log n)$ by the earlier Chern bound recalled on p. 13. In particular the proposed limit zero with $k=1$ is false. We do not determine the best coefficient of $\log n$.

The new part is sufficiency. Our [earlier compression](https://github.com/DelicateNorman/dense-square-photon-cost/blob/b946942c791992d78b7e972a81e23946237a274f/compress/proof.pdf) needed order $\log^2 n$. Here we sample in two complementary bases and prove almost all the extra columns redundant. We preserve the infinite list of zeros exactly.
