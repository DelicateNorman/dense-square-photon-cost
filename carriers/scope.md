# What one envelope can do on a dense square lattice

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Partial results for [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902)

Take $X=x,\ Y=-i\partial_x/2,\ N=X^2+Y^2-1/2$ and $W_{u+iv}f(x)=e^{2iv(x-u/2)}f(x-u)$. Put $L=\sqrt{\pi n}$, $s=\pi/L$ for a positive integer $n$. Let $m_r(n)$ minimize $\operatorname{Tr}N\rho$ over densities of rank at most $r$ with
$$
       \operatorname{Tr}(\rho W_z)=0\quad
          (0\ne z\in s(\mathbb Z+i\mathbb Z)).
$$
This is the minimum photon cost with a retained reference of dimension at most $r$.

**Result at minimum dimension.** We improve the upper bound from the [main note](https://github.com/DelicateNorman/dense-square-photon-cost/blob/2f379530a6502d41e27bb763d829514375c81f1f/proof.pdf), replacing $\pi/16$ by less than $0.129$. For $n\ge2$ we get
$$
       m_{n+1}(n)\le\frac{\pi n}{6}-\frac12+0.128282+\frac{0.36737}n-\frac{\pi n}{12(n+1)^2}.
                                                               \tag{1}
$$
The construction uses a common envelope and a rotation across **three** adjacent position cells. It makes an exact zero-error probe. All estimates are for the oscillator on the full line.

**Obstruction for the family.** We also show that no choice of the common envelope in the equally weighted, equally spaced family below, even with arbitrary complex phases, tails and a freely chosen number of carriers $r=n+k$, $1\le k\le n$, can attain the unrestricted correction of order $n^{-1/2}$. We determine the optimal transition law as $k$ grows. This is not a lower bound for general probes of rank $n+k$; in particular (1) does not settle the question at $n+1$.
