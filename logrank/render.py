"""Render the paper from this directory using Pandoc and pdfLaTeX."""

from pathlib import Path
from subprocess import run

parts = "theorem setup masks tails seeds frame loss corner rank bridge count repair finish context".split()
text = "\n\n\\clearpage\n\n".join(Path(p + ".md").read_text() for p in parts)
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "../layout.tex",
        "-V",
        "geometry:margin=22mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input=text,
    text=True,
    check=True,
)
