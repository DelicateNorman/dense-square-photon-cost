# 5. Three types of columns

We construct a positive cell operator $E=VV^*$ where $V$ has the columns or operator blocks below. Each block uses a separate input space. For a vector $\psi$ use the abbreviation $|\psi\rangle\langle\psi|$ for its effect. Put $x_j=js$ for $0\le j<n$, $p_m=ms$ for $m\in\mathbb Z$, and $e_m(x)=e^{2ip_mx}/\sqrt L$. Bare plane waves occur only with cutoffs.

**Broad band.** Take $n$ columns $B_j$ given in momentum by
$$
               \widehat B_j(y)=a_0(y)e^{-2ix_jy}/\sqrt L.
$$
Here and below the same interior mask is used in both coordinates. Write $B$ for their synthesis matrix.

**Two ends of the band.** At the seam through momentum zero use
$$
                    d_i(Y)a_0(X)e_m,\quad i\text{ arbitrary}.
$$
For $m\ge0$ use it as is. For $m<0$ translate in momentum by $+L$, obtaining
$$
                  d_i(Y-L)a_0(X)e_{m+n}.
$$
The translation sends a negative guess into the central cell. At this stage keep all integers.

**Corner.** Put $u_+=0$ and $u_-=1$ for the two signs. Take blocks
$$
       W_{(u_\sigma+\mathrm i u_\tau)L}\,
               d_i(Y)d_j(X) F_{\sigma\tau}^{1/2}.            \tag{6}
$$
Here $\mathrm i$ denotes the imaginary unit, and $i,j$ index channels. Shift the guessed cell in each negative coordinate by $+L$.

All outputs, including the broad band, are supported in **momentum** in $[-4w,L+4w]$. Its length is below $2L$.
