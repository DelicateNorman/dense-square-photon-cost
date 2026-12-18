# A bound for every $n\ge2$

Here are the exact coefficients from the same construction. Write $c=\cos\theta$, $z=\sin\theta$, $F=a z/\sqrt2+b(1-c)/2$ and $B=b(1+c)/2-a z/\sqrt2$. The rotated neighbors at $j=0$ are $B,-F$. Relative to the central position, their squared-position weights are $-2\pi(1/2-t)$ and $2L^2+2\pi(1/2-t)$ respectively. Since
$$
                b^2-B^2+F^2=b^2(1-c)+\sqrt2\,ab z,
$$
we have $d(Ug_s)=P+Q/n$ exactly, where all integrals are over $[-1/2,1/2]$:
$$
 \begin{aligned}
 P&=\frac\pi{16}-\frac\eta{2\sqrt2}+
          \frac{(5-2/\pi)\eta^2}{4\pi}+4\pi\int F^2\,dt,\\
 Q&=\frac\pi4-\frac2\pi+
  4\pi\int (1/2-t)\big(b^2(1-c)+\sqrt2\,ab z\big)\,dt .
 \end{aligned}
$$
Using **polynomial.py** gives the rational bounds
$$
 \begin{aligned}
 0.12828168881294&<P<0.12828168881295,\\
 0.36736066239735&<Q<0.36736066239736 .
 \end{aligned}
$$
Split at zero and reflect the negative half. Bound every sine and cosine by its first eight and nine terms, lower and upper respectively; all arguments are between zero and $\pi/4$. Bound $1-c$ in reverse order. The bounds for the nonnegative factors stay nonnegative by pairing consecutive terms. Integrate the bounding polynomials exactly. The script brackets $\pi$ by the Machin identity with alternating remainders and $\sqrt2$ by squaring; for the argument $pt$ it uses monotonicity before bounding the series. **direct.py** independently integrates the entire waveform. Equation (3) gives (1) with the refined constants.
