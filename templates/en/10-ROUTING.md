# Model, agent and resource routing recommendation
**HAGE-02–05, 07–08, 11; specification §3.1 · optional**
This is a decision aid, not a model leaderboard. Actual permissions and evidence outrank marketing claims.

- task_id: [contract]
- task_character: [bounded batch / open research / implementation / visual / verification / other]
- required_capability: [reasoning, access, runtime, modalities, context]
- risk_profile: [L1/L2/L3]
- available_agents: [model/harness, demonstrated capabilities, tool access, budget, uncertainty]
- selected_executor: [actual choice and trade-off]
- selected_reviewer: [required separation; independent data/method if needed]
- session_strategy: [fresh/resume, why]
- shared_resources: [write partition, CPU/GPU/service constraints]
- escalation_triggers: [specific failure, no progress, access, budget, risk]
- fallback: [alternate model/tool/human or stop]
- cost_log: [observed cost/time/rework or unknown; no fabricated estimates]

Prefer the least expensive capable agent for bounded work, not the cheapest regardless of quality. Escalate after meaningful diagnostic evidence. A different or stronger model is not automatically independent; assess actual inputs, trusted expectations and methods. Do not parallelize overlapping modification tasks without coordination. Avoid wasting premium resources on routine packaging if another capable agent can reliably perform it.
