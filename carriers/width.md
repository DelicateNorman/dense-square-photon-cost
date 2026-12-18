# A bound on the transition length

Suppose $b\le D/4$ and put $I_0=[-D/4,D/4]$. Fix $0<\epsilon<1/2$. Let
$$
 U=\{q\ge\epsilon\},\quad V=\{q>1-\epsilon\},\qquad
 M=I_0\cap(U\setminus V).
$$
The crucial estimate is
$$
                   |M|\le b+\frac{10 E}{\pi D\epsilon^2}.       \tag{9}
$$
It allows arbitrarily many separate transition pieces and complex phases.

For $t\in I_0$ with $t\in U$ and $t+b\notin V$,
$$
 \epsilon\le |v_0(t+b)|\sqrt{q(t)}
   \le |v_0(t+b)v_{-1}(t)|+\sqrt{f(t)}
   \le 2\sqrt{f(t)}+\sqrt{f(t+b)}.
$$
For the last inequality remove the $j=0$ term from the sum in (7). For $j=-1$ the second factor is distant; for every other remaining index the first is distant. Use Cauchy–Schwarz and the unit norms. Squaring, bounding by $5(f(t)+f(t+b))$ and integrating bounds the measure of these exceptional points by $10E/(\pi D\epsilon^2)$, since $I_0+b\subset I$. Thus
$$
 |M|=\int_{I_0}(1_U-1_V)
    \le\int_{I_0}\big(1_V(t+b)-1_V(t)\big)\,dt+
                       \frac{10E}{\pi D\epsilon^2}.
$$
Only the two ends matter in the integral, giving (9).

If $q$ attains a value below $\epsilon$ and one above $1-\epsilon$ in $I_0$, clipping $\phi$ at $\arcsin\sqrt\epsilon$ and $\pi/2-\arcsin\sqrt\epsilon$ gives by Cauchy–Schwarz
$$
        (\pi/2-2\arcsin\sqrt\epsilon)^2\le 4\pi E\,|M|.         \tag{10}
$$
Indeed the clipped angle changes only on $M$. No monotonicity is assumed.
