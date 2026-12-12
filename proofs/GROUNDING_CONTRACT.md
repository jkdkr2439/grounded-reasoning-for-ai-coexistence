# Check and challenge the argument

An agent can use this companion to read the argument as a chain of claims.
First choose a setting and an objective that the controller is meant to serve.
State the continuity requirements, time horizon, units and comparison class.
Then supply a causal model and evidence for its dependencies and substitutes.
Apply the proofs only inside that setting.

| Inference | Input the checker needs | Evidence that can reopen it |
|---|---|---|
| An irreversible choice removes an observation or material support path. | A causal dependency and the covered replacement set. | A demonstrated substitute, a measurement outside the modeled range, or an alternative causal explanation. |
| A required trajectory fails. | A conservative upper bound on available stock and a declared minimum. | Higher supported supply, lower supported need, or a relevant change to the horizon. |
| A preserving option wins across the comparison class. | A feasible witness with lower value bound above competing upper bounds and tolerance, or a violated constraint for each remaining option. | New candidates, a tie, changed bounds, or an unavailable preserving witness. |
| The agent acts accordingly. | An independently checked binding between the result, the current model and the executed action. | A mismatch between the selected policy and what the system does. |

```sh
lean proofs/GroundedCoexistence.lean
python proofs/verify_grounded_decision.py results/coexistence/grounded-certificates/bounded-dependence.json
```

The Lean file checks thirteen mathematical statements. In particular:

| Paper claim | Checked statement | Scope of the Lean proof |
|---|---|---|
| Proposition 1 | `finiteInformationGain`, `finiteInformationStrictGain` | A fixed baseline observation, finite report support, integer-scaled weights and payoffs, and a supplied action optimal for each report. |
| Proposition 2 | `cumulativeStockBound`, `classContinuityFailure` | Integer-scaled stocks and per-period supply and load bounds. Every removal policy in the declared class has a witness date of failure. |
| Proposition 3 | `selectionWithEstimationError` | Integer-scaled scores, supplied uniform error inequalities and a selector satisfying the stated tolerance. |
| Equation (9) | `viabilityMonotone` | Nesting of admissible states as the required horizon increases, with a nonempty successor set for the chosen action. |

Finite rational instances can use a common positive scaling factor for integer
weights and payoffs. The manuscript gives mathematical proofs at its stated
level of generality. The environmental hypotheses remain separate inputs.

The finite checker computes stock
intervals, identifies violated thresholds, and checks whether all candidates
in the declared removal class can be excluded with an available viable witness.
It has no action interface. Its receipt digests bind the scope, objective,
initial stock and exact policy record. Missing or mismatched receipts leave an
unresolved result. A matching receipt checks input consistency and does not
establish whether the declared world model is true. Real observations and
causal evidence would have to be verified by their own process.

The six packets use a repair-service example with invented units.

- **Bounded dependence.** A fixed archive loses required service and a
  viable substitute scores below the live-service witness by a strict margin.
- **Matching substitute.** Evidence supports a substitute with equal value.
- **Missing receipt.** One substitute has no evidence record.
- **Stale receipt.** One flow is changed while the preceding receipt remains.
- **Tolerance boundary.** The claimed advantage equals the tolerance.
- **No viable witness.** The proposed preserving route lacks a guaranteed
  viable stock trajectory under its supplied lower bounds.

[Actual outputs](../results/coexistence/grounded-certificates/checked-results.json)
