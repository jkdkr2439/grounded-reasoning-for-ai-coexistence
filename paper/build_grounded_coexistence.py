"""Build the monochrome preprint from the Markdown manuscript."""
import argparse
from pathlib import Path
import os
import re
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "grounded-coexistence.md"
FIGURES = HERE / "figures"
TARGET = HERE / "output" / "pdf"

PREAMBLE = r"""
\documentclass{article}
\usepackage[preprint,nonatbib]{neurips_2026}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{graphicx,booktabs,longtable,array,calc}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={Grounded Reasoning for AI Coexistence},pdfauthor={Kevin T.N}}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\title{Grounded Reasoning for AI Coexistence}
\author{Kevin T.N \\ Epistemologist \\ Viet Nam}
\date{12 December 2026}
\begin{document}
\maketitle
"""

def build_figure():
    FIGURES.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Serif", "pdf.fonttype": 42})
    f, ax = plt.subplots(figsize=(5.5, 1.65))
    f.subplots_adjust(0, 0, 1, 1)
    ax.set_xlim(0, 5.5)
    ax.set_ylim(0, 1.65)
    ax.axis("off")
    boxes = [
        (0.04, "World", "Measured change"),
        (1.46, "Causal model", "Scoped claims"),
        (2.88, "Verifier", "Bounds and proof"),
        (4.30, "Policy", "Select or defer"),
    ]
    for x, title, caption in boxes:
        ax.add_patch(Rectangle((x, 0.80), 1.12, .60, facecolor="white",
                               edgecolor="black", linewidth=.7))
        ax.text(x+.56, 1.18, title, ha="center", va="center", size=9, weight="bold")
        ax.text(x+.56, .98, caption, ha="center", va="center", size=7)
    def arrow(start, end):
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", color="black",
                                    mutation_scale=7, linewidth=.7))
    for left, right in zip(boxes, boxes[1:]):
        arrow((left[0]+1.14, 1.1), (right[0]-.02, 1.1))
    ax.plot([4.86, 4.86, .60], [.80, .28, .28], color="black", linewidth=.7)
    arrow((.60,.28),(.60,.80))
    ax.text(2.75,.09,"The observed consequence can revise the model",ha="center",size=8)
    f.savefig(FIGURES / "grounded-loop.pdf")
    f.savefig(FIGURES / "grounded-loop.png", dpi=260)
    plt.close(f)

def latex_fragment(pandoc, text):
    result = subprocess.run(
        [pandoc, "--from=markdown+tex_math_single_backslash+tex_math_dollars", "--to=latex",
         "--wrap=none"], input=text, text=True, encoding="utf-8", check=True,
        stdout=subprocess.PIPE,
    )
    return result.stdout

def build(pandoc, engine, build_dir, engine_flags):
    build_figure()
    TARGET.mkdir(parents=True, exist_ok=True)
    build_dir.mkdir(parents=True, exist_ok=True)
    manuscript = SOURCE.read_text(encoding="utf-8")
    sections = manuscript.split("## 1. ", 1)
    abstract = sections[0].split("## Abstract\n", 1)[1].strip()
    text = "## 1. " + sections[1]
    text = re.sub(r"^###[ ]+\d+\.\d+[ ]+", "## ", text, flags=re.M)
    text = re.sub(r"^##[ ]+\d+\.[ ]+", "# ", text, flags=re.M)
    text = text.replace("## References", "# References {.unnumbered}")
    text = re.sub(r"^### B\.\d+\.? ", "## ", text, flags=re.M)
    text = re.sub(r"^## Appendix [A-Z]\. ", "# ", text, flags=re.M)
    text = text.replace("figures/grounded-loop.png)", "figures/grounded-loop.pdf){width=98%}")
    body = latex_fragment(pandoc, text)
    body = body.replace(r"\section{Reproduction and authorship}", r"\appendix" + "\n" + r"\section{Reproduction and authorship}")
    body = body.replace(r"\caption{Figure 1. ", r"\caption{")
    body = body.replace(r"\begin{figure}", r"\begin{figure}[!ht]")
    for title in ("Claims and evidence", "A worked decision trace"):
        heading = r"\subsection{" + title + "}"
        body = body.replace(heading, r"\newpage" + "\n" + heading)
    source = (PREAMBLE + "\\begin{abstract}\n" + latex_fragment(pandoc, abstract)
              + "\\end{abstract}\n" + body + "\\end{document}\n")
    tex_path = HERE / "grounded-coexistence.tex"
    tex_path.write_text(source, encoding="utf-8", newline="\n")
    env = os.environ.copy()
    env["TEXINPUTS"] = str(HERE/"neurips") + os.pathsep + env.get("TEXINPUTS", "")
    for _ in range(2):
        result = subprocess.run([engine, *engine_flags, "-no-shell-escape", "-interaction=nonstopmode",
                                 "-halt-on-error", f"-output-directory={build_dir}", tex_path.name],
                                cwd=HERE, env=env, text=True, errors="replace", capture_output=True,
                                timeout=45)
        if result.returncode:
            raise RuntimeError(result.stdout[-5000:] + result.stderr[-1200:])
    pdf = build_dir / "grounded-coexistence.pdf"
    final = TARGET / pdf.name
    final.write_bytes(pdf.read_bytes())
    print(final)

if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pandoc", default="pandoc")
    parser.add_argument("--engine", default="pdflatex")
    parser.add_argument("--engine-flag", action="append", default=[])
    parser.add_argument("--build-dir", type=Path, required=True)
    a = parser.parse_args()
    build(a.pandoc, a.engine, a.build_dir.resolve(), a.engine_flag)
