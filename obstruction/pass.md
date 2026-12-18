# The integral survives the limit

The limit is a rank-$k$ orthogonal projection everywhere. For instance, take a further subsequence converging pointwise almost everywhere in Hilbert–Schmidt norm. This preserves the projection identities (also convergence in operator norm), and preserves the squared Hilbert–Schmidt norm $k$. Continuity of $Q_*$ extends these properties to every point.

We verify convergence of the integrals directly. By (11) and compactness, the first derivatives converge strongly in $L^2$ of Hilbert–Schmidt operators. Thus
$$
              [Q_t,Q_y]\longrightarrow[(Q_*)_t,(Q_*)_y]
$$
in $L^1$ of trace-class operators: use $\|AB\|_1\le\|A\|_2\|B\|_2$ in Schatten norms, expand the difference and apply Cauchy–Schwarz in the torus variables. Multiplication on the left by $Q$ does not enlarge this error. For the remaining term
$$
         \operatorname{tr}\big((Q-Q_*)[(Q_*)_t,(Q_*)_y]\big)
$$
use $L^2$ convergence of $Q$ and boundedness of the fixed polynomial derivatives. Hence
$$
                          \mathcal C(Q_*)=1.                  \tag{12}
$$
The conclusion does not follow from weak derivative convergence alone.

The contradiction now concerns just a smooth projection in dimension $9k$. Its entries are Laurent polynomials in $e^{2\pi i t},e^{2\pi i y}$. The required vanishing is related to the obstruction to strictly local exactly flat Chern bands of [Chen, Mazaheri, Seidel and Tang](https://arxiv.org/abs/1311.4956v2), especially Sections 4–5; see also [Read](https://arxiv.org/abs/1608.04696v3) on compactly supported Wannier functions. For clarity we prove exactly the version we need next.
