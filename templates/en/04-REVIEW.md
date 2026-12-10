# Review record — independent assessment workflow
**HAGE-03, 10–16, 22 · L2/L3**
Use the actual contract, candidate and evidence rather than just the executor narrative. This template is not a certificate of independence.

- task_id: [contract reference]
- candidate_id: [identity independently matched or unknown]
- baseline: [actual reference]
- reviewer: [actual person/session/model/tools]
- review_separation: [SELF/SEPARATE/INDEPENDENT, actual justification]
- shared_dependencies: [same model, script, inputs, prompts, environment or trust roots]
- actual_access: [available artifacts, tools, native state, unavailable items]
- methods: [commands, observations, recomputations, negative controls]
- evidence_refs: [reviewer-produced or independently obtained evidence]
- coverage: [population/denominator, selection, time, tested vs not tested]
- limitations: [explicit]
- mandatory_gates: [from original contract; not silently changed]

| gate_id | criterion | result | evidence_refs | separation actually achieved | coverage/limitations |
|---|---|---|---|---|---|
| G0 | [original] | PASS/FAIL/PARTIAL/BLOCKED/NOT_TESTED | [refs] | SELF/SEPARATE/INDEPENDENT | [bounds] |

| finding_id | severity / affected scope | actual evidence | reproduction/impact | recommended fix |
|---|---|---|---|---|
| F1 | [blocking/nonblocking] | [ref] | [method] | [targeted] |

- technical_conclusion: [per scope, not a universal claim]
- owner_acceptance: [separate required decision/status; do not simulate it]
- release_recommendation: [eligible / not eligible / narrow and reauthorize; not release authorization]
- next_action: [repair, collect evidence, Owner review or stop]

## Copy-ready review instruction
Match the candidate to the task and check the frozen or observed baseline. Read actual artifacts and primary records. Run permitted checks in a clean or independently obtained environment when meaningful. Test important failure cases, side effects and manifest coverage, not just a provided verifier. State your actual separation level and shared dependencies. A checksum only verifies bytes against the trusted expected value; do not infer correctness or provenance from it alone. Mark missing critical evidence BLOCKED, NOT_TESTED as applicable; never assume PASS. Do not alter the candidate, expand permission or impersonate Owner. Report precise findings with scope and evidence.
