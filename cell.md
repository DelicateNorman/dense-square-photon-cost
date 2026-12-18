# From photons to weighted line errors

For any $R>0$, average the partial-sum diagonal on the coherent circle of squared radius $R$. This bounds $B_{kk}\le e^R k!/R^k$. Positivity bounds $|B_{jk}|\le\sqrt{B_{jj} B_{kk}}$. Matrix entries converge along an increasing exhaustion by Cauchy–Schwarz on the increments. The coherent series after removing the Gaussian is dominated on $|z|<\sqrt R$ locally by geometric series. Its limiting diagonal therefore equals one (with the Gaussian), first almost everywhere, then everywhere. Coefficient comparison gives the identity matrix in the number basis. Thus $B\le I$ on finite vectors and hence everywhere, proving (2).

For a positive operator $T$ and nonnegative weight $b(Z)$ of $Z=X$ or $Y$, write $[b(Z),T]_{\rm tr}$ for the nonnegative trace of the sandwich, possibly infinite. Use bounded spectral truncations and monotone trace limits; equivalently it is $\|b(Z)^{1/2} T^{1/2}\|_2^2$ with Hilbert–Schmidt norm, by summing over a basis. We also use the abbreviation $\operatorname{tr}(bT)$ in this sense.

Put $p(x)=\operatorname{dist}(x,L(\mathbb Z+1/2))^2$. Each of $X,Y$ in $E/n$ is uniform modulo $L$ by the two axial families of moments, so has mean $p$-value $L^2/12$. Let $u_+=\max(0,u)$ and set
$$
 b(x)=\sum_{j\le0}(jL-x)_+ +\sum_{j\ge1}(x-jL)_+ .
$$
Then $(x-L/2)^2-p(x)=2L b(x)$, by telescoping differences of squared distances between consecutive cell centers. Hence the photon cost is exactly
$$
 \frac{L^2}6-\frac12+\frac{2L}n D(E),
 \qquad D(E)=\operatorname{tr}\big((b(X)+b(Y))E\big).          \tag{3}
$$
This holds also for infinite cost. A measurement at a vertex must decide on which side of each of the two lines through it to place the output cell. Formula (3) charges the distance to **every** incorrectly crossed line, not just the nearest one.
