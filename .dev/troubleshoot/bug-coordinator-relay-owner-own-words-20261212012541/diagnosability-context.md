# Diagnosability Context Card

**Generated**: 2026-12-12T01:30:00Z
**Wave**: 1.6
**Verdict**: unknown
**Complexity**: non-trivial (not used: no hard-stop applies to `unknown`)
**failing_component**: not localizable (see below)

## Why the audit did not run its two branches

S12 of `refs/diagnosability-audit.md` (failing_component not localizable): the symptom is a worker model applying rule text (`WORKER-CONTRACT.md` WC-3, `ledger.md`, `qa.md`). No process, logger, log configuration or exception handler sits between the rule text and the refusal, so Branch A (log-call inspection) and Branch B (log-config inspection) have no code surface to inspect, and a "log coverage" verdict about a markdown rules file would be invented. The two branches were not spawned; no branch files exist.

## Consequences recorded

- `diagnosability_verdict: unknown`, `diagnosability_hard_stop: false`, no tasklist emitted, round counter not incremented.
- `discriminator-required: no`. Reasons: `producers.md` has 0 producer rows (the pre-PR-1227 refusal wording no longer exists at HEAD); there is no captured failing-run output to search for the datum (the 2026-12-02 transcript is in another worktree and was not read); `producer-count` is a known 0, not `unknown`. This is a Grounding Gap, not a pass.
- What would make the symptom observable: the worker transcript of 2026-12-02 (issue-1009 worktree) and, for the current text, one live worker run that receives a relay (not run here).
