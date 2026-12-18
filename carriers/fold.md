# Unfolding an arbitrary envelope at one seam

Write $D=n^{2/3}$, $\ell_0=s n^{1/3}=L/D$, $b=k/n^{1/3}$ and use the path indexed by $j\in\mathbb Z$,
$$
   v_j(t)=\sqrt L\,g(L/2+\ell_0 t+jL),\qquad
   I=[-D/2,D/2].
$$
On every bounded interval $v$ is an $H^1$ path into $\ell^2$, by summing the squared norms and derivatives, so take its continuous representative. Equation (6) implies
$$
     \|v(t)\|=1,\qquad
       \sum_j\overline{v_j(t+b)}v_{j-1}(t)=0 .                 \tag{7}
$$
Here $m=1$ in (6) and $A=L+\ell_0 b$. The path is defined also outside $I$.

The exact scaled energy is
$$
 \begin{aligned}
 E:=n^{1/3}d(g)
  &=\int_I\left(\frac{\|v'(t)\|^2}{4\pi}
                 +\pi D\sum_j V_j(t)|v_j(t)|^2\right)dt,\\
 V_j(t)&=(j+1/2+t/D)^2-(1/2-|t|/D)^2 .
 \end{aligned}                                               \tag{8}
$$
Indeed the subtracted nearest-cell square averages to $L^2/12$ before scaling. All $V_j$ are nonnegative; outside $j=0,-1$ they are at least one. With
$$
 q=1-|v_0|^2,\qquad f=\sum_{j\ne0,-1}|v_j|^2,\qquad
 \phi=\arccos |v_0|\in[0,\pi/2],
$$
we get $\int_I f\le E/(\pi D)$ and the potential integrand in (8) dominates $2\pi |t|q$ on the left and $2\pi t(1-q)$ on the right. Also $|\phi'|\le\|v'\|$ almost everywhere: the map to the two norms $(|v_0|,\sqrt q)$ is contractive into the unit quarter circle, whose arc length is the angle.
