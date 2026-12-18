# Restoring the exact equations

Let $T=\sum_\gamma\alpha_\gamma(R)$. This positive operator has norm at most $b(f)$ by (8). For $Z=X,Y$ we claim
$$
       \|[Z,T]\|\le 2\sqrt{b(f)b(Zf)}=O(L^{-8}).                \tag{9}
$$
First test as a form on $\operatorname{Dom}Z$. Each rank-one summand gives the difference of the outer products with vectors $W_\gamma Zf_i,W_\gamma f_i$ in either order. The real constants in $W_\gamma^*ZW_\gamma-Z$ cancel **within** that summand. Both mixed series converge absolutely in matrix elements and give bounded operators by (8) and Cauchy–Schwarz. If $K$ is their difference, then for $u,v\in\operatorname{Dom}Z$,
$$
       \langle Zu,Tv\rangle=\langle u,TZv+Kv\rangle.
$$
Self-adjointness gives $Tv\in\operatorname{Dom}Z$ and identifies the commutator, proving (9).

For large $L$ let $G=(I-T)^{-1/2}$. Since $\|T\|<1/2$ the power series and its differentiated majorant converge, giving
$$
       \|G-I\|=O(L^{-29/2}),\qquad \|[Z,G]\|=O(L^{-8}).
$$
Indeed for the $p$th power the commutator bound is $p\|T\|^{p-1}\|[Z,T]\|$, and closedness of $Z$ passes domain preservation to the limit.

Every grid displacement commutes with $T$ by reindexing, hence also with $G$. Thus
$$
         E'=G E_0 G,\qquad
         \sum_\gamma\alpha_\gamma(E')=G(I-T)G=I.
$$
Invertibility gives rank $m$. This uses the canonical tight-frame correction (compare [Janssen and Strohmer, Eq. (7)](https://arxiv.org/abs/math/0010245v1)); the estimates on both commutators are needed here to control photons.
