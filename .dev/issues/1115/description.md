# Description given to /sc:issue --create

Unify spec-panel and reflect on the shared review panel: brainstorm, then an eval suite

Goal: unify the workflows of /sc:spec-panel and /sc:reflect where possible and increase reuse, while keeping variations and configuration so each can be tuned for its own use case.

Kick off with a brainstorm (/sc:brainstorm) to find every unification opportunity, not only the ones listed here, then design, plan and implement what survives, with a full eval suite that tests the impact of each change.

Starting list from the owner's comparison (2026-12-03):
Reflect components spec-panel could use:
- citation re-read gate (evidence validator, review verify-citations already exists in the shared layer)
- input snapshot and hash drift guard (spec-panel already records the SHA-256 of the candidate and baseline)
- grounding chain against real code for specs that describe existing code
- model heterogeneity rule: merge judge and calibrator on a different model class from the reviewers
- tier decision: a cheap pass first, the full panel only when needed (spec-panel always runs the panel on a first review today)
- blind calibration (wait for the confidence-calibrator eval, issue 1112)
- spec-to-requirement coverage map (two-pass requirement extraction)
Spec-panel components reflect could use (reverse direction):
- the finding ledger with tracked statuses
- the reviser brief
- re-review of only the changed lines
- the review loop with a fix cap
- the expert persona lenses as optional reviewer lenses
Already shared today: the wonsol panel template, review panel resolve, review merge, and the grading rules in findings.GRADING_STATEMENT.

Requirements:
- Any shared component must be configurable per caller (on or off, and tunable) so spec-panel and reflect can differ.
- A full eval suite measures the impact of each unification on quality, cost, speed and reliability, before and after, per caller.
- The brainstorm may add opportunities beyond this list.

Related: issue 1112 (Confidence Eval), the review panel programme under issue 992, and the callers document docs/reference/review-panel-callers.md.

Flags as typed: `--mode feature --depth deep`. No `--type`.
