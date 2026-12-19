# 8. Loss at the corner

Before translation, first count only the lines through zero. For each outcome and coordinate put $h_\sigma(X)=(-\sigma X)_+^{1/2}$ or use $h_\tau(Y)$ analogously. The corresponding contribution is the sum of squared Hilbert–Schmidt norms of
$$
           h_\sigma(X)d_i(Y)d_j(X) F_{\sigma\tau}^{1/2}
$$
or the momentum counterpart. Move the weight to just before the last factor. After this move the direct-sum norm over all indices, outcomes and both coordinates is at most $\sqrt C$, since
$$
             \sum_{i,j}d_j(X)d_i(Y)^2d_j(X)\le I.
$$

The error in that norm is $O(\sqrt{\log w/w})$. Indeed drop the effect by contraction in the commutator term. In position the squared kernel sum is bounded after setting $t=x-x'$ by
$$
 \|K_d(t)\|^2\int_{|x'|\le4w}
              |h_\sigma(x'+t)-h_\sigma(x')|^2 dx' .
$$
In momentum the short support is on the other side, giving the same estimate. The inner integral is $O(t^2(1+\log_+(w/|t|)))$: use the square-root modulus within $2|t|$ of zero and the squared derivative bound outside. For $|t|\ge1/w$ integrate using $\int t^2\|K_d(t)\|^2dt=O(1/w)$. Below $1/w$ use $\|tK_d(t)\|=O(1)$ from p. 4. This proves the error estimate, also justifying passage from Schwartz test functions by density.

Other line charges vanish in momentum. In position they require $|x|\ge L$ before translation. Drop the effects and integrate as at the end of p. 7 using $|x'|\le4w$ and (5). Consequently
$$
                    D(E)\le C+O(\sqrt{\log w/w}).              \tag{7}
$$
