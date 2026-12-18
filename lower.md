# A numerical lower bound without truncating the oscillator

Set $d=3/1000$. Before dilation take $u_0$ to be one on $[d,d+1]$ and zero elsewhere. Set $v_0(-x)$ to be one on the first half of that interval and minus one on the second, zero elsewhere. Dilate both to width five, i.e. $u(x)=u_0(x/5)/\sqrt5$ and similarly for $v$. These are unit vectors.

The half-line projection $Q$ is invariant under the common dilation. Its kernel away from the diagonal is $i/(2\pi(x-y))$, obtained by inserting $e^{-\varepsilon t}$ in the integral over $t>0$ in momentum and sending $\varepsilon$ to zero. Therefore
$$
 |\langle u,Qv\rangle|=
 \frac1{2\pi}\int_0^1\log\!\left(1+\frac{1}{4(2d+x)(2d+x+1)}\right) dx
 =:V .
$$
Equivalently, with $f(x)=x\log x$, the numerator before dividing by $2\pi$ is the sum of $f(2d+j/2)$ for $j=0,\ldots,4$ with coefficients $1,-2,0,2,-1$.

The two squared inverse position norms in (4) each equal $\log(1003/3)/5$. For the momentum term the vanishing mean matters. Direct Fourier transformation gives
$$
 \||Y|^{-1/2}v_0\|^2
    =\frac8\pi\int_0^\infty\frac{\sin^4(t/2)}{t^3}\,dt
    =\frac2\pi\log2.
$$
Indeed integrate twice by parts, obtaining $(1/4)\int_0^\infty(\cos t-\cos 2t)\,dt/t$ for the integral. The endpoint terms vanish and the latter cosine difference integral is $\log2$ by rescaling with a lower and upper cutoff. For $v$ the squared norm is five times as large.

Thus $V>.078864$ and
$$
       C\ge\frac{V^2}{(2/5)\log(1003/3)+(10/\pi)\log2}>.001372 .
$$
The included **constants.py** uses rational series for these comparisons. **quadrature.py** separately integrates the logarithm and norm expressions using balls.
