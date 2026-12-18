# Counting the retained modes

Cut $V$ at singular value $\tau=L^{-24}$, retaining values **strictly greater** than $\tau$. Let $U$ be the span of the retained right singular vectors, of finite dimension $m$. Write
$$
 E_0=V1_U V^*,\qquad R=E_w-E_0,\qquad
 \operatorname{rank}E_0=m,\quad 0\le R\le L^{-48}I,
$$
where $1_U$ is orthogonal projection. Intersect $U$ with the kernels of both escape approximants. The dimension lost is $O(w^2)$ by (3). On this intersection $\|Vh\|\ge\tau\|h\|$, and the two exterior norms are each at most $L^{-28}\|h\|$.

Consequently every unit vector $v$ in its image under $V$ satisfies
$$
         \|v-QPv\|\le\|(I-Q)v\|+\|(I-P)v\|\le 2L^{-4}.
$$
Sum $\|QPv\|^2$ over an orthonormal basis of that image, of dimension $d$. This yields
$$
      d(1-2L^{-4})^2\le\|QP\|_2^2=L^2/\pi=n.
$$
Thus $d\le n+O(L^{-2})$, hence $d\le n$ by integrality for large $L$. Injectivity on $U$ now gives $m\le n+O(w^2)$.

**Independent comparison.** For the sharp crossing one can also set $P_0=1_{[0,2w]}(X)$ and $T_0=P_0QP_0$. The larger crossing $B_0=P_0Q(I-P_0)$ has $B_0B_0^*=T_0-T_0^2$. Centering the band gives angular half-width $L$, so the prolate parameter is $wL$. [Karnik, Romberg and Davenport, Theorem 3](https://arxiv.org/abs/2006.00427v2) bounds the number of eigenvalues of $T_0$ in $(L^{-62},1-L^{-62})$ by $O(\log^2 L)$. Only these can give singular values above $L^{-31}$; restrict the input further to the negative half-line. This alternative is not needed in the proof.
