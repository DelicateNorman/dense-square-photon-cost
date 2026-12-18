# Surviving displacements

The factors $e^{-2ip_jsu}$ for the displacement $s(u+iv)$ cancel unless $r\mid u$. Otherwise they are all equal to the same phase. Thus (2) is feasible exactly when
$$
 \langle g,W_{mA+ivs}g\rangle=0\quad ((m,v)\ne(0,0)),\qquad
 A=rs=L+ks,                                                  \tag{5}
$$
with integer indices. Equivalently, for every $m$,
$$
     L\sum_{\ell\in\mathbb Z}\overline{g(x+\ell L)}
                       g(x+\ell L-mA)=1_{m=0}                 \tag{6}
$$
for almost every $x$. Indeed these periodized products are integrable on a period by Cauchy–Schwarz, and (5) specifies their Fourier coefficients up to harmless phases. The constant coefficient at $m=0$ uses the unit norm.

For $0<h\le ks$ start with the real even pulse
$$
 \sqrt L\,g_h(x)=
 \begin{cases}
  1,& |x|\le(L-h)/2,\\
  \cos(\pi(|x|-(L-h)/2)/(2h)),&(L-h)/2<|x|<(L+h)/2,\\
  0,&\text{otherwise}.
 \end{cases}
$$
Complementary angles give (6) for $m=0$; the support length is at most $A$ so all other products vanish almost everywhere. Direct differentiation and folding the two outer halves of the tapers into the nearest cell give
$$
 d(g_h)=\frac{\pi^2}{16Lh}
        +4\int_0^{h/2}u\cos^2(\pi/4+\pi u/(2h))\,du
       =\frac{\pi^2}{16Lh}+h^2(1/4-2/\pi^2).
$$
Use $h=s\min(k,n^{1/3})$ for the upper side of (4). This also gives the claimed small-$k$ upper limit. For $k=1$ we improve this pulse next by a unitary commuting with the displacements in (5).
