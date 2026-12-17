- Removed "local files, not pushed" for the SPEC, DECISIONS, VERDICT, FOLLOW-UPS and section-NN.md plan files; they are pushed | `git ls-tree origin/integration`: `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md`, `debates/D01/VERDICT.md`, `spec/FOLLOW-UPS.md`, `.dev/implement/reference-our-research-a-3463b8ef/sections/section-02.md` and `section-04.md` all exist
- Pick-up note line about unpushed plan files replaced | same evidence
- Added link to the round 2 findings file (PR 860 permalink from the issue's first comment) | issue comment of 2026-11-26
- Added "Depends on" block: build after #782 (C1), approved to go ahead | PRs 1079 and 1106 merged; #782 is OPEN
- Added "Field meaning" block: Run id from Orca per the Run rule; escalations like the closeout result; style of closeout and claim contracts | src/superclaude/core/WORKER-CONTRACT.md:95-96 and :414 (PR 988); docs/designs/sc-closeout.md:193 and section 3.3 (escalations list); docs/designs/sc-issue-claim-pipeline-flag.md:240-249 (PR 1012)
- Added "Related issues" block (#782, #800, #954, #771); nothing merged or closed | #782, #800, #954, #771 all OPEN
- FR-26 Watch-out kept, now points to the owner decision; FR-26 text confirmed unchanged | .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:228 on origin/integration
- Added "Open decisions for the owner" with the schema question and three options | classify/784.md owner_decision row
not applied:
- Base branch change: the issue text names no base branch, so there was nothing to change.
- Review item "keep the done-when lines": no change needed; all kept as written. The line about following the closeout and claim contract style went into the "Field meaning" block, not into the done-when lines, so the owner's wording is untouched.
- No coordinator skill exists on origin/integration (checked by path: only tests/skills/api_error_coordinator_sim.py matches), which supports keeping the item as not started; no text change was needed for this.
- Template marker comment: the current body has none, so none was added.
open decisions:
- Same schema as the verbs' FR-26 JSON contract, a separate YAML block in the closeout style, or a separate block the verbs can also print. Default if unanswered: the builder proposes one in the plan of the #782 chain.
title: keep
