# 13. Matching orders of memory

By the same restoration argument $G=(I-T)^{-1/2}$ preserves both domains, commutes with all grid displacements and gives
$$
      E'=GE_0G,\quad \sum_\gamma\alpha_\gamma(E')=I,\quad
      H(E')\le H(E)+O(L^{-5}).
$$
In fact $\|G-I\|=O(L^{-29/2})$, $\|[Z,G]\|=O(L^{-8})$ by the power series, so commuting past $Z-L/2$ costs $O(L^{-7})$ in the Hilbert–Schmidt norms before squaring. Use $E_0\le E$ for its uncorrected energy. Thus $D(E')\le D(E)+O(L^{-6})$ by p. 2 applied to $E',E$, and rank is preserved from $E_0$.

Choose a fixed $\delta>0$ with $K\delta^2\le1$ and $\delta\le\sqrt\pi/64$. With $w=\delta\sqrt k$, (3) holds throughout (1) by taking $A$ sufficiently large. Subtract the unrestricted lower bound on p. 2 from (7) with the correction above. Since $2L/\sqrt n=2\sqrt\pi$, this proves (1). $\square$

**Necessity.** By [our Catalan supplement, p. 18](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/catalan/proof.pdf), for $\gamma=\pi^3/(16G_{\rm Cat})$ with Catalan's constant $G_{\rm Cat}$,
$$
                 m_{n+k}(n)-B_n\ge e^{-16\gamma k-24}.
$$
The unrestricted excess is $O(n^{-1/2})$ by the construction above and p. 2. Thus bounded $\sqrt n(m_{n+k}(n)-m_\infty(n))$ requires
$$
                 k\ge\frac{\log n}{32\gamma}-O(1).
$$
In particular for any fixed $k\ge1$ the scaled gap tends to positive infinity. This conclusion does not require existence of minimizing capped states.
