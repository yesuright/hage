# Failure, revision and recovery contract
**HAGE-08–09, 14–17, 20 · L2/L3**
Preserve the failed candidate and review result; repair the cause, not the report. A new candidate invalidates old candidate-bound approval unless its authorization explicitly remains applicable.

- task_id: [original contract]
- previous_candidate_id: [failed/partial candidate]
- review_ref: [finding IDs and actual evidence]
- failure_summary: [observed vs inferred cause]
- affected_scope: [what fails; what remains valid]
- preserved_baseline: [known safe version and unaffected evidence]
- hypotheses: [alternatives; smallest discriminating experiment]
- proposed_fix: [target, non-goals, permitted boundary]
- authorization_ref: [existing scope or new real authorization]
- new_revision: [unique revision/candidate identity to be assigned]
- gates: [original required checks + targeted regression/negative controls; approved revisions only]
- escalation_stop: [budget, repeated no improvement, new risk]
- recovery_plan: [rollback/checkpoint, no destructive operation without authority]
- delivery: [evidence, results, failure retention]
- next_action: [rerun, review, stop, narrow or escalate]

Never discard inconvenient failed outputs or accept a new candidate by copying the old PASS. Preserve constraints and recheck affected gates.
