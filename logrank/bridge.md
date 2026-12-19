# 10. Moving a mask past the taper

Write $A:\mathbb C^r\to L^2(\mathbb R)$ for synthesis by $A_m=a_0(X)e_m$, $m\in I$. It is a contraction. For any one of the masks
$$
                   p(y)=a_0(y),\quad d(y),\quad d(y-L)
$$
consider the columns
$$
       (p_i(Y)-p_i(p_m))A_m,\qquad m\in I,\quad\text{all }i,  \tag{8}
$$
with a single index in the scalar case. Their joint map has rank $O(w^2)$ up to negligible error.

In momentum the columns are
$\sqrt s\,(p_i(y)-p_i(p_m))K_{a_0}(p_m-y)$. By (5) their part outside the $7w$ neighborhoods of $0,L$ is negligible even in summed squared norm. In position they are
$$
  e_m(x)\int K_{p_i}(t)e^{-2ip_mt}
                   (a_0(x-t)-a_0(x))\,dt .
$$
Outside the $5w$ neighborhoods of $0,L$ only $|t|\ge w$ can contribute. The $L^2_x$ norm there, taking the vector norm in $i$, is bounded by
$$
        2 L^{-1/2}\|a_0\|_{L^2}
                        \int_{|t|\ge w}\|K_p(t)\|\,dt .
$$
We can sum the squares over at most $n$ indices. The full map has norm at most $2\sqrt n$ by summing the squared column norms. Page 9 proves the claim.

**Consequence for the ends.** Keep only $0\le p_m\le6w$ before translation on the positive side and $-6w\le p_m<0$ on the negative side. For the discarded part use the momentum formula on p. 7: $|y-p_m|\ge2w$. The summed square tail is negligible by (5), using $\sup_y s\sum_m(1+|y-ms|)^{-12}=O(1)$. The kept columns are, after translation, indexed by $I$. By (8) they are $A$ times a block of norm at most one, plus rank $O(w^2)$ and negligible error: the block contracts channel coefficients with the sampled mask separately at each $m$.
