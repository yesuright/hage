# Three illustrative walkthroughs / 三种演示性走查
**SYNTHETIC / 全部为虚构记录，非真实项目执行、真实审批或独立审查。**  
IDs below are simulated. These worked examples illustrate how to fill records; do not use them as actual evidence or authorization.

## A — L1: reversible output change / 可逆输出修改
**Template:** 01-LIGHTWEIGHT; one record only.

| Field | Simulated populated value |
|---|---|
| task_id | SYN-L1-01 |
| intent | Change a local formatter's delimiter from comma to tab / 本地格式化脚本逗号改制表符 |
| scope | formatter.py, test_formatter.py only; no publish to internet |
| baseline | demo-v1 |
| profile | L1; reversible, isolated, no private input |
| authorization | SIMULATED Owner preauthorizes those edits and a local merge if G1 passes; no separate human outcome acceptance is required by the contract |
| gates | G1 mandatory: expected output and only two permitted files changed; tests and diff |
| acceptance_required | no, by simulated contract |
| candidate_id | demo-v2 |
| changes | delimiter + regression test |
| evidence_refs | simulated E1: tests 3/3, E2: diff two files |
| limitations | synthetic inputs only; no genuine runtime evidence |
| review | SELF, G1 PASS within fictional scenario |
| acceptance | NOT_REQUIRED |
| release | AUTHORIZED for fictional local merge only; actual release NOT executed |
| next_action | In real use, read back after permitted local merge; otherwise stay candidate |

**Expected path:** one record, no separate zip, no extra human round for a preauthorized low-risk action.

## B — L2: evidence gap / 证据缺失
**Templates:** 02 + 03 + 04 + 07; 09 for repair. Folder or PR, not necessarily ZIP.

| Field | Simulated populated value |
|---|---|
| task_id | SYN-L2-01-R1 |
| intent | Repair a report generator without changing its input format |
| scope | report generator and tests; schema.json protected |
| baseline | demo-report-B0 |
| authorization | SIMULATED Owner allows bounded edit only; no release permission |
| profile | L2; multiple sessions, regression risk |
| gates | G0 baseline/scope; G1 output regression; G2 protected input format |
| candidate_id | demo-report-C1 |
| evidence_refs | simulated candidate source and claimed PASS log; original input fixture absent |
| review_separation | SEPARATE (illustrative; shared implementation, no original fixture) |
| review | G0 PASS; G1 BLOCKED (fixture unavailable); G2 PASS (simulated schema diff) |
| limitations | No actual input regression possible |
| acceptance | NOT_REQUIRED by simulated contract |
| release | CANDIDATE; not eligible |
| state_entry | demo state → B0 official, C1 candidate, G1 blocked |
| next_action | 09 revision: obtain authorized fixture or narrow approved objective; recheck G1; do not copy old PASS |

**Expected path:** different model saying PASS is not additional evidence. Missing material is not an excuse to mark PASS. No real release.

## C — L3: technical pass, outcome rejected / 技术通过、主观验收否决
**Templates:** 02 + 03 + 04 + 05 + 06 + 07 + 09; 08 if context switch.

| Field | Simulated populated value |
|---|---|
| task_id | SYN-L3-01-R1 |
| intent | Produce an original, natural six-second animated movement |
| scope | candidate animation only; frozen character rig and assets protected |
| baseline | demo-rig-B0 (frozen identity) |
| authorization | SIMULATED Owner permits candidate; separately bound release required |
| profile | L3; subjective outcome, long pipeline, protected assets |
| gates | G0 baseline; G1 frame/timing; G2 bounded pose/contact metrics; G3 protected rig |
| candidate_id | demo-motion-C1 |
| evidence_refs | simulated native animation, frames, metrics, original baseline refs |
| review_separation | INDEPENDENT *in fictional scenario*: independent metric recomputation from pinned input, not an actual verification |
| review | G0–G3 PASS in fictional scope |
| limitations | Metrics don't demonstrate natural movement |
| owner_acceptance | REJECTED (fictional human finds motion stiff) |
| release | CANDIDATE; not eligible, no actual release |
| state_entry | B0 remains official, C1 rejected as target result |
| next_action | Preserve C1, test a different candidate; no relabeling of previous technical pass |

**Expected path:** only a new, authorized and reviewed candidate can be considered for acceptance/release. The evidence for C1 remains historical. This example is inspired by the general class of problems in complex creative engineering, not a depiction or distribution of private project assets.
