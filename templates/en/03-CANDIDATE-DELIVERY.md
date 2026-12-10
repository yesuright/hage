# Candidate delivery — Executor report
**HAGE-03, 07–13, 17 · L2/L3**
Report what happened, not what should have happened. Include failed/incomplete attempts; separate claims from actual checks.

- task_id: [contract]
- candidate_id: [unique artifact version/hash/commit]
- baseline: [verified input identity]
- executor: [actual executor, environment/model as known]
- authorization_ref: [applicable scope]
- changes: [actual changed objects and unexpected effects; reference diff]
- protected_scope_check: [before/after or credible equivalent, method/limits]
- evidence_refs: [primary evidence index accessible to authorized reviewer]
- limitations: [unsupported claims, unavailable input, known failures, untested coverage]
- reproduction: [steps, tool/dependency versions, seeds/parameters; if unavailable, why]
- checkpoint: [recovery state; previous candidate and revision relationship]
- requested_review: [specific flags requiring verifier/Owner judgment]
- delivery_location: [authorized path, PR or package]

| evidence_id | claim/check | observed object & time | method/env | evidence_ref | status | coverage/limits |
|---|---|---|---|---|---|---|
| E1 | [what is claimed] | [identity, time] | [actual steps] | [file/log/reference] | CLAIMED/VERIFIED/UNVERIFIED | [denominator, selection, untested] |

| gate_id | executor result | evidence_refs | limit |
|---|---|---|---|
| G0 | PASS/FAIL/PARTIAL/BLOCKED/NOT_TESTED | [E...] | [scope] |

- review_separation: SELF (unless genuinely performed and recorded by a separate reviewer)
- owner_acceptance: [PENDING or NOT_REQUIRED per contract; reference actual Owner decision if present]
- release_status: CANDIDATE [unless actual authorized release is separately evidenced]
- next_action: [STOP / targeted repair / access needed / next authorized work]

If packaging locally: use an allowed carrier, manifest all included files (exclude manifest itself explicitly), record critical identities, provide a read-only verifier where useful. A self-generated manifest and successful self-test do not prove correctness or independence. Redact/omit non-shareable data and describe gaps.
