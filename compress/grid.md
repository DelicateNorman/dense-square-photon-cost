# A bound on the full grid

Suppose $h_i\in\operatorname{Dom}Y$ have support in a common interval of length below $2L$. Let $B_j=\sum_i\|Y^j h_i\|^2<\infty$ for $j=0,1$. Then
$$
 \sum_{\gamma,i}|W_\gamma h_i\rangle\langle W_\gamma h_i|
      \le b(h)I,\qquad
 b(h)=2(B_0+4s\sqrt{B_0 B_1}),                                \tag{8}
$$
where $\gamma$ runs over (2). In fact, comparison on consecutive intervals of length $s$ gives, for one window $h$,
$$
 \sup_t s\sum_{\ell\in\mathbb Z}|h(t+\ell s)|^2
    \le\|h\|^2+s\int |(|h|^2)'|
    \le\|h\|^2+4s\|h\|\|Yh\|.
$$
Take the continuous representative. At fixed position shift $jL$, sum the squared overlaps with a test vector $v$ over momentum shifts $kL$. By Fourier series Parseval on $[0,s]$, since $Ls=\pi$, the sum for one window is
$$
       s\int_0^s\left|\sum_\ell
       \overline{h(t+\ell s-jL)}\,v(t+\ell s)\right|^2\,dt .
$$
The Weyl phase outside the integral disappears on squaring. Cauchy–Schwarz in $\ell$ and the preceding bound leave only the squared norm of $v$ on the shifted support interval, times the bound. Each point meets at most two translated intervals. Summing in $j,i$ and applying Cauchy–Schwarz again gives (8).

Apply (8) to $f=(f_i)$ and the families $Yf,Xf$:
$$
 b(f)=O(L^{-29/2}),\qquad b(Yf)=O(L^{-3/2}),\qquad
 b(Xf)=O(L^{-25/2}).
$$
For the last family $B_0=O(L^2 A_0)$ and $B_1=O(L^2 A_1+A_0)$ by the product rule on $J_*$. Weak derivatives retain this support.
