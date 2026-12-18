# Loss of the four base tiles

First count only the line at zero for each seam coordinate. At a seam with sign $\sigma$ and coordinate $Z$ the contribution is the sum over outcomes using that sign of
$$
       \|F_o^{1/2} K(-\sigma Z)_+^{1/2}\|_2^2 .
$$
Move the weight to the left of $K$. By (6) the direct-sum norm changes by $O(\sqrt{\log w/w})$. After the move it is at most $\sqrt C$: the one-seam terms vanish and on the corner tile $\|K\|\le1$. Thus the seam contribution is at most $C+O(\sqrt{\log w/w})$.

The other line weights in position vanish identically on the input support of $K$. In momentum let $J$ denote $[-2w,2w]$ for a seam and $[w,L-w]$ otherwise. For every allowed output the remaining momentum loss $R(y)$ vanishes within distance less than $w$ of $J$. This uses that for the seam we have already charged the line at zero. Everywhere it is bounded by $c_1(L+y^2/L)$, by summation or the squared-distance identity on p. 3. Thus its contribution to an outcome is at most
$$
 \|K R(Y)^{1/2}\|_2^2
 \le c_2\int_J\int_{|t|\ge w}(L+t^2/L)\, |k_a(t)|^2\,dt\,dy .
$$
Here $K$ in momentum has kernel $b(y)k_a(y'-y)$ and $t=y'-y$. By the tail estimate on p. 13 this is $O(L^{-4})$ for either of the following choices:
$$
            w=L/8,\qquad w=M\log L
$$
with $M$ a sufficiently large fixed constant and $L$ large. Hence for the constructed seed
$$
            D(E)\le C+O(\sqrt{\log w/w}).                       \tag{7}
$$
The first choice proves (1) together with p. 10 and $2L/n=2\sqrt{\pi/n}$. The second leaves room for a rank bound with smaller overhead. The operators on p. 11 by themselves are not asserted to have finite rank.
