# Escape from a cell

Put $P=1_{[0,L]}(X)$ and $Q=1_{[0,L]}(Y)$. We claim that **each** of $(I-P)V,(I-Q)V$ is approximable with error $\le L^{-28}$ and rank $O(w^2+\log^2 L)$. Work before each translation in (6): an output index $j$ tests the interval $[jL,(j+1)L]$, and similarly for $k$.

* Two seams: approximate the entire mask product by the short-interval argument, then apply all other factors.
* For every interior position mask there is no position escape. For every interior momentum mask, escape in momentum has squared Hilbert–Schmidt norm bounded by
$$
              L\int_{|t|\ge w}|k_a(t)|^2\,dt .
$$
Indeed the momentum kernel before the effect factor is $k_a(y'-y)b(y')$. Discarding this part costs $o(L^{-31})$ in norm by (5) for large enough $M$. For a momentum seam the same estimate applies on the far side of the target interval (past $L$ or below $-L$).
* Position seam only: on the wrong side of zero we have a short output multiplier supported within $2w$ of zero, followed by $I_0(Y)$ and the opposite half-line projection in $X$. There is no far escape in position.
* Momentum seam only: for the wrong side of zero, take adjoints. Now the short output multiplier is $S(Y)$ times the guessed half-line projection; it is followed by $I_0(X)$ and the opposite half-line projection in $Y$.

For the last two crossings replace $I_0$ by the sharp interval $[0,L]$. The difference is supported on the two intervals $[0,2w]$ and $[L-2w,L]$, so each error product uses two short intervals. The sharp part uses the preceding crossing estimate, up to reflection, modulation or Fourier interchange. Summing the finitely many ranks and errors proves the claim. No smoothness of the joint effects was used.
