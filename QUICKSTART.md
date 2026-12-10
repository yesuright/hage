# HAGE quickstart — no tools to install
**0.1.0 · public preview · [简体中文](QUICKSTART.zh-CN.md) · [Specification](SPECIFICATION.md)**

HAGE requires no particular model, agent framework or elaborate project manager. It supports one individual, a coordinating assistant and one or more execution agents working manually, automatically or in combination. Templates are copyable Markdown with shared field names; blank placeholders are not authorization or evidence.

## 1. Choose a risk profile
| Work | Profile | Start here |
|---|---|---|
| Small scripts, reversible documentation, simple repairs | L1 | Copy only the [one-record task](templates/en/01-LIGHTWEIGHT.md) |
| Cross-model/session, ordinary engineering | L2 | [Coordinator instruction](templates/en/11-COORDINATOR.md) + [task contract](templates/en/02-TASK-CONTRACT.md) |
| Long-running, multiple candidates, subjective creation, high-impact or irreversible work | L3 | L2 plus frozen baseline, independent reverification, candidate-bound approval and rollback/mitigation |

Choose per subtask where helpful. L1 cannot waive privacy, security or approval restrictions. Escalate when risk increases; changing models does not establish independence.

## 2. What do you need to do?

1. **Owner (you):** state desired outcome, prohibitions, success criteria and permitted operations. You need not specify all technical details.
2. **Coordinator (often ChatGPT or another coordinating agent):** choose the profile, decompose work, write contracts, select agents based on actual capability/cost, and identify required human acceptance.
3. **Executor:** read the contract and current evidence, check the baseline, execute within authority, preserve significant evidence, failures and limitations, and deliver a candidate.
4. **Reviewer:** inspect the actual candidate and evidence against the original contract. L2 requires separate review; L3 high-impact mandatory gates require independent reverification. Do not merely restate the report.
5. **Owner / release authority:** evaluate outcomes requiring human acceptance; release only when mandatory checks, candidate identity and authority are satisfied. L1 may use conditional preauthorization without repeated approvals.

No direct agent-to-agent messaging is necessary; humans may copy a task or transfer authorized evidence. Do not spawn additional agents just to satisfy role labels when the current agent can perform and verify authorized work.

## 3. Template selection

| Template | L1 | L2 | L3 | When |
|---|---|---|---|---|
| [01-LIGHTWEIGHT](templates/en/01-LIGHTWEIGHT.md) | Use | — | — | One-record lifecycle |
| [AGENTS](templates/en/AGENTS.md) | Optional | Recommended | Recommended | Short root entry; customize before use |
| [02-TASK-CONTRACT](templates/en/02-TASK-CONTRACT.md) | — | Use | Use | Before execution |
| [03-CANDIDATE-DELIVERY](templates/en/03-CANDIDATE-DELIVERY.md) | — | Use | Use | Actual candidate and evidence |
| [04-REVIEW](templates/en/04-REVIEW.md) | Optional | Use | Use | Separate/independent assessment |
| [05-OWNER-ACCEPTANCE](templates/en/05-OWNER-ACCEPTANCE.md) | As needed | As needed | As needed | Contract requires human outcome evaluation |
| [06-RELEASE](templates/en/06-RELEASE.md) | Merge into 01 | At release | At release | Distinguish acceptance, authorization and actual release |
| [07-CURRENT-STATE](templates/en/07-CURRENT-STATE.md) | Optional | Use | Use | Current state and authoritative references |
| [08-HANDOFF](templates/en/08-HANDOFF.md) | As needed | On switch | On switch | Resume across sessions/models/environments |
| [09-REVISION](templates/en/09-REVISION.md) | As needed | On failure | On failure | Preserve failures, repair and regressions |
| [10-ROUTING](templates/en/10-ROUTING.md) | Optional | Optional | Optional | Model/resource/escalation decisions |
| [11-COORDINATOR](templates/en/11-COORDINATOR.md) | Optional | Recommended | Recommended | Coordinator-level instruction |

"Use" means capture the information, not create a separate file. PRs, issues and review directories may carry multiple records. Combining files cannot remove L3's mandatory gates or authority boundaries.

## 4. Minimal-manual-operation workflows

### L1
Give one agent the filled 01 template and ask it to complete the task, run actual checks and return the same record. Check contract alignment; valid preauthorization with passing mandatory checks can permit completion. Pause and escalate if risk grows.

### L2/L3
Give the coordinator 11, the goal and actual authority. It produces 02 and recommends agents; pass that contract and relevant materials to the Executor. The Executor submits the candidate and reproducible evidence under 03 (restricted primary materials need not be uploaded). Give the contract, candidate and shareable evidence to a separate Reviewer under 04. Use 09 for defects, 08 for session switches, 05 for human acceptance and 06 for release; maintain 07 within authority.

### Key distinctions
- Executor “done” is a claim; inspect actual evidence.
- Technical PASS is not Owner ACCEPTED; acceptance is not release permission.
- Separate review is not inherently independent reverification; record shared models, data and scripts.
- ZIP is a useful carrier across environments without Git, not a universal requirement.
- Share, execute and release only within authority; do not upload secrets or restricted materials for compliance theater.
- An incomplete gate requires repair or approved scoped reduction, not reclassification as PASS.
- Self-report, review evidence, observed workspace, official version and Owner authority address different facts.

## 5. Examples
[Illustrative walkthroughs](examples/WALKTHROUGHS.md) show L1 reversible changes, L2 evidence gaps and L3 technical pass with rejected outcomes. They are fictional template examples, not real completed projects or empirical effectiveness experiments.

## 6. Adoption claim
If claiming HAGE adoption, state version, profile, task coverage, checks against applicable MUST provisions, unmet provisions and limitations. Copying templates or passing their verifier is not proof of conformance. The P4-R3 technical candidate passed targeted independent re-review; see the [review status](docs/REVIEW-STATUS.md) for scope and limitations.
