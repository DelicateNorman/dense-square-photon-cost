# What one envelope can do on a dense square lattice

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[12-page proof](proof.pdf) · [Checks](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed tool excerpts](trace.jsonl)

**Partial results for [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902).** For perfect discrimination with the minimum feasible reference and $n\ge2$ we obtain
$$
      m_{n+1}(n)\le\frac{\pi n}{6}-\frac12+
                 0.128282+\frac{0.36737}n-\frac{\pi n}{12(n+1)^2}.
$$
The proof uses a unitary that rotates three position samples a cell apart. For the whole family (2) of $n+k$ equally weighted modulations of any common envelope, $1\le k\le n$, the best excess above $\pi n/6-1/2$ is of order $\max(1/k,n^{-1/3})$. We also derive its transition law as $k$ grows. This rules out the family for attaining the first correction but does not decide whether a general probe can do it at $n+1$.

1. [Question](scope.md), [theorem](result.md), [equivalent constraints](moments.md).
2. [Unitary](rotation.md), [elementary energy estimate](estimate.md), [finite bounds](sharp.md).
3. [Path](fold.md), [width](width.md), [uniform estimates](orders.md).
4. [Limit](limit.md), [contraction](contract.md), [exact recovery](recovery.md).

The restricted results and construction are proved here independently. For the unrestricted comparison see the [main note](../proof.pdf) and [rank compression](../compress/proof.pdf).

Run in this directory with assertions on, Python 3.12.3, SymPy 1.14.0 and python-flint 0.9.0. Typesetting uses Pandoc, pdfLaTeX and the [parent header](../layout.tex).

~~~sh
python3 -B polynomial.py
python3 -B direct.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, implementation, references, verification and writing; Python, SymPy, python-flint, arXiv, DataCite, OpenAlex, GitHub CLI, Ruff, Pandoc, pdfLaTeX and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
