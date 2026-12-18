# The integral forced by the seam

Extend $U$ to $\mathbb R\times\mathbb T$ by $U(t+1,y)=S_yU(t,y)$. Matching traces give $H^1_{\rm loc}$. Then
$$
           P=U^*U,\qquad Q=I_r-P
$$
are periodic $H^1$ projections of ranks $n,k$ since $U$ is bounded in operator norm by one. For any such periodic projection define
$$
        \mathcal C(Q)=\frac1{2\pi i}\int_{\mathbb T^2}
                       \operatorname{tr} Q[Q_t,Q_y].
$$
Subscripts $t,y$ indicate weak derivatives. Products in the integral are in $L^1$. We claim
$$
                         \mathcal C(Q)=1 .                    \tag{5}
$$

Set $a_j=\operatorname{tr}(U_j' U^*)$, where $U_j'=\partial_j U$ for $j=t,y$. On the extended cylinder
$$
 \partial_t a_y-\partial_y a_t
 =\operatorname{tr}(U_y' U_t'{}^*-U_t' U_y'{}^*)
 =\operatorname{tr} Q[Q_t,Q_y].                               \tag{6}
$$
The first equality is distributional by smooth approximation locally in $H^1$, passing products in $L^1$. The approximations need not preserve the rows. For the second equality use $U\partial_j P=U_j' Q$ by differentiating $UU^*=I_n$. Consequently
$$
 \operatorname{tr} P[P_t,P_y]
  =\operatorname{tr}(U_t' Q U_y'{}^*-U_y' Q U_t'{}^*).
$$
Here $Q$ on the right can be replaced by $I_r$: the terms with $P=U^*U$ cancel by cyclicity since $U_j' U^*$ is skew-Hermitian. Also $[Q_t,Q_y]=[P_t,P_y]$ has trace zero. This proves (6).

By (3), $a_t$ is periodic in both variables and $a_y(t+1,y)-a_y(t,y)=\operatorname{tr}((\partial_y S_y)S_y^*)=2\pi i$. The periodic distributional curl formed with $a_t,a_y-2\pi i t$ integrates to zero. This proves (5) without differentiating a boundary trace.
