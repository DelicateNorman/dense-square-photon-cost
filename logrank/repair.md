# 12. Cutting and restoring the frame

Retain the singular values of $V$ strictly above $L^{-24}$ and put $E_0$ equal to the corresponding part of $VV^*$. Equation (9) bounds its rank by $n+K w^2$ for an absolute $K$ by the minimax principle. We have
$$
             0\le R=E-E_0\le L^{-48}I.
$$
To apply the restoration estimates of [our compression note](https://github.com/DelicateNorman/dense-square-photon-cost/blob/b946942c791992d78b7e972a81e23946237a274f/compress/proof.pdf), pp. 7–10, interchange position and momentum. Support in momentum lies in an interval inside $[-2L,2L]$ shorter than $2L$. We have $\operatorname{Tr}NE=O(L^4)$ by (7) and
$$
                   \operatorname{Tr}X^4 E=\|X^2 V\|_2^2=O(L^6).
$$
Indeed differentiate twice in momentum. For the broad block the frequencies $x_j$ are at most $L$ and p. 4 bounds the mask derivatives. For the ends sum over all $m$ before restricting signs. In terms with $j=0,1,2$ derivatives on the transformed plane waves with taper, Parseval on $[0,L]$ gives at each $y$ a sum of squares
$$
            \frac1\pi\int_0^L (2x)^{2j}|a_0(x)|^2dx=O(L^{1+2j}).
$$
The differentiated or undifferentiated $d$ has squared integral $O(w)$. For (6) drop the effects and use the mixed kernel $d_i(y)e^{-2ixy}d_j(x)/\sqrt\pi$; the position translation adds at most frequency $2L$. The same bound follows. These estimates hold first for finite sums and pass by positivity.

Consequently the cited estimates give $T=\sum_\gamma\alpha_\gamma(R)$ with $\|T\|=O(L^{-29/2})$ and $\|[Z,T]\|=O(L^{-8})$ for both $Z=X,Y$. Fourier exchange preserves this grid and the needed estimates up to signs.
