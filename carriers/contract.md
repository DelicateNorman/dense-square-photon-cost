# Compressing a possibly disconnected transition

Suppose first that (13) holds with $b<\infty$. Let $H=\{0<\phi<\pi/2\}$ and set
$$
                   z(t)=\int_0^t 1_H(u)\,du.
$$
This is nondecreasing; its range has length at most $b$. On each open component of $H$ it is a translation toward zero. Also $\phi'=0$ almost everywhere outside $H$, since at a differentiability point with value zero or $\pi/2$ we are at an extremum. Hence $\phi$ is constant on each fiber of $z$ and induces a function $\psi$ with $\psi(z(t))=\phi(t)$.

More explicitly translate the derivative on every component of $H$ to its image under $z$. These open images are disjoint and fill the interval between $z(-\infty)$ and $z(+\infty)$ up to a null set since the lengths sum to $|H|$. The translated derivative has the same $L^2$ norm. Integrating it between any two image points gives the original angle difference by absolute continuity on the corresponding finite interval. This proves absolute continuity of $\psi$ up to the ends, with the two required endpoint values by the limits of $\phi$. Extend by these constants. The derivative cost is unchanged. On the translated components $z(t)$ has the same weak sign as $t$ and $|z(t)|\le |t|$, so the potential cost does not increase. On the omitted set the original potential was nonnegative. Thus $J(b)\le{\cal J}(\psi)\le{\cal J}(\phi)$.

For $b=\infty$ truncate instead. On $[R,2R]$ some point has $\cos^2\phi=o(R^{-2})$ by the integrable weighted tail. The squared angle difference from $\pi/2$ there is also $o(R^{-2})$. Join linearly to that endpoint in one more unit of length and extend constantly; the added derivative and potential costs are $o(1)$. Do the reflected operation at the left end using $\sin^2\phi$. These finite transitions show $J(\infty)\le{\cal J}(\phi)$ as required.
