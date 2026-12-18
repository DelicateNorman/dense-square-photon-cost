# The transition scale

For $0<b\le\infty$ let $J(b)$ be the infimum of
$$
 {\cal J}(\phi)=\int_{\mathbb R}
    \left(\frac{|\phi'|^2}{4\pi}
      +2\pi(-t)_+\sin^2\phi+2\pi t_+\cos^2\phi\right)dt         \tag{12}
$$
over locally absolutely continuous functions valued in $[0,\pi/2]$, equal to zero to the left and $\pi/2$ to the right of some finite interval **containing zero** of length at most $b$. When $b=\infty$ there is no bound on its finite length. Linear interpolation gives finiteness and the argument on $[-2,2]$ gives $J(b)\ge1/64$.

Let $b_n=k/n^{1/3}\to b>0$, possibly infinite. Choose envelopes with $E$ within $o(1)$ of the scaled infimum, along a subsequence attaining its lower limit. The upper bound already proved makes $E$ bounded. Denote their angles by $\phi_n$. On compact intervals the derivative bound from (8) gives uniform $1/2$-Hölder control. A diagonal subsequence converges locally uniformly to an angle $\phi$, with derivatives converging weakly in $L^2$ on each compact interval. Thus, first on bounded intervals and then by exhaustion,
$$
            {\cal J}(\phi)\le\liminf E.
$$
Finite cost implies $\phi(-\infty)=0$, $\phi(+\infty)=\pi/2$: deviations bounded away from these limits would persist on intervals of fixed positive length by the same Hölder bound, violating the weighted integral.

If $b$ is finite, (9) implies
$$
             |\{0<\phi<\pi/2\}|\le b .                         \tag{13}
$$
Indeed on every compact interval the strict level set $\epsilon<\sin^2\phi<1-\epsilon$ has measure at most $b$ by local convergence and (9) with $D\to\infty$. Exhaust the line and send $\epsilon$ to zero. This controls measure rather than diameter. The distinction is handled next.
