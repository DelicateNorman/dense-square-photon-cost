# 9. How short strips cost rank

We use approximation in **operator norm**, always allowing negligible error. A family of columns denotes its synthesis operator; a squared Hilbert–Schmidt bound sums the squared norms over all columns, including channel indices.

Let $P,Q$ restrict respectively position and momentum to a bounded number of intervals each of length $O(w)$, with centers allowed to depend on $L$. Then $PQ$ can be approximated to error $L^{-200}$ with rank $O(w^2)$. Indeed on each rectangle remove the separable phases involving the centers. In the mixed kernel use the first $\lceil C_4 w^2\rceil$ Taylor terms of $e^{2ixy}$ in centered coordinates. Here $|2xy|\le C_5 w^2$ and the remainder after $r$ terms is at most $(e C_5 w^2/r)^r$. Use a sufficiently large fixed $C_4$ and (3); the Hilbert–Schmidt estimate costs only a factor $O(w)$.

Thus for a map $T$ of norm $O(L^{10})$ with both $(I-P)T,(I-Q)T$ negligible we can use rank $O(w^2)$: first approximate by $PQT$. This counts output directions, regardless of how many inputs there are.

**Corner blocks.** Take the union of the $5w$ neighborhoods of $0,L$ in each coordinate. There is no momentum tail. In position discard the effects by contraction and apply the kernel estimate of p. 7 with weight one outside the neighborhoods and support $|x'|\le4w$ before translation. The tail is negligible by (5). Thus all the corner blocks together have the stated approximation.

**Discrete version.** Put
$$
        I=\{0\le m<n:\min(p_m,L-p_m)\le6w\},\qquad r=|I|.
$$
Restrict the isometric partial Fourier matrix $F_{jm}=n^{-1/2}e^{2\pi i jm/n}$, $m\in I$, to sample rows $x_j$ within $4w$ of either endpoint. The same Taylor expansion works entrywise with error $L^{-200}/\sqrt n$, hence also gives negligible operator error at rank $O(w^2)$.
