# Where the obstruction lives

Break each oscillator wavefunction into cells of width $L$. Each cell has $n=L/s$ sampling steps. Use $t$ for the fraction of a sampling step and $y$ for the Fourier dual of the cell index, both in turns. The moment conditions become orthonormality of $n$ rows in $\mathbb C^{n+k}$ at almost every $(t,y)$. This is a version of the Zak transform.

Let $Q$ project onto the complementary $k$ dimensions. The row frame twists by a cyclic shift at $t=1$, with a phase of winding one in $y$. Thus $Q$ has Chern integral one. We prove the identity at finite energy directly with weak derivatives.

What would happen if the energy approached $B_n$?

1. Both position and momentum would have small excess over their respective folded energies. In suitable row coordinates for each direction, only two neighboring Fourier orders per row could carry substantial mass. Dropping the others gives a small error **also for one derivative**.
2. Row coordinates do not affect $Q$. Therefore in each direction $Q$ would be nearly of degree one. Together the two bounds would concentrate it on the nine frequencies $\{-1,0,1\}^2$ in strong $H^1$ norm.
3. The matrix size may grow, but its rank stays fixed. Nine samples of the projection suffice to compress these low modes into dimension at most $9k$ up to vanishing error. After a constant change of basis there would be a limit projection with finite Fourier support, still with Chern integral one.
4. This is impossible: a Laurent polynomial projection on a two-torus has zero first Chern number. We include a proof by factoring its determinant line over a unique factorization domain.

The lower bound is uniform over ensembles, including unrelated complex wavefunctions with infinite tails. Fixed $k$ enters at the compactness step, not in the Fourier tail estimates.
