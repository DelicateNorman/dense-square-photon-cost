# The row frame

Fix $r=n+k$. Write $\rho=\sum_{a=1}^r |g_a\rangle\langle g_a|$, absorbing weights and padding with zeros if necessary. Use the row $h(x)=\sqrt L\,(g_a(sx))_{a=1}^r$ and define a matrix $U$ on $[0,1]\times\mathbb T$, $\mathbb T=\mathbb R/\mathbb Z$, by the rows
$$
 U_j(t,y)=\sum_{\ell\in\mathbb Z} h(j+t-n/2+n\ell)e^{-2\pi i\ell y},
                     \quad 0\le j<n.                         \tag{2}
$$
Write $\|\cdot\|_F$ for Frobenius norm. By Parseval $\iint\|U\|_F^2=\int\|h\|^2=n$. Also $U\in H^1$: the $t$ derivative uses $h'$ and the $y$ derivative uses the coefficients times $-2\pi i\ell$, square summable after integration since $xh\in L^2$. The identity
$$
 U(1,y)=S_y U(0,y),\qquad
 S_y(v_0,\ldots,v_{n-1})^{\mathsf T}
 =(v_1,\ldots,v_{n-1},e^{2\pi i y}v_0)^{\mathsf T}             \tag{3}
$$
holds in traces by reindexing the last row. One may first use smooth compactly supported functions and pass in $H^1$ by approximation in the common graph norm, for each fixed $n$.

For integer $u,v$, the displacement moment at $s(u+iv)$ is up to a phase
$$
     \frac1n\int_{\mathbb R} h(x-u)h(x)^*e^{2\pi ivx/n}\,dx.
$$
Thus Fourier uniqueness on a period, including normalization, gives
$$
             \sum_{\ell}h(x+n\ell-u)h(x+n\ell)^*=1_{u=0}
                                                               \tag{4}
$$
for almost every $x$ and every $u$. The periodized products are integrable by Cauchy–Schwarz. At $x=j+t-n/2$ take $u=j-j'-nm$. The left side is the coefficient of $e^{-2\pi imy}$ in $U_{j'}U_j^*$. Hence $UU^*=I_n$ almost everywhere.
