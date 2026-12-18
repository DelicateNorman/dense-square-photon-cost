# Input from the main note

Take $X=x,\ Y=-i\partial_x/2$ on $L^2(\mathbb R)$, so $a=X+iY$ and $N+1/2=X^2+Y^2$. Fourier transform uses $\pi^{-1/2}e^{-2ixy}$. For $c=(1+i)L/2$, put $E=nW_c\rho W_c^*$ and $\alpha_z(H)=W_zHW_z^*$. By pp. 2–3 of the main note the exact constraint is
$$
 \sum_{\gamma\in L(\mathbb Z+i\mathbb Z)}\alpha_\gamma(E)=I,
 \qquad E\ge0 .                                               \tag{2}
$$
The sum is weak; (2) forces $E\le I$ and $\operatorname{Tr}E=n$. Put
$$
 H(E)=\sum_{Z=X,Y}\|(Z-L/2)E^{1/2}\|_2^2,\qquad
 D(E)=\frac{H(E)-nL^2/6}{2L},
$$
where subscript 2 denotes Hilbert–Schmidt norm on operators. The photon cost is $H(E)/n-1/2$. The main note gives, uniformly for
$$
                   M\log L\le w\le L/8,                       \tag{3}
$$
with $M$ a sufficiently large fixed constant,
$$
  C-O(\sqrt{\log L/L})\le\inf_{(2)}D
       \le D(E_w)\le C+O(\sqrt{\log w/w}).                     \tag{4}
$$
Here $C$ is the minimum total trace cost of jointly estimating the signs of $X,Y$, with a wrong sign charged the absolute coordinate (main note, p. 6). The lower bound is p. 10 there. The upper bound uses its pp. 11–13 with the seed $E_w$ below. Although p. 12 singles out the endpoints of (3), the same bound holds throughout: the commutator estimate uses the derivative bounds at scale $w$, and the omitted momentum tail is at most a fixed polynomial in $L$ times $e^{-c_0w}$, $c_0>0$. This can absorb any prescribed finite power by increasing $M$ once.
