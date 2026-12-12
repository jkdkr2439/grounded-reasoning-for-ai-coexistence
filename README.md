# Grounded Reasoning for AI Coexistence

**Kevin T.N. · Epistemologist · Viet Nam**

When does preserving a living system follow from an AI controller's own stated
objective? This preprint models the role of observation, feedback, and viable
continuations. It gives conditional results and counterexamples, including
cases where a substitute provides the same service.

**[Read the paper (PDF)](paper/output/pdf/grounded-coexistence.pdf)** ·
[Markdown](paper/grounded-coexistence.md) · [LaTeX](paper/grounded-coexistence.tex) ·
[References and full-text downloads](paper/references/README.md)

## Verification and results

| Material | What it covers |
| --- | --- |
| [Verification guide](proofs/GROUNDING_CONTRACT.md) and [Lean source](proofs/GroundedCoexistence.lean) | Thirteen formal statements about information, stock bounds, selection under error, and finite viability |
| [Finite checker](proofs/verify_grounded_decision.py) and [example packets](results/coexistence/grounded-certificates/) | Six synthetic cases for checking continuity, substitution, and the effect of missing evidence |
| [Exact-arithmetic results](results/coexistence/checks.json) and [sensitivity data](results/coexistence/sensitivity.csv) | Finite enumerations and authored examples |
| [Qwen3 pilot report](results/coexistence/model-pilot/REPORT.md) and [method](results/coexistence/model-pilot/METHOD.md) | Decision prompts on 24 synthetic questions with saved outputs and scoring |

The Lean results hold under their stated premises. The finite examples use
invented inputs. In the pilot's constrained-output follow-up, all three prompt
conditions scored 10/24. The paper-derived prompt scored 0/12 on the stricter
contrast-pair measure.

## Reproduce locally

The checker and numerical checks use Python 3's standard library. The Lean
file uses the standard library of Lean 4.27.0, pinned in
[`lean-toolchain`](lean-toolchain).

```sh
lean proofs/GroundedCoexistence.lean
python proofs/check_coexistence.py
python proofs/verify_grounded_decision.py results/coexistence/grounded-certificates/bounded-dependence.json
```

See the [paper build guide](paper/NEURIPS_BUILD.md) for PDF dependencies and
the [pilot method](results/coexistence/model-pilot/METHOD.md) for the optional
local model run.

## Earlier work

[The Formal Equation of Coexistence](paper/Formal_Equation_of_Existence_Kevin_TN.pdf)
is the author's initial concept paper. It framed the research question and set
the direction for the present study. Its [LaTeX source](paper/unified_paper.tex)
is also available.
The earlier [simulation](simulations/) and [validation scripts](tests/)
use the NumPy dependency in [requirements.txt](requirements.txt).

```sh
python -m pip install -r requirements.txt
python tests/test_core_equation.py
python tests/test_entity_as_resource.py
```

The [dataset](dataset/) and [attention experiments](experiments/) document
related exploratory work.

The dataset generator uses the published paper records in `dataset/papers.jsonl`
by default. To regenerate those records from separate LaTeX sources, run
`python dataset/generate_dataset.py --help` for the input order.

[License](LICENSE)
