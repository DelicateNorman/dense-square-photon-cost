# 6. Why the grid sum is exact

Translate all three effects by the grid in (2). Reindexing displacements, including the shifts made on p. 5, costs no phases in an outer product. All sums are positive.

**Broad band.** At each momentum shift $\ell L$, the position translates range over the whole sample set $s\mathbb Z$ once because $ns=L$. Fourier completeness on $[0,L]$ in the momentum variable gives the multiplier $a_0(Y-\ell L)^2$.

**Ends.** Undo the negative-label shift by reindexing the outer grid. At fixed position and momentum shifts $jL,\ell L$, all integers $m$ occur. Completeness of the $e_m$ on $[0,L]$ between the two interior masks gives, for each $i$,
$$
          d_i(Y-\ell L)\,a_0(X-jL)^2\,d_i(Y-\ell L).
$$
No frequencies have been rounded in the displacement constraint.

**Corner.** Likewise undo the shifts in (6) and sum over both signs. Since the four effects sum to the identity, we get the same expression as for the ends with $a_0(X-jL)^2$ replaced by $\|d(X-jL)\|^2$ after summing the position channels. Summing the last two types first in $j$ and then in $i$ gives $\|d(Y-\ell L)\|^2$ by (4).

Adding the broad band and summing in $\ell$ proves (2). This calculation can first be read as a sum of quadratic forms on arbitrary vectors. Boundedness by the identity proves convergence for every subcollection. In particular $E$ exists, $V$ is a contraction and $\|V\|_2^2=n$ by p. 2.

The construction so far need not have finite rank. We first bound its line loss, then discard columns in a singular basis and restore (2).
