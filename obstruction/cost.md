# Position and momentum in the same variables

Let $D_X=\operatorname{Tr}X^2\rho-L^2/12$, $D_Y=\operatorname{Tr}Y^2\rho-L^2/12$. Their sum is the excess over $B_n$. Traces use positive quadratic forms.

Write $x_j=(j+t)/n-1/2$ and denote the coefficients of (2) by $u_{j\ell}(t)$ in the displayed **negative** exponential convention. Then
$$
             D_X=\pi\int_0^1\sum_{j,\ell}
                   (\ell^2+2x_j\ell)\|u_{j\ell}(t)\|^2\,dt .   \tag{7}
$$
Indeed physical position is $L(x_j+\ell)$, the density measure supplies $s/L=1/n$, and each row has squared coefficient sum one. Also $\int\sum_j x_j^2=n/12$.

For the kinetic moment use $\operatorname{Tr}Y^2\rho=(4\pi)^{-1}\iint\|\partial_t U\|_F^2$ since $sL=\pi$. At fixed $y$ let $\xi$ run through the $n$ solutions in $[-1/2,1/2)$ to $n\xi=y\bmod1$. The columns $n^{-1/2}(e^{2\pi i j\xi})_j$ form a unitary $F_y$ diagonalizing $S_y$ with eigenvalues $e^{2\pi i\xi}$. Set
$$
 V(t,y)=\operatorname{diag}(e^{-2\pi i\xi t})F_y^*U(t,y).
$$
It has periodic $H^1$ slices in $t$ for almost every $y$ by (3). Expand row $\xi$ as $\sum_a v_{\xi a}(y)e^{2\pi iat}$. Its squared coefficient sum is one. Therefore
$$
           D_Y=\pi\int_0^1\sum_{\xi,a}
                   (a^2+2\xi a)\|v_{\xi a}(y)\|^2\,dy,         \tag{8}
$$
since $\int_0^1\sum_\xi \xi^2\,dy=n\int_{-1/2}^{1/2}\xi^2\,d\xi=n/12$. No $y$ derivative of $V$ is taken. Both losses are nonnegative; both matrices give **the same** $Q=I_r-U^*U=I_r-V^*V$.
