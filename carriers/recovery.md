# Recovering exact probes

For the reverse inequality choose any finite-cost competitor in (12) with transition interval $[-a,c]$, $a,c\ge0$, $a+c<b$. For finite $b$ there is no loss in taking the strict inequality for the infimum: replacing $\phi(t)$ by $\phi(t/\lambda)$ with $\lambda\uparrow1$ from below scales the derivative cost by $1/\lambda$ and the potential by $\lambda^2$.

For large $n$, $a+c<b_n$ and the transition is strictly inside $I$. For $0<x<L$ set
$$
 t=(x-L/2)/\ell_0,\qquad
 \sqrt L\,g(x)=\cos\phi(t),\qquad
 \sqrt L\,g(x-L)=\sin\phi(t),
$$
and put $g$ equal to zero outside $[-L,L]$. The two prescriptions agree at the join in the sense of traces: both tend to $1/\sqrt L$ at position zero, and they vanish at the two outside ends. Thus this is an energy-domain envelope.

The squared translates sum to $1/L$. The support is contained in
$$
       [-L/2-a\ell_0,\ L/2+c\ell_0],
$$
of length less than $A$. Hence (6) holds exactly and gives every required moment. Only the components $0,-1$ occur in (8), so both the angle derivative and weighted potential estimates are equalities:
$$
                         n^{1/3}d(g)={\cal J}(\phi).
$$
Taking the infimum gives the desired upper limit $J(b)$ and finishes the proof.

**Scope.** Equation (5) was obtained from the particular mixture (2); even just switching to unrelated component envelopes invalidates that reduction in general. The [compression construction](https://github.com/DelicateNorman/dense-square-photon-cost/tree/b946942c791992d78b7e972a81e23946237a274f/compress) already reaches the unrestricted first correction with logarithmically squared overhead outside this family. We have not shown what the best general probe of rank $n+1$ does at that scale.
