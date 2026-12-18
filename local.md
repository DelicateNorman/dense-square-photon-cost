# From any lattice seed to one corner

Take a smooth even $g=g_L$ equal to one for $|x|\le L/4$, zero for $|x|\ge L/2$, with $0\le g\le1$, by scaling a fixed smooth cosine taper. Choose it so the signed complementary masks $a_\pm$ of p. 8 are smooth as well, with derivative norms squared $O(1/L)$. Use $K=g(X)g(Y)$ in that construction. For any feasible seed $E$ of finite cost replace $KK^*/4$ there by
$$
             K A_{\sigma\tau} K^*,\qquad
 A_{\sigma\tau}=\sum_{j:\sigma(j)=\sigma,\ k:\sigma(k)=\tau}E_{jk},
 \qquad \sigma(j)=\begin{cases}+,&j\ge0,\\-,&j<0.\end{cases}
$$
These four $A$'s sum to $I$. The exterior terms cost $O(1/L)$ by (5).

For the central cost form the Hilbert–Schmidt norms of $hK A_{\sigma\tau}^{1/2}$ for both weights $h=(-\sigma X)_+^{1/2},(-\tau Y)_+^{1/2}$ and all signs. Move $h$ to the right of $K$. The error in the direct-sum norm is $O(\sqrt{\log L/L})$ by (6). The reordered squared norm is at most $D(E)$, as follows.

For the $X$ cost use $h_j=(-\sigma(j)X)_+^{1/2}$; the squared norm after reordering sums to $\sum_{j,k}\|K h_j E_{jk}^{1/2}\|_2^2$, by (2) and positive trace additivity. Translate each summand back to $E$. At fixed $j$ the factors from $K^*K$ satisfy
$$
 \sum_k \alpha_{-(j+ik)L}(K^*K)\le I .
$$
Indeed $K^*K=g(Y)g(X)^2g(Y)$; bound the middle by one and use disjoint translates. For the $Y$ cost sum first over $j$, now using that the middle factors sum to at most one. The translated $X$ weights squared are $(-\sigma(j)(X+jL))_+$, summing to $b(X)$ of p. 3; likewise for $Y$. This proves the claimed bound. Thus
$$
            C\le \left(\sqrt{D(E)}+O(\sqrt{\log L/L})\right)^2+O(1/L).
$$
In particular $D(E)\ge C-O(\sqrt{\log L/L})$, trivially also when $D(E)\ge C$.
