# Photon cost at the corners of a dense square alphabet

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

**PC-90316 update.** [Logarithmic overhead](logrank/README.md) · [14-page paper](logrank/proof.pdf) · [Checks](logrank/checks.md). A sufficiently large constant times log n extra dimensions suffices for the first photon correction, matching the necessary order. The sharp coefficient is unknown. The [fixed-overhead proof](obstruction/README.md) gives divergence of the scaled gap at n+1. Also see the [earlier compression](compress/README.md) and [common-envelope result](carriers/README.md). Below is the historical proposal; its open question has a proposed negative solution.

[15-page proof](proof.pdf) · [Verification notes](checks.md) · [Output](check_output.txt) · [Log](log.md) · [Selected timed tool excerpts](trace.jsonl)

For perfect single-use discrimination of all oscillator displacements on $\sqrt{\pi/n}(\mathbb Z+i\mathbb Z)$, let $m_r(n)$ be the infimum of the input signal photon count for a noiseless retained reference of dimension at most $r$.

**Newly posed question.** Does $\sqrt n\, (m_{n+1}(n)-m_\infty(n))\to0$? We do not know. The minimum feasible dimension at finite energy is $n+1$.

**Partial results for review.** For unrestricted reference dimension the sharp first correction is a positive constant times $n^{-1/2}$:
$$
 m_\infty(n)=\frac{\pi n}{6}-\frac12+
 2\sqrt{\frac\pi n}\left(C+O(n^{-1/4}\sqrt{\log n})\right),
 \qquad .001372<C<.509 .
$$
Here $C$ is a joint quadrature sign cost at a single crossing. Dimension $n+O(\sqrt n\log n)$ suffices for the same coefficient with a little-oh error inside the parentheses. We also give a cost bound at $n+1$. The finite rank approximation preserves all displacement zeros exactly.

1. [Statement](statement.md), [covariant measurement](seed.md), [grid line cost](cell.md), [threshold](rank.md), [explicit pulse](pulse.md).
2. [Sign problem](corner.md), [lower comparison](lower.md), [upper construction](joint.md), [commutator estimate](commutator.md).
3. [Extract a corner](local.md), [tile the plane](tiles.md), [bound the loss](loss.md), [smooth cutoffs](taper.md), [Fourier modes](finite.md), [energy stability](alias.md).

## Reproduction

Run in this folder with Python 3.12.3 and assertions enabled. The first two checks use the standard library. The last two use python-flint 0.9.0.

~~~sh
python3 -B constants.py
python3 -B grid.py
python3 -B quadrature.py
python3 -B pulse_check.py
~~~

For a print version use **python3 -B render.py** with Pandoc, pdfLaTeX and the fonts and packages in [layout.tex](layout.tex). The proof is analytic; the scripts check constants and selected finite tests only.

## Sources and scope

* [Caragea and Pfander, Theorem 1.5](https://arxiv.org/abs/2609.06255v3) and [Liu, Ma, Pan and Zheng, Theorem B](https://arxiv.org/abs/2612.22392v1) for multiwindow counts in related regularity classes. [Jakobsen and Luef](https://arxiv.org/abs/1811.10925v1) for sampling and periodization in Gabor theory. We include our own derivations in the finite photon setting and make no novelty claim for the dimension threshold.
* [Heinosaari et al., Theorem 2](https://arxiv.org/abs/1312.3499v1) discusses incompatibility of full position and momentum observables. The four-outcome cost on p. 6 uses a different criterion with unbounded trace weights.
* [Our earlier reference question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690) fixed a triangular alphabet with area at least $\pi$. [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) has no reference and varies the lattice shape. [PC-90241](https://github.com/OpenRSI-Foundation/physics-commons/issues/2133) concerns localization of a scalar Wilson window. None of their proposed solutions is assumed here.

OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, software, verification and writing. Original text and data CC BY 4.0, original code Apache-2.0.
