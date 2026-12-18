# A localization estimate

For $w\ge2$, take real smooth compactly supported masks $a,b$ between zero and one. Assume $\|b'\|_1=O(1)$ and $\|b'\|^2=O(1/w)$. Let $a$ have support in $[-2w,2w]$. Set $h(x)=\sqrt{x_+}$. For either $K=a(X)b(Y)$ or $K=b(Y)a(X)$,
$$
       \|[h(X),K]\|_2^2=O\big((\log w)/w\big).                 \tag{6}
$$
No support length for $b$ enters the constant. Signs can be changed, and positions and momenta interchanged, with the short mask on the coordinate of $h$.

For the first ordering square the kernel and integrate at fixed difference $t$. The integral multiplying $|k_b(t)|^2$ is bounded by
$$
 \int_{|x|\le 2w}|h(x)-h(x-t)|^2\,dx
 \le C_0 t^2(1+\log_+(w/|t|)).
$$
For $|x|\le 2|t|$ use $|h(x)-h(x-t)|^2\le |t|$. Outside, negative $x$ contributes zero and positive $x$ gives at most $t^2/x$. The other order follows by adjoints. By Plancherel $\int t^2 |k_b|^2=O(1/w)$. For $|t|\ge 1/w$ the logarithm is at most $2\log w$. On the remaining range use $|t k_b|\le\|b'\|_1/(2\pi)$ and integrate the logarithm directly.

All these kernels for compact smooth masks can first be used on Schwartz functions. The localized products and their products with polynomial weights on either side are Hilbert–Schmidt, as follows from compact support in one coordinate and rapid decay of the convolution kernel. Hence the norm comparisons extend by density. The square-root weight, unlike a discontinuous sign, allows the commutator cost to vanish as the localization length grows.
