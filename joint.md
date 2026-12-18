# A finite joint cost and exterior decisions

Write $\Pi_\sigma(Z)=1_{\sigma Z>0}$. For real bounded $h$ constant on each tail with square integrable weak derivative, one directional crossing obeys
$$
 \|X_+^{1/2} h(Y)\Pi_-(X)\|_2^2
 =\frac12\int_0^\infty t^2 |k_h(t)|^2 dt
 =\frac{\|h'\|^2}{16\pi},\qquad
 k_h(t)=\pi^{-1}\int e^{2ity}h(y)\,dy.                        \tag{5}
$$
Indeed set $t=x-x'$ with $x>0>x'$ and integrate $x$ from zero to $t$. Off zero the distributional kernel is obtained by dividing the transform of $h'$ by $-2it$; use compactly supported tests away from the separating point and extend by the finite kernel norm. A diagonal delta does not contribute. Plancherel and reality give the last equality. The same bound holds for reversed signs or exchanged variables.

Take $g(x)=\cos(\pi x/(2b))$ on $[-b,b]$, zero elsewhere. Let $a_\sigma=\Pi_\sigma\sqrt{1-g^2}$ and $K=g(X)g(Y)$. Use as the joint effect for $(\sigma,\tau)$ the sum
$$
 a_\sigma(X)\Pi_\tau(Y)a_\sigma(X)
 +g(X)a_\tau(Y)\Pi_\sigma(X)a_\tau(Y)g(X)
 +KK^*/4.
$$
The effects sum to $I$. The first term incurs only $Y$ error, bounded in total by $2\sum\|a_\sigma'\|^2/(16\pi)$. For the second term's $X$ errors discard $g(X)$ by contraction and use (5) for $a_\tau(Y)$. For its $Y$ errors sum over $\sigma$ first and use $a_\tau(Y)^2\le\Pi_\tau(Y)$ with (5) for $g(X)$. Thus the first two terms together cost at most $3\pi/(32b)$.

For $KK^*$ the $|X|$ trace is $b^3(1/2-2/\pi^2)/\pi$ by integration. The $|Y|$ trace exceeds this by at most $b\int |t||k_g(t)|^2 dt\le b/4$, using $|y+t|\le|y|+|t|$ in the momentum kernel and $\|k_g\|\|t k_g\|=\|g\|\|g'\|/(2\pi)$. The last term of the measurement costs half the sum of the two traces. Taking $b=.9$ gives $C<.509$.
