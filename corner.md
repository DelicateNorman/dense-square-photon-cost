# The universal sign cost

Let $F_{\sigma\tau}\ge0$, $\sigma,\tau\in\{+,-\}$, sum to $I$. The signs name the output guesses for $X,Y$ respectively. Define
$$
 C_X(F)=\sum_{\sigma,\tau}\operatorname{tr}((-\sigma X)_+ F_{\sigma\tau}),
 \qquad C_Y(F)=\sum_{\sigma,\tau}\operatorname{tr}((-\tau Y)_+ F_{\sigma\tau}),
 \qquad C=\inf_F(C_X+C_Y).
$$
These are **unweighted operator traces** of the indicated losses, not expectations in a chosen state. Their meaning is as on p. 3. The positive unit ball is weak-operator compact, and these traces are lower semicontinuous by taking bounded weight truncations and finite orthonormal sums. Thus the minimum exists; finiteness is shown on p. 8.

Let $B=F_{++}+F_{-+}$ and $Q=1_{Y>0}$. For unit vectors $u,v$ supported on positive and negative positions respectively, use the finite norms in
$$
 |\langle u,Q v\rangle|^2\le (C_X+C_Y)
 \left(\||X|^{-1/2}u\|^2+\||X|^{-1/2}v\|^2+
                  \||Y|^{-1/2}v\|^2\right).                     \tag{4}
$$
To verify it, split $B$ into its two terms. The $F_{++}$ term in the matrix element is bounded by $\|F_{++}^{1/2}v\|$, hence by
$$
       \sqrt{\operatorname{tr}((-X)_+ F_{++})}\,\||X|^{-1/2}v\|.
$$
This uses $v=(-X)_+^{1/2}|X|^{-1/2}v$ and the Hilbert–Schmidt bound. Similarly use $u$ for $F_{-+}$. For $B-Q=B(I-Q)-(I-B)Q$ bound the two terms using $(I-Q)v,Qv$, respectively, and the corresponding $Y$ error traces. Cauchy–Schwarz over the four terms gives (4).

The bound uses compatibility through the joint effects. Two independent ideal sign measurements would incur zero separate losses but violate (4).
