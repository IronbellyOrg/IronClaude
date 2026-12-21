# Documentation Context Card

**Generated**: 2026-12-20T22:30:08Z
**Wave**: 1.5
**Scope**: src/superclaude/cli/sweep/classify.py

## Release context

- **Release**: None found
- **Artifacts**: none under .dev/releases/ (side note: .dev/brainstorms/20261214-issue-733-decision4/VERDICT.md, historical, line numbers not re-checked)
- **Summary**: No release artifact scopes the sweep frozen label. The 2026-12-14 brainstorm for issue 733 records the owner-level decision that the freeze exempts E-NO-SOURCE, E-SOURCE-MISSING, E-LEGACY and E-PLAN-NOT-REVIEWED, keeps E-NO-RULING and E-NO-TASKS frozen, and names this sweep follow-up with a test-line-453 control.
- **Confidence**: 0.9 (that nothing in .dev/releases applies)

## Architectural docs consulted

- `src/superclaude/core/WORKER-CONTRACT.md` — verdict: `unknown` — freeze definition and the four-code exemption (lines 348, 355), plus the admission at 362 that the sweep label still reads exempt rows as frozen.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — verdict: `unknown` — Table E (lines 924-941) is a stale copy: only E-RESUME-NEEDED is exempt.
- `docs/designs/orchestrator-mode.md` — verdict: `unknown` — `policy_of` interface at line 417; no code rule.
- `docs/developer-guide/sweep-engine.md` — verdict: `unknown` — consumed fields list in sweep/contract.py; no mention of the label.

> CAUTION: every doc above is `unknown` per the Section 2 currency check (no mtimes collected, no header markers); treat their claims as advisory. The contract text at WORKER-CONTRACT.md:355 is read directly in this run and agrees with the issue summary, so it is relied on for the behavior to match.

## Restrictions / decisions that constrain the fix

- `src/superclaude/core/WORKER-CONTRACT.md:355` (freeze) — "A contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze, like `E-RESUME-NEEDED`, whether it is `failed` or, for a panel FAIL, `blocked`"
- `src/superclaude/core/WORKER-CONTRACT.md:355` (limit) — "The exemption is narrow. `E-NO-RULING` ... is not exempt and stays frozen, and an `E-NO-TASKS` record from an unreadable source is not exempt either."
- `src/superclaude/core/WORKER-CONTRACT.md:355` (latest record) — "An exempt record never replaces an earlier freezing record as the plan's latest implement contract"
- `src/superclaude/cli/sweep/report.py:652` (label output) — a non-frozen row prints `unknown`, never "not frozen" (OQ-11)

## Re-frame signals

- The reported symptom is a real mismatch: the contract text exempts the four codes, the sweep code exempts only E-RESUME-NEEDED. The contract admits this at line 362, so a code change is wanted, not a spec change.
- The fix must stay narrow (four codes only, both failed and blocked), must not exempt E-NO-RULING, E-HALT-QA or E-NO-TASKS, and must not stop another frozen row of the same worktree from freezing it.
- WORKER-CONTRACT.md:362 and docs/architecture/...REFERENCE.md:929-931 become stale after the fix; the issue puts contract edits out of scope, so they are follow-up candidates.
