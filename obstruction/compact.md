# Fixed rank gives compactness up to constant unitaries

For each member of the sequence let $G=\{0,1/3,2/3\}^2$. Choose a shift $p\in\mathbb T^2$ so that $Q$ is a rank-$k$ projection at all nine $p+g$ and
$$
           \frac19\sum_{g\in G}\|Q(p+g)-T(p+g)\|_F^2
                          \le 2\|Q-T\|_{L^2}^2 .
$$
This follows by averaging over $p$, also when the right side vanishes. We use measurable representatives only at these good points; no point evaluation bound on $H^1$ is needed.

Let $E$ be the orthogonal projection onto the span of the nine ranges of $Q(p+g)$. Its rank is at most $9k$. The mapping $M\mapsto EME$ is an orthogonal projection in Frobenius norm. Since it fixes those nine values, discrete Parseval gives
$$
 \|T-ETE\|_{L^2}^2
    =\frac19\sum_{g\in G}\|(T-ETE)(p+g)\|_F^2
    \le 2\|Q-T\|_{L^2}^2 .
$$
Indeed the frequencies $-1,0,1$ are distinct modulo three on each axis, even with the common shift. The left side also controls the squared $H^1$ norm up to a factor $1+8\pi^2$ by finite support.

Now pad the ambient spaces by zero coordinates for $Q$ and $T$ inside one separable Hilbert space. Use **constant** unitary conjugations to put the ranges of $E$ inside the first $9k$ coordinates. These operations preserve (5) and all the estimates. After taking a subsequence the bounded polynomials $ETE$ in this fixed finite-dimensional space converge in $H^1$ to a polynomial $Q_*$ supported on the same nine modes. Consequently $Q\to Q_*$ strongly in $H^1$ as well. All infinite ambient norms here are Hilbert–Schmidt norms on operators, integrated on the torus.
