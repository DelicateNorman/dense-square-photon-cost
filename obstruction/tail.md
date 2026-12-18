# Two orders per row

Use either (7) or (8). Denote the loss by $D$, the periodic variable by $u$ ($y$ or $t$), and the matrix by $W$ ($U$ or $V$). At each fixed other variable the coefficient weights divided by $\pi$ have the form $m^2+2xm$, with $|x|\le1/2$ depending on the row.

Retain in each row the coefficient $m=0$ and $m=-1$ if $x\ge0$, or $m=+1$ otherwise. Call the result $A$ and write $R=W-A$. Every discarded order has weight at least $m^2/2$ before the factor $\pi$: for $|m|\ge2$ use $m^2-|m|$, and for a discarded first order use its sign. Hence
$$
 \iint\left(\|R\|_F^2+\|\partial_u R\|_F^2\right)
      \le \frac{2(1+4\pi^2)}{\pi}D.                            \tag{9}
$$
The coefficient matrices of $W$ are contractions, by integration and $WW^*=I$. Row selection for a fixed order is multiplication by a coordinate projection. Thus
$$
 \|A\|_{\rm op}\le3,\qquad
 \|\partial_u A\|_{\rm op}\le4\pi,\qquad
 \|R\|_{\rm op}\le4.
$$
In particular for $B=I_r-A^*A$,
$$
 \iint\left(\|Q-B\|_F^2+\|\partial_u(Q-B)\|_F^2\right)\le C D   \tag{10}
$$
with absolute $C$. Expand $Q-B=-A^*R-R^*A-R^*R$. For each term put one $R$ factor or its derivative in Frobenius norm and the other factor in operator norm. These identities hold along the periodic slices; no differentiation of the choice of retained sign is involved.

**Crucially, $B$ has degree at most one in $u$.** In the sum of row outer products the two retained orders within each row differ by one. No cross-row products enter. This is why one must choose the retained side separately for each row.
