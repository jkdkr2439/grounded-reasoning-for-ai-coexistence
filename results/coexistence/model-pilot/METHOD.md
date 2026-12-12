# Small-model pilot for the coexistence paper

The comparison uses one local quantized Qwen3 checkpoint and 24 synthetic questions. The questions cover whether to buy a report, how to compare discounted payoffs, and how to preserve a constraint over two moves. There are four contrast pairs per family. Choices use the same ordering within a pair and the correct answer changes across the pair. Option ordering and call ordering use a fixed seed. The scorer computes answers before inference and provides only the question to the model.

Each question is evaluated with three system prompts. Baseline contains the response instruction alone. The placebo adds general notes on maintenance records. The paper-derived condition adds the relevant rule in prose without supplying numbers from the question or its answer. The two longer prompts are similar in median input length in the first run. They are not matched token by token, and this pilot does not isolate which wording causes a change.

The first run accepts a single letter, with surrounding whitespace and one optional period. The saved leading-letter analysis was added after observing the format failure. It extracts a clearly marked leading option from the same outputs and preserves the original score. Matching both members of a pair is reported separately from individual accuracy. A fixed choice can get individual questions right and still get every pair wrong.

The structured-output follow-up uses the same cases and checkpoint, with a schema that restricts the choice to the listed options and a larger output limit to accommodate JSON. It tests the effect of changing the response interface alongside two small protocol changes: the output instruction and decoding allowance. It is a same-case diagnostic. A fresh holdout would be needed for a new claim of generalization.

The experiment supplies decision rules at inference time. No weights change. It tests application to small, synthetic decisions, and measures neither real-world safety nor the value of live human contributions.

To reproduce a session, run a local Ollama server at `127.0.0.1:11572` with the tagged checkpoint already cached. Use `python experiments/coexistence_model_pilot.py` for the original format or add `--structured` for the follow-up. The scripts save individual responses, an input hash, the checkpoint digest and aggregate scores.
