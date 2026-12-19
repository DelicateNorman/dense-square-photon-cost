# 11. The overlap saves all $r$ directions

The broad block $B$ has $n$ columns. The two ends have just been reduced to $A$, up to the stated errors. Adding $r$ to $n$ would cost order $Lw$. Instead write
$$
       B=B(I-FF^*)+(BF)F^*,\qquad F^*F=I_r .
$$
The first term has rank at most $n-r$. We show that $BF$ is $A$ times a bounded matrix, plus rank $O(w^2)$ and negligible error.

Let $D$ be diagonal with entries $a_0(x_j)$. In $BF$ we may replace $F$ by $DF$ at a cost of rank $O(w^2)$ and negligible error: apply p. 9 to $(I-D)F$, since $D$ has diagonal entries one outside the endpoint strips, and use $\|B\|\le1$.

In momentum the $m$th column of $BDF$ is exactly
$$
 \begin{aligned}
  &\frac{a_0(y)}{\sqrt{nL}}\sum_{j=0}^{n-1}
                a_0(js)e^{-2\mathrm i js(y-p_m)}\\
  &\hspace{13mm}= \sqrt{s}\,a_0(y)
             \sum_{\ell\in\mathbb Z} K_{a_0}(p_m-y+\ell L).
 \end{aligned}
$$
Indeed the sample sum extends to all integers by support and the identity is Poisson summation with $Ls=\pi$. On the support of $a_0(y)$, for $0\le p_m<L$, the terms $\ell\ne0$ have arguments at least $w+(|\ell|-1)L$ in modulus. Their sum is negligible also in Hilbert–Schmidt norm by (5).

Indeed $1/\sqrt{nL}=\sqrt{s}/L$, as required by the Fourier kernel. The remaining operator is $a_0(Y)A$. By the scalar case of (8) this is $A\operatorname{diag}(a_0(p_m))$ up to the allowed rank and error. No inversion at zeros of a taper is used.

All large terms other than $B(I-FF^*)$ now have image inside the **same** range of $A$. Thus $V$ has an approximation of rank at most
$$
                  (n-r)+r+O(w^2)=n+O(w^2)                  \tag{9}
$$
with negligible operator error.
