# Summary: #784 Coordinator C3: return contract printed last

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/784
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; over 4 and up to 16 hours in one coordinator protocol area)
- Effort estimate: 6 hours
- spec-route: design — The owner settled YAML in the closeout style, listed the five fields and required normal/early-stop fixture parsing.
- Plan sources: No dedicated #784 implementation plan found by the scout. Use the updated issue, `.dev/issuecleanup/c-items-review-20261203/784.md`, `docs/designs/sc-closeout.md` and the tracked historical `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`/`DECISIONS.md`, with `.dev/implement/reference-our-research-a-3463b8ef/sections/section-02.md` and `section-04.md`. PR #1124 is the OPEN #782 layout dependency, not an approved #784 implementation plan.

## What the issue asks for

At the end of one issue's workflow, and when it stops early, print one final YAML block saying what was done, what remains and what needs a person's decision. Reuse the closeout result style with issue, pr, outcome using its existing status words, escalations and stop code; this is a separate coordinator block, not FR-26's JSON verb schema or a copy of all closeout fields. A fixture test must parse all five fields and cover the early-stop case. Do not add round or Run id: they wait for #799 and #786.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | PR #1123 merged startup only; #782's complete layout is still pending. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` | Planned final-step slot in OPEN PR #1124, not yet on origin/integration. Replace scaffolding with the kept result behavior after the dependency lands. |
| `src/superclaude/skills/sc-closeout-protocol/templates/result.md` | Verified YAML pattern: `complete`, `partial`, `stopped`, PR, nested issue, escalations, stop. Coordinator outcome needs an explicit mapping, not a false identical-schema claim. |
| `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Closeout final-print and hand-back result conventions. |
| `tests/skills/test_closeout_protocol.py` | Existing result tests are a reference for fixture parsing; coordinator acceptance needs its own normal/early-stop coverage. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Current closeout, hand-back and settled-state reporting rules. |
| #782 / PR #1124; #783 | Hard dependencies: full coordinator layout remains OPEN; use #783's stop code. Startup's provisional code does not settle that dependency. |
| #771 / PR #1125, #800 and #954 | Coordinate hand-back input, settled worker state and worker-side retained contracts without duplicating their responsibilities. |

## Analysis

None: the accuracy check found the kept issue scope current, so no analysis ran. The review's older “no coordinator skill” statement is superseded by PR #1123, but that startup-only merge does not satisfy #782 or #784. Dependency and schema inspection only; no fixture tests or live coordinator run were executed.
