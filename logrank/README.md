# Logarithmic extra memory for dense displacement discrimination · PC-90316

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, 50% each: supervision and computing resources.

[14-page paper](proof.pdf) · [Independent checks](checks.md) · [Output](check_output.txt) · [Research log](log.md) · [26 timed technical excerpts](trace.jsonl) · [Proposal #2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902)

**Answer: no.** The scaled difference in the question diverges for every fixed positive overhead. Our [earlier proof](../obstruction/README.md) gives this part. The new construction shows that adding a sufficiently large constant times log n dimensions to n preserves the unrestricted first photon correction. Together with a [previous lower bound](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/catalan/proof.pdf) this determines the order of the required overhead. The best multiplier is unknown.

## Where to check the proof

- [Theorem](theorem.md) and [normalizations](setup.md). See the [main note](../proof.pdf) for the exact cell, minimizer and lower comparison.
- [Vector masks](masks.md), [tail bounds](tails.md), [columns](seeds.md), [grid sum](frame.md). The variance restores the exact local partition after smoothing.
- [Edges](loss.md), [corner](corner.md). Only the edges are sampled; the corner still uses the joint sign measurement.
- [Corner ranks](rank.md), [mask interchange](bridge.md), [overlap](count.md). The two bases share the end modes. This removes one logarithm compared with [compression by sharp crossings](../compress/README.md).
- [Cutoff](repair.md), [exact correction and necessity](finish.md), [sources and comparison](context.md). The inverse square root applies to the **whole translated grid**. See also [Titov #3297](https://github.com/OpenRSI-Foundation/physics-commons/issues/3297) for an independent fixed-overhead obstruction.

## Reproduction

The proof is analytic. Run the finite checks below in this directory, with assertions enabled. Tested with Python 3.12.3, python-flint 0.9.0, SymPy 1.14.0 and mpmath 1.3.0. The last command makes the PDF with Pandoc, pdfLaTeX and the [parent layout](../layout.tex).

~~~sh
python3 -B cycle.py
python3 -B weights.py
python3 -B ../compress/cyclic.py
python3 -B render.py
~~~

[Finite phase space](cycle.py) uses exact integer polynomials for the alias and full grid identities. [Weights](weights.py) checks the mask, folded costs and non-grid aliases. The [earlier correction test](../compress/cyclic.py) verifies exact zeros and faulty alternatives. See the [checks](checks.md) for scope. [Render script](render.py) lists the source order.

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
