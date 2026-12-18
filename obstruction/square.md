# Nine Fourier modes

Denote by $Q_{ab}$ the two-variable Fourier coefficients of $Q$ in the usual positive exponent convention, and write
$$
          T(t,y)=\sum_{|a|,|b|\le1}Q_{ab}\,e^{2\pi i(at+by)}.
$$
Using (10) in each of the two gauges gives
$$
 \begin{aligned}
  \sum_{|a|\ge2,b}(1+4\pi^2a^2)\|Q_{ab}\|_F^2 &\le C D_Y,\\
  \sum_{a,|b|\ge2}(1+4\pi^2b^2)\|Q_{ab}\|_F^2 &\le C D_X .
 \end{aligned}
$$
Outside the square, charge each term to a coordinate of larger absolute value, breaking ties arbitrarily. This gives
$$
                  \|Q-T\|_{H^1}^2\le 2C(D_X+D_Y),            \tag{11}
$$
where the norm uses the integrated Frobenius squares of the field and both derivatives. The approximants $B$ in (10) can be completely different; these are estimates of coefficients of $Q$ itself.

Suppose (1) were false for some fixed $k$. There would be a sequence of finite-energy probes of ranks at most $n+k$, possibly with varying $n$, for which $D_X+D_Y\to0$. There is no need to assume attainment of the infima. The corresponding sequence of $Q$'s satisfies
$$
  \|Q\|_{L^2}^2=k,\qquad
  \|T\|_{L^2}^2\le k,\qquad
  \|Q-T\|_{H^1}\longrightarrow0,\qquad
  \mathcal C(Q)=1 .
$$
One cannot yet pass to a finite-dimensional limit by simply counting the modes: the coefficient matrices can grow. The next step removes that difficulty.
