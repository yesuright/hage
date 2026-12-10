# Task contract — Coordinator to Executor
**HAGE-01–09, 14, 18–20 · L2/L3**
Fill before dispatch. Use one contract per distinguishable task/revision; do not silently amend criteria to create a pass. This record is not approval unless it references real authority.

- task_id: [unique]
- revision: [R1, R2 or equivalent; supersedes if applicable]
- owner: [responsible human]
- coordinator: [actual person/session]
- executor: [actual person/agent; model/harness if known]
- intent: [user outcome, why, non-goals]
- profile: [L2/L3]; rationale: [impact, reversibility, exposure, subjectivity, overhead]
- baseline: [actual version/digest/state and location]
- dependencies: [inputs/tool versions; how to verify]
- scope: [permitted changes and output locations]
- authorization: [source + approved operations + condition/expiry + escalation]
- protected_objects: [immutable objects or expectations; read/write constraints]
- constraints: [forbidden actions, privacy/asset sharing, resource ceilings]
- concurrency: [no overlap or explicit write partitions, shared resource policy]
- delivery_location: [approved destination/carrier]
- acceptance_required: [yes/no, named human, actual objective and criteria]
- release_target: [target or none; separate release authority/conditions]
- stop_conditions: [authority conflict, repeated no-progress, budget, critical uncertainty; checkpoints]

| gate_id | mandatory? | criterion | verification method | required separation | evidence expected |
|---|---|---|---|---|---|
| G0 | yes | baseline and permission match | [actual check] | [SELF/SEPARATE/INDEPENDENT] | [input/authority version] |
| G1 | yes | result satisfies scoped intent | [actual test/measurement] | [profile-appropriate] | [primary evidence] |
| G2 | yes | protected scope unchanged | [diff/recomputation] | [profile-appropriate] | [scope evidence] |
| G... | [yes/no] | [additional criteria] | [method] | [separation] | [evidence] |

For L3, high-impact mandatory gates require independent reverification or the affected portion remains blocked. Set measurable criteria where possible; subjective criteria require the designated human, not artificial numeric proxies.

## Copy-ready execution instruction
Use this contract as your task boundary. Before writing, verify baseline, dependencies, scope and authorization. Report conflicting or stale inputs; don't manufacture missing authority. Choose implementation autonomously within scope, start with discriminating experiments, preserve significant failures and avoid unnecessary repetition. Return a uniquely identifiable candidate, actual evidence and limitations using the delivery template. Do not claim independent review, human acceptance or release unless performed by the designated authority. Stop at required gates or material blockers.
