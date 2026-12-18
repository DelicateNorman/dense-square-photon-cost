# The finite-cost dimension threshold

Since $0\le E\le I$ and $\operatorname{Tr}E=n$, its rank is at least $n$. Equality would make $E$ a projection. For an orthonormal basis $u_1,\ldots,u_n$ of its range, the vectors $W_\gamma u_j$ for $\gamma\in L(\mathbb Z+i\mathbb Z)$ form an orthonormal basis of the oscillator. Indeed the translated projections sum to the identity, so their ranges are orthogonal and complete.

Here is the weak commutator argument excluding this possibility at finite energy. It is a multiwindow form of the Balian–Low obstruction. Each $u_j$ and all its translates would be in $\operatorname{Dom}X\cap\operatorname{Dom}Y$. With inner products linear in the second slot,
$$
 \langle X u_j,W_\gamma u_k\rangle
     =\langle W_{-\gamma}u_j,X u_k\rangle,
$$
since the extra translation constant multiplies a zero overlap or is itself zero. The same holds for $Y$. Expand $\sum_j\langle Xu_j,Yu_j\rangle$ in the translated basis. Substituting these identities and relabeling $(j,k,\gamma)\mapsto(k,j,-\gamma)$ gives $\sum_j\langle Yu_j,Xu_j\rangle$. The products are absolutely summable by Cauchy–Schwarz. But the difference must be $in/2$ by $[X,Y]=i/2$ in form sense. This follows first on Schwartz functions and then by truncation and smoothing in the common graph norm. No second derivatives of the vectors are needed.

The next page gives an explicit realization with $n+1$ components and a photon estimate. Finite infima are attained: on energy-bounded densities compression to the first $M$ levels loses trace at most the energy bound divided by $M$, and the trace norm error is at most twice the square root of that loss by factoring through the positive square root. This gives trace norm precompactness. The moment equations and any fixed rank cap are closed in this topology; energy is lower semicontinuous by finite truncations.

**Context.** In ordinary modulation units (2) uses the period pair $(L,L/\pi)$ of covolume $n$. See [Caragea–Pfander, Theorem 1.5](https://arxiv.org/abs/2609.06255v3) and [Liu et al., Theorem B](https://arxiv.org/abs/2612.22392v1) for the related window counts under Schwartz and Feichtinger hypotheses. Existence in a regularity class does not quantify photon loss.
