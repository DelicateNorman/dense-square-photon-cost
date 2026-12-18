# No winding for a Laurent polynomial projection

Let $H$ be a rank-$k$ orthogonal projection with Laurent polynomial entries on the two-torus. The induced operator $D=\bigwedge^k H$ is a rank-one orthogonal projection with Laurent polynomial entries (minors). We first show that its line has a smooth periodic unit section.

Work over $\mathcal R=\mathbb C[z^{\pm1},w^{\pm1}]$, a unique factorization domain by localization of the polynomial ring. The two-by-two minors of $D$ vanish in $\mathcal R$, since vanishing on the torus forces every Fourier coefficient to vanish. Also $\operatorname{tr}D=1$ in this ring. Take a nonzero column and divide by the greatest common divisor of its entries to obtain a primitive column $v$. Over the fraction field every column is a multiple of $v$. Each multiplier belongs to $\mathcal R$: for a reduced fraction, its denominator would have to divide every entry of $v$. Thus $D=v b$ with a Laurent polynomial row $b$, and $bv=1$. In particular $v$ never vanishes on the torus, and $v/\|v\|$ is a global unit section of $D$.

For completeness, locally choose a smooth orthonormal column frame $F=(f_1,\ldots,f_k)$ of $H$, by orthonormalizing independent projected coordinate vectors. Then
$$
  \operatorname{tr}H[H_t,H_y]
      =\partial_t\operatorname{tr}(F^*F_y)
                      -\partial_y\operatorname{tr}(F^*F_t)
$$
by the same product rule as (6) with $U=F^*$. For $d=f_1\wedge\cdots\wedge f_k$ the connection entries $d^*\partial_j d$ equal $\operatorname{tr}(F^*\partial_j F)$ by multilinearity and orthonormality. Therefore the curvature integrands for $H$ and $D$ agree pointwise. For $D$ we can use the global unit section just found, so the integral of its periodic curl is zero.

Taking $H=Q_*$ contradicts (12). This proves (1).
