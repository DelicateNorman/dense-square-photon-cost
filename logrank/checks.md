# Analytic and finite checks

These checks supplement [the proof](proof.pdf). The calculations are not a formalization. None uses a fitted logarithmic law as proof.

## The new cutoffs

One may replace the continuous channel coordinate $z$ by an orthonormal expansion in $L^2_z$ at every $y$, using the same basis throughout. Parseval applies also after differentiating or transforming in $y$ since the vector is smooth with compact support. No estimate sums operator norm bounds one by one over the channel count.

For an independent derivation, the variance term in (4) is half the integral of $\|v(z)-v(r)\|^2$ against the product density $q(y-z)q(y-r)$. Thus it is nonnegative, of order at most $w^{-2}$ pointwise, but omitting it does not give an exact partition. Using the shifted variable $z-y$ as the channel instead would simplify the derivative but lose the Gaussian Fourier decay argument. Here in the $h'$ term of the derivative,
$$
 \int |h'(y-z)|^2\|v(z)-m(y)\|^2\,dz
 \le O(w^{-2})\int |h'(u)|^2(1+u^2)\,du.
$$
The right side is uniform in $y$. For the transform use $h(y-z)$ at fixed $z$, not a moving basis. The transform of a product is a convolution with the normalization on p. 4; the convolution of two envelopes there is bounded by an envelope of the same type with the exponent $c$ decreased. For two Gaussian factors complete the square; for any algebraic factor there is already an $e^{-cw^2}$, and one can split according to which argument has magnitude at least $|t|/2$. Length factors such as $L\sqrt w$ are absorbed since $w^2\ge M^2\log L$.

## Two ways of counting

The important count is of directions **after combining** the broad and end systems. Write the short operator on the end inputs as $AJ$ modulo small rank and small error. The broad map on vectors $Fu$ is $A D_0 u$ modulo the same classes, where $D_0$ consists of samples on the frequency side. The proof counts the dimension of the combined image. Alternatively the input directions $(Fu,v)$ with $D_0u+Jv=0$ give at least $r$ linear dependences on any $r$-dimensional end subspace: there are $2r$ unknowns and $r$ equations. With $b$ end directions there are at least $b$ dependences, since the map out of the $r+b$ variables has rank at most $r$. No conditioning of a restriction of the Fourier matrix is required.

More precisely, on the whole input space the kernel of
$$
 (u,v,c)\longmapsto\big((I-FF^*)u,\ D_0F^*u+Jv\big)
$$
has codimension at most $n$; $c$ is the corner input. Intersect with the kernels of the error approximants of total rank $O(w^2)$. On what remains, the true $V$ has operator norm $O(L^{-100})$. The strict spectral cut on p. 12 therefore retains at most $n+O(w^2)$ directions by the dimension of the excluded space. This argument works for infinitely many end and corner channels.

## Energy and spectral tails

For the broad band one can count the missed lines in a different order. At a fixed positive offset $t$ all positive contributions after summing the sample positions are $(t-js)_+$ for $j=1,2,\ldots$, exactly once each. At a negative offset they are $(|t|-js)_+$ starting at zero. The difference at zero index matters for the error term. This proves the quadrature estimate on p. 7 directly by a decreasing sum. The grid with both infinite ends uses one of the same two sums for each displacement. There is no factor for the number of seam channels, by (4).

For p. 12 the fourth moment is in **position**, the support restriction in momentum. A sign under Fourier exchange only reflects the support interval and preserves its length. To see directly that restoration has room to spare, the discarded mass below level $\lceil L^{24}\rceil$ is $O(L^{-24})$ by the spectral threshold. Above this it is $O(L^{-20})$ using the full oscillator energy. Interpolation with the fourth moment gives second moment $O(L^{-7})$. The position-representative estimate on p. 8 of the compression note, used now in momentum, bounds the three translated families of discarded vectors, their position multiples and their momentum multiples by $O(L^{-29/2}),O(L^{-3/2}),O(L^{-25/2})$, respectively. These bounds are for **squared** analysis norms. The largest commutator bound comes from the geometric mean of the first two, $O(L^{-8})$.

As a looser independent estimate, using the sample count and the supremum bound from the [earlier audit](../compress/checks.md) gives $O(L^{-6})$ instead. Even that commutator gives a squared-energy change at most $O(L^{-3})$, since $\operatorname{Tr}E_0\le n$ and the initial energy norm is $O(L^2)$. Restoring just the scalar trace would not be sufficient.

## Finite tests

[cycle.py](cycle.py) uses dimension $N=nJ^2$, grid generators shifting position or momentum by $H=nJ$, and sample stride $J$. For $J=3,4$ the calculations are in cyclotomic rings, reducing modulo the cyclotomic polynomial with integer arithmetic. We use two seam coordinates (each denominator 25), rational rotations of adjacent coordinate pairs for corner outcomes, and all cyclic analogues of the integer end modes. Each broad column extends over the $H$ momentum samples of one cell. The corner phases drop out of the outer products. The sum of all position translations kills exactly the momentum off-diagonal classes with row and column unequal modulo $J$. For the surviving entries, sum the momentum shifts explicitly. All four full frames give the identity; each fails without the corners.

The discrete alias identity uses all $J$ translates of the Fourier-transformed taper. After extracting the common scale the sum selects indices divisible by $J$ and multiplies by $J$. Compare with the direct matrix product at all $nH$ pairs per test. Across 214 entries, sign reversal fails 112 times and omission of the copies fails 198 times.

[weights.py](weights.py) uses rationals to test the variance and folding formulas, then 75-digit arithmetic for 24 real-line alias examples. For these take $a(x)=e^{-6(x-L/3)^2}$ and omit the common multiplier $a(y)$, keeping both tails of the sample sum since this test function is not compactly supported. Its kernel is $e^{-t^2/6+2it L/3}/\sqrt{6\pi}$. The printed error compares two truncated sums, not a rigorous bound on Fourier tails. The controls count disagreements above $10^{-18}$. [cyclic.py](../compress/cyclic.py) is the earlier exact tight-frame correction test, described in the linked audit. None of these finite examples approximates the corner minimizer or proves the rank statement in the continuum.
