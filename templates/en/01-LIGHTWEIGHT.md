# L1 — one-record task and review
**HAGE-01–17, 22 · Profile L1**
Copy into an issue, PR or chat record. Complete intent, scope, authorization and at least one mandatory scoped outcome/authority check BEFORE execution; fill the remainder from actual results. Promote risk when needed. Do not call a self-check independent.

## Before work
- task_id: [identifier or issue URL]
- intent: [outcome]
- scope: [permitted changes; protected objects and prohibited changes]
- baseline: [commit/file version or observed initial state]
- profile: L1; rationale: [low impact and reversible]
- authorization: [actual source, permitted operations, limits; conditional release authority or none]
- constraints: [environment, privacy, resources, escalation triggers]
- gates: [G1 mandatory: criterion covering expected result and scope; verification method; more gates if needed]
- acceptance_required: [yes/no, authorized evaluator if yes]
- release_target: [target or none]

## After work
- candidate_id: [actual commit/hash or unique artifact identity]
- changes: [what changed; unexpected effects]
- evidence_refs: [actual commands/results/files; evidence status CLAIMED/VERIFIED/UNVERIFIED]
- limitations: [not tested, unknown, failure, environment]
- review: [reviewer, SELF or actual SEPARATE/INDEPENDENT, method, coverage, gate results]
- acceptance: [ACCEPTED/REJECTED/PENDING/NOT_REQUIRED; authority, candidate, scope and time when applicable]
- release: [CANDIDATE/AUTHORIZED/RELEASED/SUPERSEDED; authorization reference, target, actual verification or not executed]
- next_action: [stop, narrow, repair, escalate, or next authorized task]

**Check before release:** candidate identity unchanged; all mandatory checks PASS; required human acceptance satisfied; authorization valid. Never publish merely because work exists.
