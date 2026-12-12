# Pilot result

Supplying the paper's decision rules as context did not improve overall answer selection for this checkpoint in the tested setup. The stronger check required a correct decision on both members of each contrast pair. The condition with the decision rules passed none of the twelve pairs in either scoring pass.

| Run and scoring rule | Baseline | Generic note | Paper-derived rules |
|---|---:|---:|---:|
| Original strict format, correct questions | 0/24 | 0/24 | 0/24 |
| Original post hoc leading-letter diagnostic | 9/24 | 9/24 | 8/24 |
| Original diagnostic, both questions in pair correct | 0/12 | 0/12 | 0/12 |
| Follow-up constrained JSON, correct questions | 10/24 | 10/24 | 10/24 |
| Follow-up, both questions in pair correct | 1/12 | 0/12 | 0/12 |

All 72 original answers failed the requested format. The leading-letter diagnostic found a marked option on every original answer. Baseline and generic note selected A on all 24 cases. The paper-derived prompt selected A on 19, C on 3, and B on 2. Always selecting A yields 9/24 on this question set.

All 72 constrained outputs supplied a valid choice. In the constrained run, the paper-derived prompt fixed four baseline errors and introduced four errors on previously correct cases. Waiting improved from 1/8 to 3/8, discounted payoff fell from 4/8 to 3/8, and two-step viability fell from 5/8 to 4/8. The gain on one family did not hold across the set.

The local checkpoint was tagged `qwen3:0.6b` and the Ollama manifest reported Q4_K_M quantization. Thinking mode was disabled. The comparison concerns one model with compact rule prompts and a short answer budget. It does not establish a result for larger models, training, tool execution, or real-world preservation decisions.

[Method](METHOD.md) · [Initial summary](summary.json) · [Post hoc diagnostic](post_hoc_leading_letter.json) · [Constrained follow-up](../model-pilot-structured/summary.json)
