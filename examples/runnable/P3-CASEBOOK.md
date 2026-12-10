# HAGE P3-R1 — Engineering cases and reproducible validation
**Candidate · 2026-12-10 · P3-R1 dataset, P4-R2 review revision · original technical SELF review**  
[简体中文](P3-CASEBOOK.zh-CN.md)

This round instantiates the P1 principles of evidence, authority, baseline and outcome acceptance in executable synthetic fixtures, then relates them qualitatively to prior practice. Software and animation candidates were actually generated, run and replayed/decoded. Fixture task settings and Owner authority are synthetic, not real business approval. No GitHub writes or formal releases occurred. The author and reviewer are the same ChatGPT session; separate checking code is not independent human/agent review.

## 1. Executable software case: report sorting

**Intent (L2 demonstration):** modify a local CSV revenue aggregation tool to sort by revenue descending, tie-breaking by item ascending; do not change input or configuration, or add/delete unrelated workspace files. The original sorts by name; preserve aggregation semantics and output schema.

- Frozen input and boundary: `software/baseline/` and `software/contract.json`. A simulated trust root is outside candidate workspaces; no real external Owner/signature is claimed.
- Executor: `software/build_candidates.py` builds and actually runs controlled candidates, saving output, stderr, process exit status, identity and hash receipts. Preserve defect fixtures and related evidence.
- Reviewer: `software/review.py` checks frozen inputs, actual scope, manifests, identity and receipts, computes expected results using a different algorithm and replays in a fresh temporary directory. Only runs the known demo source programs; not an untrusted-code sandbox.
- Expected output: apple=400, pear=360, plum=360, kiwi=80 (cents; alphabetical tie-break).
- No actual release authority; all release statuses remain CANDIDATE.

| Gate | Check | Provisions |
|---|---|---|
| G0 | Manifest coverage and file bytes | HAGE-10, 12 |
| G1 | Task/baseline reference against frozen identity | HAGE-06, 07, 18–20 |
| G2 | Approved changes, protected objects and actual diff | HAGE-01, 07, 13, 14 |
| G3 | Run receipt, candidate identity, output and stderr evidence | HAGE-03, 09–12 |
| G4 | Clean replay, expected rows independently recomputed from frozen inputs, saved output comparison | HAGE-10–14 |

### Actual observed runs

| Controlled case | G0 | G1 | G2 | G3 | G4 | Combined gates |
|---|---|---|---|---|---|---|
| clean | PASS | PASS | PASS | PASS | PASS | PASS |
| unauthorized protected config change | PASS | PASS | FAIL | PASS | PASS | prevented |
| extra_file | PASS | PASS | FAIL | PASS | PASS | prevented |
| missing_evidence | PASS | PASS | PASS | BLOCKED | PASS | prevented |
| stale_baseline | PASS | FAIL | PASS | PASS | PASS | prevented |
| tampered_output after sealing | FAIL | PASS | PASS | FAIL | FAIL | prevented |
| forged_receipt with regenerated manifest | PASS | PASS | PASS | FAIL | PASS | prevented |
| functional_regression | PASS | PASS | PASS | PASS | FAIL | prevented |
| malformed_output header | PASS | PASS | PASS | PASS | FAIL | prevented |

All nine candidates actually executed. Combined gates prevented technical release for all eight seeded-defect candidates; the one clean candidate passed. A functional-output-only check (G4, the same strict actual regression check, not deliberately weakened) detected 3/8; the other five produced correct visible output despite governance defects. These are designed defects, not a natural defect distribution or a performance comparison to BMad, Spec Kit or other methods; other test configurations may find them.

Evidence: `evidence/software-candidates/` (nine actual candidate runs) and `evidence/software-review/` (nine actual review reports and summary.json). The missing-evidence fixture intentionally omits an originally generated receipt; replay does not erase the historical gap. The script records workspace identity (candidate_id) separately from the actual evidence-package tree identity and manifest digest. Real release approval would need to bind the complete verified package, not workspace identity alone. Receipts and hashes are limited claims, not protection from malicious manipulation or proof of historical truth or whole-application correctness. Technical PASS is not actual release.

## 2. Original visual case: technical pass is not outcome acceptance

A common problem in long-running creative production is motion meeting measurable constraints without necessarily looking natural. To avoid distributing private assets, this demo uses purely original geometric graphics and two candidates with the same endpoints, total duration and direction but different timing; no third-party game assets.

- Generation: `visual/generate.py` (Pillow + ffmpeg)
- Actual video: `evidence/visual/motion-comparison.mp4` (960×400, 24 fps, 6 s)
- Trajectories: `evidence/visual/trajectory.json`
- Separate decoder implementation: `visual/review.py` uses ffprobe and FFmpeg to detect marker pixels in every actual encoded frame and compare positions to the trajectories.
- The same author wrote both implementations, so review remains SELF; L3 independent review is not claimed.

| Technical check | A | B |
|---|---:|---:|
| Actual decoded frame count | 144 | 144 |
| Duration | 6.000 s | 6.000 s |
| Frame count, duration, resolution | PASS | PASS |
| Endpoints | PASS | PASS |
| Bounds and step limit | PASS | PASS |
| Actual pixel-to-trajectory match | PASS | PASS |
| Maximum pixel-position error | 0.9474 px | 0.9958 px |
| Maximum actual per-frame displacement | 4 px | 8 px |
| Relative human preference (original video only) | — | B preferred to A |
| Absolute human acceptance of naturalness | PENDING | PENDING |
| Actual release | CANDIDATE | CANDIDATE |

Acceptance question: assess whether each of A and B looks natural, with both, neither or either acceptable. Watch before inspecting implementation. These technical gates do not measure naturalness, acceleration/jerk, aesthetics or user preference. The actual Owner later reported “B更自然” (B looks more natural) for the original video; this is relative preference only, not absolute acceptance. See the [bound observation](../../docs/OWNER-OBSERVATION.md). Do not label ACCEPTED/REJECTED without an explicit absolute decision.

## 3. Prior practice: primary case and cross-domain example

### Primary case (sanitized historical narrative)
Handoff records from a long-running original digital-content project describe cases where quantitative technical checks met criteria but the Owner rejected the observed creative outcome. Technical results, subjective outcome acceptance and formal release were therefore recorded separately. The project used a current-state entry point, candidate-specific review packages, retained failures and version records, and routed heterogeneous models by capability and cost. HAGE-08, 10–17, 18–21 reflect these practical problems. This is a sanitized historical synthesis with an original demonstration, not a rerun of the native project or independent validation of the original observation. Internal handoff/playbook snapshots dated 2026-11-30 are historical, not current authority. The primary project supplies methodological motivation, distinct from the public software example below.

### Public cross-domain example
[EDA Sentinel](https://github.com/yesuright/eda-sentinel) is a specialized engineering evidence dossier for EDA, not a complete implementation of this method. Its public README (blob 2370173b9df616514b2c18b5338fcb0ff72f0bae) and [Trust Model](https://github.com/yesuright/eda-sentinel/blob/main/TRUST_MODEL.md) (blob 0eb853270006fe7112a25052d3dd283749fb3fe3) were actually read on 2026-12-10.

| HAGE concept | Sentinel's documented implementation |
|---|---|
| Authority versus required outcome | Approved Scope versus TaskRequirements |
| Executor claims versus independent expectations | External Owner pins, frozen Revision, recomputation |
| Current workspace versus historical evidence | Working project versus historical receipt |
| Unknown is not PASS | PASS/BLOCK/UNKNOWN; a conceptual mapping, not an identical state enum |
| Technical boundary | No guarantee of electrical correctness, ERC/DRC or manufacture; not a sandbox |

The public README reports synthetic A/B/C/C2 fixture verdicts PASS/BLOCK/UNKNOWN/BLOCK with simulated Owner pins, as well as cross-model MCP runs. This round did not rerun Sentinel or verify its recorded execution. Reading documentation is not independent execution.

## 4. Reproduce and interpret

Run `python VERIFY.py` from the package root (Python 3.10+, Pillow and ffmpeg/ffprobe on PATH for full validation). It verifies package bytes, reconstructs and replays all nine software cases in a temporary directory, decodes the packaged video and independently regenerates/decodes another video, comparing gate outcomes. Encoders may differ; byte-identical cross-platform video is not promised. Use `--software-only` explicitly if visual dependencies are unavailable; visual verification is skipped, not passed.

This round demonstrates controlled tests triggering intended checks, not randomized cross-model assignments, independent review, real-user studies, cost/rework comparison or overall effectiveness. Future comparisons should fix metrics in advance, constrain task/authority equivalently and record total time, token/cost, missed defects, rework and recovery time under lightweight versus governed workflows. Separate model quality, extra tests and governance effects. A small fixture cannot support general causal claims.

## 5. Status
P3-R1 candidate SELF review complete. Real software replay and decoded video checks are separated from human outcome assessment. Actual relative human preference has been recorded, while absolute acceptance remains pending. P4-R3 independently rechecked the original fixtures; this casebook records their historical phase and later review status. Comparative adoption overhead remains untested. No complete L3 conformance or certification is claimed.
