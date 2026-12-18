# Independent derivations and controls

[Proof](proof.pdf) · [Reproduction](README.md) · [Run output](check_output.txt)

## Two routes to the energy identities

Rewriting (4) as the vanishing of the inner products of all distinct integer-shift rows uses $u=j-j'-nm$ with the minus sign. Taking the Fourier transform of the underlying wavefunction directly checks the momentum row convention. Write $\widehat h(\lambda)=\int h(x)e^{-2\pi i\lambda x}dx$ (in $L^2$). Then
$$
       v_{\xi a}(y)=n^{-1/2}e^{-\pi i n(\xi+a)}\widehat h(\xi+a).
$$
Indeed in (2) the factors in (8) are $e^{-2\pi i(\ell y+j\xi+t(\xi+a))}$. Substitute $x=j+t-n/2+n\ell$, using $n\xi=y\bmod1$. The integrals join up over the whole line. This also works by density, or by $h\in L^1$ from its finite position moment. Consequently integrating the kinetic sum before the subtraction gives exactly $\pi\int \lambda^2\|\widehat h(\lambda)\|^2d\lambda$, as required by Plancherel. The factor $1/n$ from the coefficient square cancels the $n$ from changing $y$ to $\xi$. The two axes have identical folded weights. Ties at the endpoints of the half-open frequency interval and $x=0$ in the selection of first orders preserve the inequalities.

The derivative estimate is dimension-free: in (10) the Frobenius norm of the difference is at most $10\|R\|_F$ and its derivative is bounded by $14\|\partial_uR\|_F+8\pi\|R\|_F$ by the displayed expansion. Retaining both first orders indiscriminately could give degree two rather than one. Fixed degree two would still allow a version of the compactness argument with a larger grid, but not the stated nine-mode interpolation.

## A second compactness argument

One can avoid sampling the varying $H^1$ maps altogether. Each of the nine low coefficients has trace norm at most $k$ by integration, since a projection of rank $k$ has trace norm $k$. For any $m$, retain its first $m$ singular vectors on both sides. The discarded Hilbert–Schmidt norm is at most $k/\sqrt m$ by the singular value sum. Use the spans of all these vectors for the nine coefficients, nested in $m$ by fixed choices of singular bases. Their dimensions are at most $18m$. For each member of the sequence a single constant unitary can put all these spans inside the corresponding initial coordinate blocks, by taking a basis adapted to the nested spans. After padding the finite matrices by zeros, use a diagonal subsequence on all finite blocks. The uniform tail estimate then gives strong convergence of the nine coefficients. Combined with (11) this gives the same strong $H^1$ limit. The limit projection itself is a polynomial, so its range over the whole torus lies in the span of its nine grid ranges by interpolation.

It matters that the unitary is constant: a change of reference coordinates depending on the torus point would affect derivatives. Padding here is by zero blocks on $Q$, not by adding identity blocks. Either argument fails to give the stated compactness if $k$ can grow.

## Winding and the polynomial obstruction

For $k=1$ another sign check uses the column of signed maximal minors of the $n$ rows **without conjugation**. It has norm one by Cauchy–Binet and spans the kernel of $U$ by expansion along a repeated row. It is locally $H^1$ since the entries are bounded and locally $H^1$. At the seam the column acquires $\det S_y=(-1)^{n-1}e^{2\pi i y}$. Thus its scalar connection in the $y$ direction increases by $2\pi i$, agreeing with (5). Conjugating those minors instead would give the opposite winding and in general not the kernel of $U$.

For the algebraic argument, primitive entries in several variables need not generate the unit ideal. We use only the denominator divisibility property of a unique factorization domain. It is **the trace identity** $bv=1$ that rules out common zeros, including at zeros of the original column.

[algebra.py](algebra.py) uses an exact rank-two Laurent projector $I-vv^*$ on three coordinates. It checks projection identities, all determinant-line entries against an explicit section and equality of the two curvature densities with logarithmic derivatives. The common density is nonzero with zero constant coefficient. The test includes a vanishing coordinate, a failed principal truncation and Fourier alias controls: a $2\times2$ grid fails, as does allowing second orders with a $3\times3$ grid.

## Physical probes and negative controls

[probe.py](probe.py) uses the $d=1$ construction from p. 11 translated by half a sampling step in position. This places the varying row at $j=0$ for the full interval $0<t<1$. In normalized carrier coordinates $R_j$ at the shifted samples, that row is $\sin(\pi t/2)R_0+e^{-2\pi i y}\cos(\pi t/2)R_n$. All other rows are the usual carrier rows. Direct differentiation gives the two derivative matrices. The code integrates (5) from the projector derivatives using 18 Gauss nodes and seven equally spaced phases. It compares the two energies to the pulse formulas including the additional position moment $s^2/4$.

At six sizes including $n=1$ the correctly glued examples have integral one. Replacing the phase winding by $0,-1,2$ preserves pointwise row orthonormality but fails the correct seam every time. A first test implementation mistakenly evaluated the endpoints only for winding one. The faulty controls exposed this and the endpoints now use the same winding as the interior. Reversing the sign in the position derivative also changes the energy.

For $n=2,5$ a separate discrete Fourier sum after row diagonalization compares (8) to the direct derivative expression at three resolutions. The ten-point midpoint sum of the folded quadratic is low by $\pi/(12 n\cdot10^2)$ (the frequency grid is the midpoint grid of $10n$ intervals); this is subtracted from the sampled loss. These floating-point diagnostics are not bounds on the infinite sums, a numerical value for $\delta_k$, or a machine verification of the proof.
