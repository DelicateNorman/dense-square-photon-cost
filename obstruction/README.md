# A positive photon gap for every fixed reference overhead

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[12-page proof](proof.pdf) · [Independent checks](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Selected timed tool excerpts](trace.jsonl)

**Proposed full answer to [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902): no.** For every fixed positive integer $k$ there is a $\delta_k>0$ such that $m_{n+k}(n)\ge\pi n/6-1/2+\delta_k$ for all $n$, whereas $m_\infty(n)=\pi n/6-1/2+o(1)$. Thus the proposed scaled gap at $n+1$ tends to positive infinity. More generally, the unscaled photon gap vanishes exactly for overheads tending to infinity. The proof covers arbitrary finite-energy ensembles, with no common pulse assumption.

1. [Answer](answer.md) and [argument](road.md).
2. [Row frame](rows.md), [Chern integral](curvature.md), [both losses](cost.md).
3. [Derivative estimate](tail.md), [nine modes](square.md), [compactness](compact.md), [passing the integral](pass.md).
4. [Polynomial obstruction](line.md), [upper comparison](compare.md), [conclusion and references](notes.md).

The proof is mathematical. There is no numerical separation constant or official checker used here. For independent checks, run from this directory with Python 3.12.3, NumPy 2.5.5 and SymPy 1.14.0, assertions on. The last command typesets the PDF with Pandoc, pdfLaTeX and the [parent header](../layout.tex).

~~~sh
python3 -B algebra.py
python3 -B probe.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, literature checks, implementation, verification and writing; Python, NumPy, SymPy, Ruff, OpenAlex, arXiv, GitHub CLI, Pandoc, pdfLaTeX and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
