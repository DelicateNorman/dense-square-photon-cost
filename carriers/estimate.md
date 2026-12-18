# Energy of the rotated pulse

In the first triple the rotation generator sends $v$ to $Jv=(b,-a,-a)/\sqrt2$. The change in the squared derivative in $t$ is
$$
    2\theta'\langle v',Jv\rangle+(\theta')^2\|Jv\|^2,\qquad
 \langle v',Jv\rangle=p1_{t>0}/\sqrt2,\quad \|Jv\|^2=(1+a^2)/2.
$$
Integrate, add the reflected triple and divide by $4Ls=4\pi$. Since $\int_0^{1/2}\sin^2(pt)\,dt=1/4-1/(2\pi)$, the change in kinetic energy is
$$
          -\eta/(2\sqrt2)+(5-2/\pi)\eta^2/(4\pi).
$$

For the position change subtract $x^2$ from all three weights at $j=0$, which preserves the difference. The near weight is then $O(Ls)$, the far one $2L^2+O(Ls)$ uniformly. The measure factor is $s/L=1/n$. Including both triples, the increase is at most
$$
 4\pi\int_{-1/2}^{1/2}
   (p t_+\theta/\sqrt2+\theta^2/4)^2\,dt+O(1/n)
   =\frac{\pi^3\eta^2}{480}+\frac{\pi^2\eta^3}{80\sqrt2}
                    +\frac{\pi\eta^4}{20}+O(1/n).
$$
We used $0\le a\le p t_+$, $0\le b\le1$ and the exact far component. The three integrals of $t_+^2(1-2|t|)^2$, $t_+(1-2|t|)^3$ and $(1-2|t|)^4$ are $1/240,1/80,1/5$ respectively.

Adding the original constant $\pi/16$ gives an upper coefficient below $0.1292$ (for example bracket $\pi$ between $3.14159$ and $3.14160$, and $\sqrt2$ between $1.41421$ and $1.41422$). This proves the asymptotic improvement without software. The next page sharpens the constants for (1).
