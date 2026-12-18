# The carrier restriction and the estimates

For $1\le k\le n$, put $r=n+k$. Use equal weights on the $r$ vectors
$$
 e^{2ip_jx}g(x),\qquad p_j=\frac Lr\left(j-\frac{r-1}{2}\right),
 \qquad 0\le j<r.                                              \tag{2}
$$
Here $g$ is any unit vector with $g',xg\in L^2(\mathbb R)$ satisfying the displacement constraints for this mixture. A common carrier offset can go into $g$. The vectors are independent: a nonzero exponential polynomial cannot vanish on a set of positive measure. Define
$$
 d(g)=\|g'\|^2/4+\|xg\|^2-L^2/12,\qquad d_{n,k}=\inf_g d(g).
$$
The photon infimum in this class is
$$
           \pi n/6-1/2+d_{n,k}-\pi n/(12r^2),                  \tag{3}
$$
since the mean carrier vanishes and their mean square is $L^2(1-r^{-2})/12$.

**Theorem.** For all sufficiently large $n$, uniformly for $1\le k\le n$,
$$
 \max\left\{\frac1{120k},\frac1{64 n^{1/3}}\right\}
 \le d_{n,k}\le O\left(\max\{1/k,n^{-1/3}\}\right).            \tag{4}
$$
More precisely along any sequence with $n\to\infty$,

* if $k\to\infty$ and $k=o(n^{1/3})$, then $k d_{n,k}\to\pi/16$;
* if $k/n^{1/3}\to b\in(0,\infty]$, then $n^{1/3}d_{n,k}\to J(b)$, a positive finite one-dimensional infimum given below.

For $k=1$ the uniform lower bound and (1) leave a gap even in this restricted family. Formula (3) changes $d$ by only $O(1/n)$ when measuring the excess above $\pi n/6-1/2$.
