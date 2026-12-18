# An exact covariant measurement

Use $X=x,\ Y=-i\partial_x/2$ on $L^2(\mathbb R)$, so $a=X+iY$, $N+1/2=X^2+Y^2$. Our Fourier transform has kernel $\pi^{-1/2}e^{-2ixy}$. In these units
$$
 (W_{u+iv}f)(x)= e^{2iv(x-u/2)} f(x-u).
$$
Denote conjugation by $W_z$ by $\alpha_z$. Set $c=(1+i)L/2$ and $E=n\alpha_c(\rho)$. The exact condition on a positive seed is
$$
        \sum_{j,k\in\mathbb Z} E_{jk}=I,\qquad
        E_{jk}=\alpha_{(j+ik)L}(E).                           \tag{2}
$$
This places the cell for $E$ at $[0,L]^2$. Positive sums are taken weakly. Conversely (2) implies $\operatorname{Tr}E=n$ and $\alpha_{-c}(E)/n$ has all the required zeros. The ranks agree.

To see this, write $|z\rangle=W_z|0\rangle$. The function $f(z)=\langle z|E|z\rangle$ periodizes to the coherent diagonal of the sum. Coherent state resolution gives $\int f\,d^2z/\pi=\operatorname{Tr}E$ by positivity; the resolution follows by integrating the number basis expansion of $|z\rangle$. Thus (2) forces the stated trace. For trace-class $E$,
$$
 \int f(z)e^{2i\operatorname{Im}(\lambda\bar z)}\,d^2z/\pi
     =e^{-|\lambda|^2/2}\operatorname{Tr}(E W_\lambda).
$$
Indeed the corresponding weak integral of coherent projectors has the same diagonal on every coherent vector as the operator on the right by the Gaussian integral for $|\langle z|w\rangle|^2=e^{-|z-w|^2}$. For bounded operators these diagonals determine every matrix entry by expanding after multiplication by $e^{|w|^2}$.

The characters for the periodization are precisely those with $\lambda\in\Lambda$. The zeros are unchanged by recentering. Thus the moment and trace conditions give coherent diagonal one almost everywhere by Fourier uniqueness. To justify the operator sum, finite positive partial sums $B$ have continuous diagonal at most one, but this alone is not an operator norm estimate. We supply that step next.
