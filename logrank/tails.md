# 4. Bounds independent of channel count

For $p=a_0,d$, write $K_p(t)=\pi^{-1}\int p(x)e^{2itx}dx$, using the vector norm when needed. We have
$$
 \|p'\|_{L^1}=O(1),\quad \|p'\|_{L^2}^2=O(1/w),
 \quad \|p''\|_\infty=O(1).
$$
Indeed derivatives are supported on length $O(w)$ and the first derivative is $O(1/w)$ pointwise. For the vector part differentiated on $h$, use
$\|v(z)-m(y)\|\le C_0(1+|z-y|)/w$ and uniform Gaussian moment bounds for $h'$; the term with $m'$ is immediate. Two derivatives work the same way, without needing two powers of $1/w$.

For a fixed large $M$ in (3) we have
$$
         \|K_p(t)\|\le L^{-300}(1+|t|)^{-12},
                                      \qquad |t|\ge w.         \tag{5}
$$
Here are details. For $h,q$ their transforms are bounded by
$$
       C_1(e^{-c t^2}+e^{-cw^2}(1+|t|)^{-16})
$$
for absolute positive constants: subtract the corresponding full Gaussian with the same prefactor and use up to sixteen integrations by parts on the difference. Thus $K_{a_0}$ and the transform of $m-(1,0)$ obey this bound times $O(L)$, by convolution. For the residual channels restrict to $|z|\le5w$, since elsewhere the product vanishes. Subtract $(1,0)$ from both $v(z)$ and $m(y)$. For the latter term convolve the last transform estimate with the one for $h$ (translation adds only a phase). The same type of bound follows by Gaussian convolution and splitting at half the argument for polynomial tails. Taking the $L^2_z$ norm costs at most $\sqrt{10w}$. This gives (5) on increasing $M$.
