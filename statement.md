# Photon cost at the corners of a dense square alphabet

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Proposed results for review

Take an oscillator with $[a,a^\dagger]=1$, $N=a^\dagger a$ and $W_z=\exp(za^\dagger-\bar z a)$. For each positive integer $n$ put
$$
             L=\sqrt{\pi n},\qquad s=\pi/L,\qquad
             \Lambda=s(\mathbb Z+i\mathbb Z).
$$
A pure input on the signal and a retained reference must allow perfect discrimination of all displacements from $\Lambda$ in one use. Charge only signal photons. Denote by $m_r(n)$ the least $\operatorname{Tr}N\rho$ over signal densities of rank at most $r$ with $\operatorname{Tr}\rho W_\lambda=0$ for every nonzero $\lambda\in\Lambda$. Use infinity for infeasibility or, as a subscript, for no cap. Purification and the Weyl rule give exactly these constraints.

**Theorem.** The minimum feasible reference dimension at finite cost is $n+1$. For the unrestricted cost we prove
$$
 m_\infty(n)=\frac{\pi n}{6}-\frac12+
 2\sqrt{\frac{\pi}{n}}\left(C+O\!\left(n^{-1/4}\sqrt{\log n}\right)\right),
 \qquad .001372<C<.509.                                      \tag{1}
$$
The constant is the minimum weighted error of a four-outcome joint sign measurement defined on p. 6. A reference of dimension at most $n+O(\sqrt n\log n)$ already attains the expansion through $C$, with $o(1)$ in place of the error inside parentheses. At $n+1$ our upper bound for the excess above $\pi n/6-1/2$ is $\pi/16+O(1/n)$.

**Open question.** Does the smallest feasible reference preserve the first correction? That is, is
$$
       \lim_{n\to\infty}\sqrt n\,\big(m_{n+1}(n)-m_\infty(n)\big)=0?
$$
The common leading term or a small relative loss alone would not suffice. This regime has area $\pi/n$ on a square lattice. It differs from optimizing the *shape* without a reference in [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450), and from the triangular area at least $\pi$ in [PC-90286](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690).
