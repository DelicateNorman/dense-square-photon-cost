# From the corner to the full grid

Use $2\le w\le L/8$. Choose a real smooth seam mask $S$, one on $[-w,w]$, zero outside $[-2w,2w]$, and a real smooth interior mask $I_0$ supported in $[w,L-w]$. On $[0,L]$ require
$$
            I_0(x)^2+S(x)^2+S(x-L)^2=1 .
$$
Use a fixed smooth angle from zero to $\pi/2$ rescaled to each transition interval of length $w$, with cosine and sine as the two active masks. All derivative bounds in (6) hold for either. A particular choice is given on p. 13.

For $a,b$ independently chosen from $\{I_0,S\}$ use $K=b(Y)a(X)$ and all its conjugates by grid displacements $(j+ik)L$. Regard each translated copy as a separate tile. The sum of the effects $K^*K$ over all types and translates is the identity: sum in momentum first and then in position. All sums are positive.

On each of the four base tiles insert a POVM (positive effects summing to the identity) $F_o$ to obtain effects $K^* F_o K$. An interior coordinate sends its output to the cell with coordinate index zero. A seam coordinate uses sign $+$ for index zero and $-$ for index $-1$.

* With two interiors there is one output.
* With exactly one seam use its ideal sign projections.
* At two seams use a minimizing joint measurement of p. 6.

Translate the effects and output indices together. Collecting by output cell gives (2). Its seed has finite trace by (2), and finite energy by the kernel estimates on p. 9. For example, only finitely many translated tiles contribute to a given output.

To evaluate $D(E)$ it suffices to sum the losses of the **four base tiles** relative to their respective output cells. Indeed each base effect sent to $(j,k)$ contributes exactly one translate to cell $(0,0)$; moving the translation onto the weights gives $b_{\rm loss}(X-jL)$ and $b_{\rm loss}(Y-kL)$, using $b_{\rm loss}$ for the function $b$ in (3). This counts every outcome once regardless of overlap between mask supports.
