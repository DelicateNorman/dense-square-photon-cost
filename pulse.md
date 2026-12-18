# A reference of size $n+k$

Fix $1\le k\le n$, put $r=n+k$, $h=ks$ and define the real even envelope
$$
 g(x)=\frac1{\sqrt L}\begin{cases}
 1,& |x|\le(L-h)/2,\\
 \cos\!\big(\pi(|x|-(L-h)/2)/(2h)\big),
                   &(L-h)/2<|x|<(L+h)/2,\\
 0,&\text{otherwise}.
 \end{cases}
$$
Its squared translates by $L$ sum to $1/L$ by complementary angles, hence it has norm one. It lies in the common form domain, including at $k=n$.

Use the equal mixture of the $r$ vectors
$$
                   e^{2ip_j x}g(x),\qquad
 p_j=\frac{L}{r}\left(j-\frac{r-1}{2}\right),\quad 0\le j<r .
$$
For the moment at $s(u+iv)$ with integers $u,v$, the carrier phases are $e^{-2i p_j s u}$ and cancel unless $r$ divides $u$. Nonzero such shifts have length at least $rs=L+h$ and give zero overlap by support, including contact at one point. For $u=0$ use the periodized square of $g$. Thus the constraints are exact. The mixture rank is $r$ by independence of the exponentials on an open interval.

Its mean of $Y^2$ is
$$
 \|g'\|^2/4+\frac1r\sum_j p_j^2
      = \frac{\pi}{16k} + \frac{L^2}{12}(1-r^{-2}).
$$
For $X^2$ fold the tails back into $[-L/2,L/2]$. The excess above $L^2/12$ is
$$
       4\int_0^{h/2} u\cos^2(\pi/4+\pi u/(2h))\,du
       =h^2(1/4-2/\pi^2).
$$
Subtracting $1/2$ from the sum gives the claimed upper bound at $k=1$. Balancing the derivative and folding errors with $k$ of order $n^{1/3}$ yields excess $O(n^{-1/3})$. This particular strategy does not reach the unrestricted order $n^{-1/2}$.
