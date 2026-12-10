# HAGE — Human-Governed Agent Engineering Specification
**Version: 0.1.0 · Status: public preview**

Human-Governed Agent Engineering · 2026-12-10  
[简体中文](SPECIFICATION.zh-CN.md)

## 0. Purpose and boundaries

HAGE is a model- and environment-agnostic collaboration protocol: humans define outcomes and authority, agents execute within explicit bounds, reviewers assess candidates against obtainable evidence, and official state is separated from unverified claims. It applies to software, research, digital content production and other engineering work with deliverables. Agents do not need to communicate directly.

HAGE is not an agent harness, security sandbox, quality certification, execution engine or guarantee of correctness. It may coexist with spec-driven development, agile practices, Git/PR workflows, CI and existing security policies. Adopters remain subject to their own legal, authorization, safety and privacy requirements.

This document uses **MUST**, **SHOULD** and **MAY**: an applicable unmet MUST prevents a conformance claim for its scope; deviations from SHOULD should have a recorded reason; MAY indicates an optional implementation. Roles, gates and records are logical concepts and need not be separate processes or files.

## 1. Roles, authority and trust

| Role | Responsibility | Authority that cannot be impersonated |
|---|---|---|
| Owner | Defines intent, risk tolerance, authorization and outcome acceptance; may designate a human delegate | Agents cannot grant themselves Owner authority |
| Coordinator | Decomposes tasks, maintains the authoritative state entry point, selects execution and review methods, coordinates revisions | Cannot treat its inference as Owner approval |
| Executor | Implements, experiments, records changes and submits candidates within agreed scope | Cannot present self-reported results as independent acceptance |
| Reviewer | Assesses against the task contract using independently obtainable evidence; reports limitations and defects | Cannot replace required Owner outcome acceptance |
| Release authority | Accepts and releases candidates within approved authority; may be a human or a preauthorized execution system | Cannot bypass unmet mandatory gates or expand its own authority |

One person may perform multiple roles, but records MUST identify the capacity in which they acted. For low-risk tasks, Coordinator and Executor may coincide; review independence cannot be inferred merely from role labels or model brands.

- **HAGE-01 (Scope authorization)**: A task MUST have an identifiable source of authority, permitted scope, protected objects, prohibited actions and escalation conditions. Do not perform actions of uncertain authority, outside scope or requiring separate approval until authorization is obtained.
- **HAGE-02 (Bounded autonomy)**: Within approved scope, the Executor MAY choose technical implementation, perform reversible routine work and iterate within agreed verification and resource bounds. The Owner's ultimate goal, historical authorization or read access cannot be extrapolated into unrestricted write, upload or release permission.
- **HAGE-03 (Identity and capability disclosure)**: Task and review records MUST identify actual executors and reviewers, environments, accessible objects and actions or objects they could not access or execute. Record model versions when available; otherwise mark unknown. Never claim to have run, observed or independently verified something that was not actually performed.
- **HAGE-04 (Human accountability)**: The Owner retains decision authority over outcomes, irreversible or sensitive actions and out-of-scope changes. Condition-based preauthorization is permitted for low-risk recurring operations and routine releases; authorization MUST record scope, conditions and invalidation conditions. Routine technical choices do not require repeated approval by default.

## 2. Risk profiles

Select a profile proportional to risk rather than pursuing the highest level. Profiles may be assigned per task or subtask; underlying authorization restrictions are not waived by lightweight operation.

| Dimension | L1 Lightweight | L2 Structured | L3 Governed |
|---|---|---|---|
| Typical work | Small reversible scripts or documentation changes | Cross-agent software or research tasks | Irreversible, high-impact, long-running production or highly subjective tasks |
| Required records | Intent, scope, candidate, checks and limitations | L1 plus task ID, baseline, evidence, separate review and durable state pointer | L2 plus frozen candidate/baseline, independent verification plan, approvals and recovery/rollback records |
| Review | Explicit self-check or human inspection, without claiming independence | Separate review, disclosing independence and coverage | High-impact mandatory gates require independent evidence verification and direct human acceptance where necessary; if unavailable, block the affected release or narrow to verified scope |
| Authorization | Low-risk actions may be preauthorized | Explicit key boundaries and acceptance authority | High-risk actions and release require explicit authorization bound to the candidate/conditions |
| Carrier | One issue, PR or short record | PR, review directory, ZIP, etc. | Frozen manifest, evidence package, version and approval chain (format-neutral) |

- **HAGE-05 (Profile selection)**: Before work, identify the applicable risk profile and rationale. Assess impact, reversibility, secrets/personal data, cross-session duration, subjectivity, verifiability and resource overhead. Escalate the profile/authorization before proceeding if new risk arises. L3 process SHOULD NOT be imposed without corresponding risk; if requirements conflict, apply the stricter applicable conditions.

## 3. Task lifecycle

```mermaid
flowchart TD
  I[Intent and authorization] --> T[Task contract]
  T --> E[Bounded execution]
  E --> C[Candidate and evidence]
  C --> R[Review and gates]
  R --> D{Conditions met?}
  D -->|No| X[Repair, narrow, or stop]
  X -->|New attempt| E
  D -->|Yes| A[Acceptance and authorization]
  A --> B[Release or accepted baseline]
  B --> N[Next authorized task]
```

- **HAGE-06 (Task contract)**: Before execution, a retrievable task contract MUST contain at least a uniquely identifiable task, intent, scope, baseline/initial state, success criteria, expected checks, applicable profile, authorization and prohibitions. L2/L3 SHOULD record dependencies, verification methods, delivery location, stop/escalation rules and protected objects; specify whether parallel work is allowed.
- **HAGE-07 (Baseline and scope control)**: Before changes, the Executor MUST check applicable initial state and authority; for L2/L3, material discrepancies in task inputs, dependency versions, workspace or baseline references MUST be resolved. Multi-agent tasks SHOULD use isolated workspaces/controlled branches or explicit write partitions and verify conflicts and boundary-crossing side effects during integration. Unverified reports cannot serve as the current baseline.
- **HAGE-08 (Execution and revision)**: Each round MUST preserve actual changes, significant experiments and failures, known side effects, deviations from the contract and unfinished items. When blocked, out of budget, repeatedly making no progress or facing new risk, use targeted repair, scoped reduction, model/tool escalation, human intervention or stop; do not expand authority unilaterally. Revisions create distinguishable candidates; superseded evidence SHOULD remain traceable.
- **HAGE-09 (Candidate delivery)**: Executors MUST submit candidate identity, corresponding evidence, known limitations and a change record; even failed execution MUST provide sufficient checkpoints for recovery or assessment. L2/L3 candidates SHOULD be independently transferable and include reproducible verification steps or clearly explain why reproduction is unavailable.

### 3.1 Recommended working strategies (not mandated production algorithms)

Prefer the smallest discriminating experiment: rule out risky assumptions before expanding at scale. Do not retain a poor approach simply because resources have already been spent. Allocate models based on demonstrated task capability, context capacity, tool access, cost, speed and failure risk. Prefer lower-cost models for bounded or batch operations; escalate open-ended difficult work and critical review as needed. Model capability is not a substitute for actual verification. Parallelize only with clear read/write boundaries; coordinate shared resource budgets (CPU/GPU/services) and detect conflicts.

## 4. Evidence and independent review

Evidence is not synonymous with a polished report. Evidence MUST be associated with an identifiable task, candidate, time, inspected object and conditions underlying the conclusion.

| Evidence status | Meaning |
|---|---|
| CLAIMED | An assertion submitted by a party; the stated review has not yet occurred |
| VERIFIED | A designated reviewer actually performed a specified check and recorded object, coverage and result; it does not imply universal correctness |
| UNVERIFIED | A review has identified insufficient or unobtainable evidence; cannot count as PASS |

Native outputs, logs, source code, original files, repeatable tests, direct visual inspection and actual use are different kinds of evidence. Records SHOULD distinguish direct observation, recomputation and references to others' reports, rather than treating repetition as new evidence.

| Review separation | Description (not a trust certification) |
|---|---|
| SELF | Executor self-check, including its generated verification scripts |
| SEPARATE | A separate review session assesses actual materials against task criteria; disclose shared context, implementation or data dependencies |
| INDEPENDENT | Actual reverification from independently obtained or pinned inputs, trusted expectations or an independent implementation; disclose remaining shared dependencies and uncovered risks |

- **HAGE-10 (Evidence contract)**: Every mandatory check MUST reference obtainable actual evidence or an explicit gap; record candidate/baseline, criteria, method, environment and result. L2/L3 SHOULD preserve primary materials, commands, randomness and dependency versions needed to reproduce facts; where sensitive content is restricted, provide the minimum permissible evidence and describe the gap.
- **HAGE-11 (Independence)**: Self-checks, another model's summary and repeated execution of the same verifier MUST NOT be unconditionally called independent reverification. L2 requires at least SEPARATE review; high-impact mandatory L3 gates must reach the agreed INDEPENDENT level or record BLOCKED/limited scope without releasing the affected portion. Specify reviewer access and shared dependencies.
- **HAGE-12 (Authenticity boundary)**: Integrity manifests, hashes and signatures support only the identity, bytes or provenance claims they can actually demonstrate; they do not prove factual truth, adequate test coverage or correct objectives. Verifiers SHOULD check that the reviewed candidate matches the released candidate; L3 SHOULD use trusted expectations outside the Executor's write authority or equivalent controls (a common way to establish review independence), and independently obtain native state, cold-start, use negative controls or rerun as needed.
- **HAGE-13 (Coverage and confidentiality)**: Results MUST specify denominator, sample selection, untested objects and cutoff time. Share and upload only within authorized and licensed scope; do not transfer secrets, private data, restricted third-party materials or unrelated assets just to satisfy review. When evidence cannot be obtained lawfully, retain unknown/limited conclusions rather than manufacturing a pass.

### 4.1 Recommended evidence package

Use ZIP, PR, directory, versioned record or another readable carrier. A typical package contains the task contract, baseline reference, candidate, report, change record, primary evidence or accessible references, commands and parameters, failures and limitations, verification instructions and file manifest. For hash manifests, specify included and excluded files to avoid circular self-hashing; L3 SHOULD independently check integrity of critical files. ZIP integrity does not establish output correctness.

## 5. Gates, acceptance and release

Record four orthogonal state dimensions separately rather than collapsing them into a single “done.”

| Gate result | Meaning |
|---|---|
| PASS | Predefined criteria met within stated inspection scope with sufficient evidence |
| FAIL | Assessable, and at least one criterion not met |
| PARTIAL | A defined subset meets criteria, while the rest fails or is insufficiently verified; not an overall pass |
| BLOCKED | Missing dependency, authority, access or material uncertainty prevents lawful or reliable assessment/progression |
| NOT_TESTED | The assessment has not yet occurred |

| Owner acceptance | Meaning |
|---|---|
| ACCEPTED | Designated authorized evaluator explicitly accepts the specific candidate and objective |
| REJECTED | Outcome or user experience is not accepted |
| PENDING | Required acceptance is incomplete, including inability to observe |
| NOT_REQUIRED | The contract explicitly does not require separate human acceptance; authority is still required |

| Release status | Meaning |
|---|---|
| CANDIDATE | Available for assessment only; not official state |
| AUTHORIZED | Applicable gates and acceptance satisfied, with release authorization bound to candidate/scope |
| RELEASED | Actually released, with verifiable result and identity reference |
| SUPERSEDED | Former candidate or official version replaced; retained in history |

- **HAGE-14 (Quality gates)**: Mandatory and optional checks and their criteria MUST be defined in the contract. Every release MUST have at least one mandatory check of scoped outcomes and authorization boundaries. Checks SHOULD cover material failure modes proportionally to risk rather than merely checking file existence. A mandatory gate in PARTIAL, FAIL, BLOCKED or NOT_TESTED cannot release the affected scope. Narrow release scope or waive a waivable condition only after revising the contract and risk judgment, recording the reason and obtaining applicable authority; legal, safety and other non-waivable authority boundaries cannot be bypassed. Do not retroactively change criteria to manufacture PASS.
- **HAGE-15 (Separate outcome acceptance)**: Technical checks and actual outcome acceptance are separate. For subjective visual quality, usability, creative objectives or accountable high-impact judgment, required human acceptance MUST be performed by the human designated in the contract. Technical PASS is not automatically ACCEPTED. When outcomes are REJECTED, the affected candidate MUST NOT be presented as an accepted objective or official deliverable.
- **HAGE-16 (Release authorization)**: Prior to release, the release authority MUST check mandatory gates, required acceptance, authorization and candidate identity. Authorization SHOULD bind candidate version/hash, scope, target environment or equivalent constraints; recheck if changes, drift, revocation or expiration occur. L1 may use conditional preauthorization in the task contract; L3 MUST record explicit candidate-bound authorization. Record actual release status and verification method after execution; without an execution result, do not mark RELEASED.
- **HAGE-17 (Rollback and history)**: L2/L3 MUST retain recoverable baselines and change relationships; L3 MUST have a rollback or risk-treatment plan. Irreversible actions SHOULD have alternative mitigations and explicit approval. Do not silently rewrite failures, approvals, official state or historical conclusions.

Conceptual release condition (not a substitute for legal/safety checks):

```text
allow_release = current_candidate_matches
                AND at_least_one_mandatory_gate_exists
                AND all_applicable_mandatory_gates_pass
                AND required_acceptance_satisfied
                AND applicable_release_authorization_valid
```

If a condition is inapplicable, the contract MUST define why; never erase an unknown mandatory gate after the fact. A pass applies only to a specified scope and time.

## 6. Long-running context and handoffs

- **HAGE-18 (Authoritative entry point)**: L2/L3 projects MUST maintain a single locatable current-state entry point referencing authoritative decisions, current contracts, baseline/official versions, candidates, known risks and interconnected history. The entry point is navigation, not inherently authoritative over primary evidence. Agents MAY be directed to it via AGENTS.md or equivalent short instructions.
- **HAGE-19 (State distinction)**: Current Owner authority, official release records, observed environment, technical evidence and historical reports each govern different questions; a single ranking cannot override facts and authorization. If they conflict, distinguish “what is permitted,” “what actually exists” and “what has been independently verified,” and preserve and resolve discrepancies. Chat/model memory can guide retrieval but cannot by itself prove current official state or authority.
- **HAGE-20 (Resumable handoff)**: For L2/L3, a new session or model switch MUST read the relevant entry point, current authority and task dependencies, checking baseline and unfinished work before continuing. Report and resolve relevant stale or inconsistent state before proceeding. Handoffs SHOULD list task ID, baseline, progress/candidate, key decisions, blockers, next steps and needed materials; never repeat completed work without justification.
- **HAGE-21 (Continuous state maintenance)**: After termination or release, the designated maintainer MUST update the state entry point, candidates and decisions as applicable within authority, preserving authorship, versions and time. If updating fails, report unsynchronized state instead of presenting a stale pointer as current. Do not silently alter a frozen baseline.

## 7. Minimal records and conformance

These are logical records, not a required JSON format. Fields may live in one PR/issue or separate files. L1 may be concise, but applicable MUST requirements still need evidence.

| Record | Minimum fields |
|---|---|
| Task | task_id, intent, scope, baseline, profile, authorization, constraints, gates |
| Candidate | candidate_id, task_id, baseline, changes, evidence_refs, limitations |
| Review | candidate_id, reviewer, separation, methods, evidence_refs, gate_results, coverage, limitations |
| Acceptance | candidate_id, authority, required, decision, scope, reason/time |
| Release | candidate_id, gate/acceptance references, authorization, release_status, target, verification |
| Context/Handoff (L2+) | current baseline, active task/candidate, provenance links, decisions, blockers, next permitted action |

- **HAGE-22 (Conformance claim)**: A project claiming HAGE adoption SHOULD identify version, profile, task coverage, checks against applicable MUST requirements, any unmet provisions and known limitations. Conformance does not establish engineering correctness, independent certification or comparative performance superiority. Without execution evidence, claim only candidate design/document conformance.

## 8. Applicability walkthroughs (not empirical tests)

- L1: A harmless output-format change to an existing script. Define scope, old version, expected output and tests in one PR. Executor self-checks and labels SELF; merge under conditional preauthorization. No multiple ZIPs are needed.
- L2: A multi-model software module repair. Coordinator supplies a contract protecting unrelated modules; Executor delivers candidate and tests. A separate Reviewer checks differences, negative cases and scope; Owner handles material tradeoffs. Release once candidate identity matches.
- L3: A complex animation or engineered asset. Freeze inputs, define quantitative and visual acceptance, and separately record technical review and direct human observations. Visual REJECTED blocks release for the stated objective even when every quantitative check passes.
- L3: Preflighted bulk maintenance or irreversible operation. Define protected objects, candidate operations and expected results; independently verify and bind approval, then measure actual outcome after execution. Record anomalous leftovers separately; do not automatically force their removal.

## 9. Sources, status and next work

This specification is an original synthesis draft informed by long-running agent-assisted engineering practice. Role governance, spec-driven development and proportional review have precedents; HAGE does not claim to be the first or to have external certification. Related public references include [GitHub Agentic Engineering System](https://github.com/resources/insights/agentic-engineering-system), [Spec Kit](https://github.com/github/spec-kit), [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD), [AGENTS.md](https://agents.md/) and [EDA Sentinel](https://github.com/yesuright/eda-sentinel). These are related work and examples, not endorsements by their authors. P0's primary case and fuller source record are internal research; private project materials are not distributed.

Status: templates and runnable cases are included. The P4-R3 technical candidate passed targeted independent re-review; the release packaging was subsequently prepared with Owner authorization. See [review status](docs/REVIEW-STATUS.md).
