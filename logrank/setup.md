# 2. The cell and its corner

We use the [main note](https://github.com/DelicateNorman/dense-square-photon-cost/blob/102116fb571184f5285704d3873da68bb35bbb68/proof.pdf), pp. 2–3,6,8–10. Let $X=x$, $Y=-i\partial_x/2$, $a=X+iY$, with unitary Fourier kernel $\pi^{-1/2}e^{-2ixy}$. Write $\alpha_z$ for conjugation by $W_z$. For $E=n\alpha_{(1+i)L/2}(\rho)$ the exact constraint is
$$
        E\ge0,\qquad \sum_{\gamma\in L(\mathbb Z+i\mathbb Z)}
                                 \alpha_\gamma(E)=I.           \tag{2}
$$
Positive sums are weak. Conversely (2) forces $E\le I$, $\operatorname{Tr}E=n$ and gives an admissible state by reversing the transformation. Set
$$
\begin{split}
 b(x)&=\sum_{j\le0}(jL-x)_++\sum_{j\ge1}(x-jL)_+,\\
 D(E)&=\operatorname{tr}((b(X)+b(Y))E),\\
 H(E)&=\sum_{Z=X,Y}\|(Z-L/2)E^{1/2}\|_2^2 .
\end{split}
$$
Use sandwich traces and Hilbert–Schmidt norms. By uniformity modulo $L$, the photon cost is
$$
       H(E)/n-1/2=B_n+(2L/n)D(E),\qquad B_n=\pi n/6-1/2.
$$
Over all four positive effects $F_{\sigma\tau}$ summing to $I$, signs $\sigma,\tau=\pm1$, put
$$
 C=\min_F\sum_{\sigma,\tau}\operatorname{tr}
       \left(\big((-\sigma X)_++(-\tau Y)_+\big)F_{\sigma\tau}\right).
$$
The cited pages give finiteness, existence and $D(E)\ge C-O(\sqrt{\log L/L})$ for all (2). Fix a minimizer. We will reach $C+o(1)$ at the asserted ranks, with no regularity assumption on this minimizer.
