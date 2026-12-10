# HAGE — Human-Governed Agent Engineering

**Development preview · v0.1.0**  
[简体中文](README.zh-CN.md)

HAGE is a practical, evidence-driven collaboration methodology for people coordinating AI agents across models, environments and sessions.

An agent's claim of completion is not proof of completion. HAGE separates execution, actual evidence review, human outcome acceptance and authorization to release. It is a lightweight operating protocol for engineering and creative work, not another agent runtime.

## Start in minutes
- Small reversible task: use the [one-record L1 template](templates/en/01-LIGHTWEIGHT.md).
- Longer or cross-agent project: read the [quickstart](QUICKSTART.md) and copy the [task contract](templates/en/02-TASK-CONTRACT.md) and other templates as needed.
- High-impact or subjective work: use L3 with frozen identities, proportionate independent checks and explicit candidate-bound authority.

The [specification](SPECIFICATION.md) defines 22 rules; the [templates](templates/en/) are optional Markdown carriers, not a fixed directory or mandatory stack. A user may move tasks and authorized evidence between tools manually. No specialized framework is required.

## Evidence and examples
- [Three fictional workflow walkthroughs](examples/WALKTHROUGHS.md) show how the profiles use different amounts of process.
- [Runnable engineering casebook](examples/runnable/P3-CASEBOOK.md) contains an actual synthetic software program, controlled defects and real reruns. Combined checks identified all 8 designed defects; the same strict functional check alone identified 3. This is a deliberately constructed fixture, not a comparative benchmark for other methods.
- [Original motion comparison](examples/runnable/evidence/visual/motion-comparison.mp4) contains two 6-second clips with matching technical bounds. Both technical checks passed; an actual human [preferred B as more natural](docs/OWNER-OBSERVATION.md). No absolute acceptance or release was inferred.
- [Related work and motivation](docs/RELATED-WORK.md) explains precedents and scope.

## Reproduce the candidate
Python 3.10+; the visual example additionally needs Pillow and ffmpeg/ffprobe on PATH. Download and extract a source archive, or run `git archive --format=zip -o ../hage-source.zip HEAD` from a clone and extract it outside the clone. Run the command below from the extracted root. The exact-file manifest deliberately rejects extra files, including Git metadata in a working checkout.

```sh
python VERIFY.py
```

Use `python VERIFY.py --software-only` to explicitly skip visual verification. The verifier checks the frozen source archive's manifest, template structure, illustrative gate decisions, and actual synthetic software/visual artifacts. It is not a security sandbox, independent certification or proof of compliance. It runs only the closed, locally authored demo sources; do not use it for untrusted external candidate code.

## Scope and status
HAGE can complement spec-driven development, agile workflows, code review and CI. It does not promise correctness, independent review, security, or a general performance advantage by itself. The workflow and templates were generalized from long-running multi-agent work; actual comparative adoption overhead remains untested. The P4-R3 technical candidate passed independent targeted re-review; see [review status](docs/REVIEW-STATUS.md).

[License and attribution](LICENSE.md): documentation, templates and original example data/visuals CC BY 4.0; Python example and verification code MIT. Maintained by [yesuright](https://github.com/yesuright). See [contributions](CONTRIBUTING.md) and [changelog](CHANGELOG.md).
