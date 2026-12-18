# Compressing the reference for a dense square alphabet

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[10-page supplement](proof.pdf) · [Main note](../proof.pdf) · [Checks](checks.md) · [Output](check_output.txt) · [Development record](log.md) · [Timed tool excerpts](trace.jsonl)

**Partial result for [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902).** For some absolute $A,B$, large enough $n$ and every integer $A(\log n)^2\le k\le n$,
$$
 0\le\sqrt n\,\big(m_{n+k}(n)-m_\infty(n)\big)\le B k^{-1/4}\sqrt{\log k}.
$$
Thus a reference dimension of $n+O(\log^2 n)$ suffices for the unrestricted first correction to the minimum photon cost of perfect discrimination. The case $k=1$ remains undecided. This proof uses the continuous seed of the [original version](https://github.com/DelicateNorman/dense-square-photon-cost/tree/2f379530a6502d41e27bb763d829514375c81f1f) and replaces the mode sampling of its last two pages.

1. [Statement](bound.md), [input estimates](input.md), [seed blocks](columns.md).
2. [Separated approximation](crossing.md), [exterior directions](leakage.md), [area bound](area.md).
3. [Discarded part](tail.md), [grid estimate](grid.md), [restoration](restore.md), [energy and dimension](cost.md).

Run from this directory with Python 3.12.3, SymPy 1.14.0 and assertions enabled. Typesetting uses Pandoc, pdfLaTeX and the [parent header](../layout.tex).

~~~sh
python3 -B slab.py
python3 -B cyclic.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, literature checks, code, review and writing; Python, SymPy, Ruff, GitHub CLI, arXiv, Pandoc, pdfLaTeX and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
