# P3-R1 SELF review / 验收边界
**Historical P3-R1 snapshot** — preserved as phase history, not current release status. See the parent repository’s current review-status and Owner-observation documents.

- P0 accepted direction, P1/P2 accepted as candidates. This round adds examples only; does not change the P1 or P2 specifications/templates.
- Actual implementation, candidate runs, verifier runs and rendered video are evidence from the current session. All fixture permissions and tasks are simulated. No external Agent was invoked, no independent actor/approval, no GitHub mutation and no real release.
- Primary evidence: P3-CASEBOOK.zh-CN.md / P3-CASEBOOK.md and evidence/ subdirectories.

| Gate | Result | Evidence |
|---|---|---|
| G0 original bounded fixtures, no third-party asset content | PASS (SELF) | baseline, contract, source, original geometry |
| G1 actual software positive case | PASS (SELF) | clean G0–G4 PASS |
| G2 seeded defect detection | PASS (SELF) | 8/8 blocked by combined gates; G4 alone detects 3/8, five nonfunctional failures pass G4 |
| G3 visual artifact and frame-level technical check | PASS (SELF) | A and B, 144 decoded frames each, 4 technical gates each |
| G4 prior practice cross-domain mapping and limitations | PASS (SELF) | historical primary summary with no original asset distribution; EDA public README/Trust Model actually read, not rerun |
| G5 reproducibility and package integrity | PASS (SELF) | stored and fresh software replay, packaged and regenerated visual decode, fresh extraction and tamper control |
| G6 actual human visual judgment | PENDING | A/B technical PASS; actual Owner acceptance not received |
| G7 separate/independent external review and comparative adoption test | NOT_TESTED | no causal performance or conformance claim |
| G8 public release | PENDING | separate explicit authorization required |

## Reproduce
`python VERIFY.py` on clean extraction, Python 3.10+, Pillow, ffmpeg/ffprobe. `--software-only` explicitly skips visual verification. Do not run untrusted external Python candidates through a demo harness. The allowlist limits source replay in the closed fixture but is not OS isolation/security enforcement.

## P4 prerequisites
- Obtain real Owner judgement on the original animation example (both/neither also valid).
- Request independent review of the final repository source and reproducible cases. Check actual code and data, independent gate expectations, bilingual semantics, privacy/third-party material, license, naming, limitations, and whether templates cause unnecessary burden.
- Real comparative adoption/overhead experiment remains open. A public preview may explicitly label it untested rather than assert improvement; publish only following Owner authorization.
