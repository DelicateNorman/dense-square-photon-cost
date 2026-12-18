# An elementary upper comparison

We recall the pulse from the [original proposal](https://github.com/DelicateNorman/dense-square-photon-cost/blob/2f379530a6502d41e27bb763d829514375c81f1f/pulse.md) so the conclusion is independent of sharper upper bounds. Take an integer $1\le d\le n$, $r=n+d$, $h=ds$. The real even envelope is
$$
 \sqrt L\,g(x)=
 \begin{cases}
 1,&|x|\le(L-h)/2,\\
 \cos\big(\pi(|x|-(L-h)/2)/(2h)\big),&(L-h)/2<|x|<(L+h)/2,\\
 0,&\text{otherwise}.
 \end{cases}
$$
Its squared translates by $L$ sum to $1/L$ by complementary angles, so it has unit norm. Take the equal mixture of $e^{2ip_jx}g(x)$ for
$$
         p_j=(L/r)(j-(r-1)/2),\qquad 0\le j<r .
$$
In the moment at $s(u+iv)$ the factors $e^{-2ip_jsu}$ cancel unless $r$ divides $u$. For nonzero multiples, the shift is at least $rs=L+h$, giving zero overlap by support. At $u=0$ use the periodized square. All constraints are exact.

The kinetic moment is $\|g'\|^2/4+\sum_j p_j^2/r=\pi/(16d)+L^2(1-r^{-2})/12$ by integration. The position excess over $L^2/12$ is at most $h^2/2$: fold both outer halves of the tapers back by $L$ and use $4\int_0^{h/2}u\,du$. Thus the photon excess is $O(1/d+d^2/n)$.

For overhead $k(n)\to\infty$ take $d=\min(k(n),\lfloor n^{1/3}\rfloor)$. This gives $o(1)$, also proving $m_\infty(n)=B_n+o(1)$ by (7)–(8) for finite ranks and the unrestricted lower bound below. If the overhead does not diverge, it stays bounded along some subsequence, and (1) applies there by monotonicity.
