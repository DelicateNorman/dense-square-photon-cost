# Regularity of the discarded columns

We need more than a small norm of $R$: all grid translates of the discarded columns enter the correction. First,
$$
   \operatorname{Tr}(Y^4 E_w)=\|Y^2 V\|_2^2=O(L^6),\qquad
   \operatorname{Tr}(NE_w)=O(L^4).                            \tag{7}
$$
Traces with positive weights mean sandwich traces. To see the first bound, differentiate the left factors in (6). Moving the translation to the left shifts $Y$ by at most $L$. For $0\le j\le 2$ the product rule expands $Y^j a(X)b(Y)$ into terms proportional to $a^{(r)}(X)Y^{j-r}b(Y)$, $0\le r\le j$. The squared Hilbert–Schmidt norms are
$$
    \pi^{-1}\|a^{(r)}\|_{L^2}^2\|y^{j-r}b(y)\|_{L^2}^2
      =O(L^{2+2j-2r}).
$$
This also justifies the derivatives as operator products, first on smooth inputs and then by closedness, before applying the bounded right factors. Now use the support $J_*$ and $\operatorname{Tr}E_w=n$ for (7).

Split the trace of $R$ in the oscillator basis at level $\lceil L^{24}\rceil$. Below this level the norm bound costs $O(L^{-24})$; at or above it (7) and $R\le E_w$ cost $O(L^{-20})$. Use the spectral decomposition $R=\sum_i|f_i\rangle\langle f_i|$ with eigenvalue square roots included in $f_i$. For $A_j=\sum_i\|Y^j f_i\|^2$ we have
$$
 A_0=O(L^{-20}),\qquad A_2=O(L^6),\qquad
 A_1\le\sqrt{A_0 A_2}=O(L^{-7}).
$$
This uses Cauchy–Schwarz for the spectral measures of $Y$, including the sum over $i$. All these $f_i$ are supported on $J_*$ since $R\le E_w$.
