# Release decision and execution record
**HAGE-01–04, 12, 14–17 · L1–L3**
Complete preflight BEFORE any release. A candidate acceptance is not automatically authorization to publish. For L3 keep explicit candidate-bound permission; routine L1 work may refer to a valid conditional preauthorization.

## Preflight
- task_id: [contract]
- candidate_id: [exact version or digest]
- baseline: [current official state]
- candidate_identity_check: [actual match, method, time]
- applicable_mandatory_gates: [nonempty, ID/result/evidence for all]
- acceptance_ref: [decision, candidate, required or not, precise scope]
- authorization: [actual authority, explicit record or preauthorization, candidate/scope, target, conditions, expiry/revocation check]
- release_target: [environment, branch, destination]
- rollback_or_mitigation: [plan or inapplicability reason; L3 required]
- privacy_license_check: [permitted materials, no restricted data]
- preflight_result: [eligible / not eligible]
- release_status: [CANDIDATE/AUTHORIZED]

If any mandatory criterion fails, is partial, blocked or not tested, or if authority or acceptance is absent, do not release. If candidate or environment drifts, recheck. If a scope revision is permitted, create an explicitly approved revised contract and review it; do not relabel evidence.

## Actual release (only after eligible and authorized)
- actual_operation: [command, actor, timestamp, target]
- verification: [actual readback/commit/version/output; limitations]
- released_candidate_id: [verified identity]
- release_status: [RELEASED only after actual verification; otherwise report failure/uncertainty, retain the prior verified official record and flag any observed divergence]
- state_update_ref: [updated pointer / unsynced reason]
- supersedes: [prior version if relevant]
- next_action: [monitor/rollback/stop or permitted next task]
