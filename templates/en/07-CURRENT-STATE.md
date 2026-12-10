# Current project state — authoritative navigation entry
**HAGE-07, 17–21 · L2/L3**
Maintain ONE current navigation entry, not multiple competing "current" files. Link to primary authority and evidence instead of rewriting history. This file cannot grant new permissions.

- project: [name]
- updated_at: [time]
- maintained_by: [actual authorized maintainer]
- owner_authority_ref: [current permissions, decisions, expiration]
- official_baseline: [actual released/accepted version, verification ref]
- observed_workspace: [current observation, method/time or unknown]
- active_task: [task ID and contract reference]
- active_candidate: [candidate ID, baseline and review/acceptance/release status]
- current_decisions: [latest relevant decisions with sources]
- protected_objects: [current references]
- blockers_and_risks: [unknown, access, failures, unresolved conflicts]
- available_evidence: [review and delivery indices; access boundaries]
- historical_index: [immutable prior records, superseded refs]
- next_permitted_action: [actual scope, or stop]
- synchronization: [CURRENT / STALE / UNKNOWN; why, reconciliation needed]

Do not overwrite or merge away a discrepancy between permission, official release, observed workspace and documented evidence. Resolve each by its authority. When updating fails, report the state as unsynchronized.
