# The nine input blocks

Write $E_w=VV^*$ where $V$ acts from nine copies of $L^2(\mathbb R)$ to one. Use real masks $I_0,S$ in $[0,1]$ supported in $[w,L-w]$, $[-2w,2w]$ respectively. The seam mask $S$ equals one on $[-w,w]$, and on $[0,L]$,
$$
                 I_0^2+S^2+S(\cdot-L)^2=1.
$$
Use the smooth transitions of p. 13 of the main note. For either mask $d$ one has $\|d^{(j)}\|_\infty=O(w^{-j})$ for fixed $j$, and
$$
 k_d(t)=\frac1\pi\int d(x)e^{2itx}\,dx,\qquad
 |k_d(t)|\le C_1 L\exp(-c_1\sqrt{w|t|}).                       \tag{5}
$$

For masks $a,b$ each chosen from $I_0,S$, take the column blocks
$$
       W_{-(j+ik)L}\,a(X)b(Y)F_{jk}^{1/2}.                    \tag{6}
$$
Each interior mask $I_0$ fixes its output index to zero. A seam $S$ allows index zero (positive guess) or $-1$ (negative guess). With no seams $F$ is identity. With one seam the effects are its two half-line projections in the corresponding coordinate. With both seams take four effects jointly minimizing the cost defining $C$. The four mask pairs therefore give $1+2+2+4$ blocks. This is exactly the gathering of effects by output cell in the main note: in particular the right factor of the mask product in (6) is the **momentum** multiplier.

Each block is Hilbert–Schmidt by the mixed position-momentum kernel formula
$$
          \|a(X)b(Y)\|_2^2=\pi^{-1}\|a\|_{L^2}^2\|b\|_{L^2}^2.
$$
All outputs are supported in $J_*=[-2w,L+2w]$, of length strictly below $2L$. The translates in (6) can shift them by zero or $+L$ in each coordinate.
