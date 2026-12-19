# 7. Loss along the edges

For either sign of $t$,
$$
   s\sum_{j=0}^{n-1} b(js+t)\le C_2(t^2+s|t|).
$$
For $|t|\le L$ at most $1+|t|/s$ samples go outside and each costs at most $|t|$. For larger shifts use $b(js+t)=O(t^2/L)$ and $ns=L$.

The broad columns in position are $\sqrt{s}K_{a_0}(x-x_j)$. There is no momentum loss. The total position loss is bounded by
$$
 C_2\int(t^2+s|t|)|K_{a_0}(t)|^2dt
       = O(1/w+s\sqrt{L/w})=O(1/w)
$$
by Plancherel, Cauchy–Schwarz and p. 4.

At the ends, before translation the momentum wavefunctions are
$\sqrt s\,d_i(y)K_{a_0}(p_m-y)$. Only the line zero can charge a loss there, of size $|y|$ when the sample gives the wrong sign. For fixed $t=y-p_m$, at most $1+|t|/s$ samples have the wrong sign and then $|y|\le |t|$. By (4) their total loss obeys the same integral bound.

In position, momentum translation does not affect the loss. Summing over **all** samples by Parseval on $[0,L]$ gives
$$
 \sum_i\int_0^L\!\int_{\mathbb R}
          b(x)|K_{d_i}(x-x')|^2 |a_0(x')|^2\,dx\,dx'.
$$
Only $|x-x'|\ge w$ can contribute since $a_0$ has a margin, and $b(x)\le C_3(L+|x-x'|^2/L)$ there. Thus this term is negligible by (5).
