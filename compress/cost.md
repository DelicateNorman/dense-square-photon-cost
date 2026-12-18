# Photon cost after the correction

For $Z=X,Y$ put $Z_c=Z-L/2$. We have
$$
 \|Z_c E_0^{1/2}\|_2\le H(E_w)^{1/2}=O(L^2),\qquad
 \|E_0^{1/2}\|_2\le\sqrt n .
$$
These follow from $E_0\le E_w$ and (4). By the domain and commutator estimates just proved,
$$
 \begin{aligned}
 \|Z_c G E_0^{1/2}-Z_c E_0^{1/2}\|_2
 &\le\|G-I\|\,\|Z_c E_0^{1/2}\|_2+
       \|[Z,G]\|\,\|E_0^{1/2}\|_2\\
 &=O(L^{-7}).
 \end{aligned}
$$
Since $E'=(GE_0^{1/2})(GE_0^{1/2})^*$, squaring and adding gives
$$
       H(E')\le H(E_0)+O(L^{-5})\le H(E_w)+O(L^{-5}).
$$
In particular the restored seed has finite energy. We used only the positivity of the discarded energy. It would be incorrect to compare photon costs as if $E_0$ already had trace $n$.

For an absolute $K\ge1$ the rank bound is $m\le n+Kw^2$ uniformly in (3). Take a fixed $0<\delta\le\min(K^{-1/2},\sqrt\pi/8)$ and set $w=\delta\sqrt k$. Choose $A$ sufficiently large that $k\ge A(\log n)^2$ implies $w\ge M\log L$ for large $n$; $k\le n$ ensures the other endpoint. The integer $m$ is then at most $n+k$. By (4) and $2L/\sqrt n=2\sqrt\pi$,
$$
 \sqrt n\,\big(m_{n+k}(n)-m_\infty(n)\big)
 \le 2\sqrt\pi\,\big(D(E')-\inf_{(2)}D\big)
 =O(\sqrt{\log w/w}).
$$
Here $\log t/t$ decreases for $t>e$, and the restoration adds only $O(L^{-6})$ to $D$. This proves (1); the lower inequality is by inclusion.
