# Consequences at small overhead

Use $\epsilon=1/16$, so the left side of (10) exceeds one. For large $n$, if $E<1/64$ then (8) forces a value of $q$ below $\epsilon$ on $[-2,-1]$ and above $1-\epsilon$ on $[1,2]$. Otherwise one of the potential integrals alone is at least $2\pi\epsilon$. The angle must therefore change by more than one in length at most four, implying $1<16\pi E$, a contradiction. This argument does not use a bound on $b$.

Now suppose $k\le n/4$. If either value required for (10) is absent from $I_0$, integrate on $[-D/4,-D/8]$ or its reflection to get
$$
 E\ge\pi\epsilon D^2/32,\qquad d(g)\ge\pi\epsilon n/32.
$$
Otherwise (9)–(10) give
$$
 (\pi/2-2\arcsin\sqrt\epsilon)^2
       \le 4\pi k d(g)+40d(g)^2/\epsilon^2.                    \tag{11}
$$
For $\epsilon=1/16$ the right side is less than one if $d(g)\le1/(120k)$, even for $k=1$. For $k>n/4$ the already proved $E\ge1/64$ suffices. This proves (4).

Finally take $k\to\infty$ with $k=o(n^{1/3})$. Choose envelopes within $o(1/k)$ of the infimum. By the upper bound $d(g)=O(1/k)$, so for every fixed $0<\epsilon<1/2$ the alternative $d(g)\ge\pi\epsilon n/32$ is eventually impossible. In (11) take the lower limit and then let $\epsilon$ decrease to zero. We get $\liminf k d_{n,k}\ge\pi/16$. Together with the explicit $g_{ks}$ this proves the first limit. It is essential that $k$ diverge: at $k=1$ the quadratic term in (11) cannot be dropped.
