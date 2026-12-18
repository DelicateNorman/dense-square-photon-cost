# Energy stability of the replacement

Write $R=\widetilde K-K$. In the position kernel, for input $x'$ in the support of $a$, the original expression is $a(x')k_b(x-x')$. For output $x\in J_a$ the replacement is
$$
             a(x')\sum_{m\in\mathbb Z} k_b(x-x'+mD).
$$
Indeed the $j$th Fourier coefficient of the periodized kernel is $b(\pi j/D)/D$ by Fourier inversion. Outside $J_a$ the replacement is zero. For each $x'$ the terms with $m\ne0$ inside $J_a$ have argument of modulus at least $w+(|m|-1)D$. The omitted part outside has modulus of argument at least $w$.

The same tail bounds apply after differentiating once in $x'$, by (8) and the bound for $k_b'$. More explicitly, the sum of absolute values of the displaced kernels and their first derivatives inside the interval is at most
$$
 C L^2\sum_{m\ge1}\exp\!\left(-c\sqrt{w(w+(m-1)D)}\right)
       \le C' L^2 e^{-c' w},
$$
using $D\ge w$ and summing by comparison with an integral. The area for the inside estimate is $O(L^2)$. Outside use the integrated tails on p. 13 and an input interval of length at most $L$. Since $|x'|\le L$ and the input kernel vanishes near both endpoints, integration by parts for $Y$ yields
$$
            \|R\|_2+\|R X\|_2+\|R Y\|_2=O(L^{-4})
$$
on increasing the fixed $M$ if necessary.

Each complete weight $b_{\rm loss}(Z-jL)$ of p. 11, $j=0,-1$, is bounded by $C_5(L+Z^2/L)$ by (3). Thus the direct-sum norm of all outcome errors $F_o^{1/2}R b_{\rm loss}(Z-jL)^{1/2}$ is $O(L^{-7/2})$. The direct-sum triangle inequality preserves (7). Translation covariance converts this to the new seed's cost as before.

This proves the asserted asymptotic with $n+O(\sqrt n\log n)$ reference dimensions. Neither the alias estimate nor the count on p. 14 supplies rank $n+1$ at this accuracy.
