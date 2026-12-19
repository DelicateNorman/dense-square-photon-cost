# 3. Smoothing with an exact remainder

Throughout let
$$
                M\sqrt{\log L}\le w\le L/64                  \tag{3}
$$
for a sufficiently large absolute $M$. Call a quantity negligible if it is $O(L^{-100})$ or smaller. Below we arrange stronger initial bounds to allow for polynomial factors.

Take a real even smooth $h$, a multiple of $e^{-x^2}$ times a fixed smooth cutoff rescaled to equal one on $|x|\le w/8$ and zero on $|x|\ge w/4$. Normalize $\|h\|_{L^2}=1$ and put $q=h^2$. Choose a smooth real unit vector $v=(f,g)$ by scaling an even quarter-circle transition: $(0,1)$ up to $|x|=2w$, $(1,0)$ from $|x|=3w$ on. Derivatives of order $j$ are $O_j(w^{-j})$.

Let $a_0=q*(1_{[0,L]} f(\min(x,L-x)))$, with the indicator applied **before** convolution. This interior mask is supported in $[w,L-w]$ and equals one on $[4w,L-4w]$. With $m=q*v$ use the seam mask vector
$$
 d(y)=\big(m_2(y),\ (h(y-z)(v(z)-m(y)))_{z\in\mathbb R}\big)
       \ \in\ \mathbb R\oplus L^2(\mathbb R;\mathbb R^2).
$$
Expand in any real orthonormal basis, writing $d_i$ for its coordinates. It is supported in $[-4w,4w]$. By the variance identity,
$$
  \sum_i d_i(y)^2=1-m_1(y)^2,\qquad
  \sum_{\ell\in\mathbb Z}(a_0(y-\ell L)^2+\|d(y-\ell L)\|^2)=1.   \tag{4}
$$
Indeed near a seam only the interior mask on the corresponding side can be nonzero and it equals $m_1$ in seam coordinates. Away from seams exactly one interior mask equals one.
