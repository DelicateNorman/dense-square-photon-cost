# A positive photon gap for every fixed reference overhead

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Proposed solution of [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902)

For one oscillator take $X=x$, $Y=-i\partial_x/2$, $N=X^2+Y^2-1/2$ and
$$
 (W_{u+iv}g)(x)=e^{2iv(x-u/2)}g(x-u).
$$
Put $L=\sqrt{\pi n}$, $s=\pi/L$ for a positive integer $n$. Let $m_r(n)$ be the infimum of $\operatorname{Tr}(N\rho)$ over finite-energy densities of rank at most $r$ with
$$
         \operatorname{Tr}(\rho W_\lambda)=0
    \quad (0\ne\lambda\in s(\mathbb Z+i\mathbb Z)).
$$
This is the signal photon cost of perfect discrimination with a retained reference of dimension at most $r$, by purification. Take $r=\infty$ for no rank bound. Set $B_n=\pi n/6-1/2$.

**Theorem.** For every fixed positive integer $k$ there exists $\delta_k>0$ such that for **all** $n$,
$$
                   m_{n+k}(n)\ge B_n+\delta_k.                 \tag{1}
$$
In contrast $m_\infty(n)=B_n+o(1)$. The answer to the question is therefore **no**. In fact
$$
           \sqrt n\,(m_{n+1}(n)-m_\infty(n))\longrightarrow+\infty.
$$
More generally, for any sequence of positive integer overheads $k(n)$, the unscaled gap to $m_\infty(n)$ tends to zero if and only if $k(n)\to\infty$.

We do not quantify $\delta_k$ or decide the least growth sufficient for agreement at order $n^{-1/2}$. This proof needs neither the unrestricted first correction nor a common-envelope hypothesis. All ingredients for the comparison are given here.
