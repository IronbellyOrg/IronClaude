# Shared Debate Rules (read by every agent in this merge)

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-915
Package root (PKG): .dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145
Artifacts dir (A): PKG/artifacts/reflect-pre/merge/adversarial

## What is being merged

Three reflect UC-1 (pre-execution) reviewer cards that review a proposed implementation PLAN, not executed work:

- Variant 1 = A/variant-1-original.md (reviewer-1, persona analyzer, requested alias class sonnet)
- Variant 2 = A/variant-2-original.md (reviewer-2, persona QA, requested alias class haiku)
- Variant 3 = A/variant-3-original.md (reviewer-3, persona refactorer, requested alias class opus)

Alias classes are what was requested. Nobody in this run knows which backend actually served any reviewer or agent. Never claim backend identity from an alias name.

Authoritative calibration inputs (blind calibrator re-grades; read them, they are evidence about card quality):
PKG/artifacts/reflect-pre/reviewer-cards/reviewer-1-calibration.md (mean 0.73), reviewer-2-calibration.md (mean 0.83), reviewer-3-calibration.md (mean 0.73).
Calibration does NOT automatically settle truth: a calibrated card can still be wrong on a point, and a low-calibrated card can still be right on a point.

Ground truth sources (read the cited lines yourself before relying on any claim):
- The plan under review: PKG/TASK-WF-issueSummary-20261129-000145.md
- Its source: PKG/source.md
- The governing story: .dev/iterations/iteration-3/stories/915.md
- Current repository files the cards cite (for example tests/skills/test_model_alias_policy.py, Makefile, src/superclaude/skills/ccsession-tag/models.py, src/superclaude/skills/ccsession-tag/ccsession-models.json, src/superclaude/cli/review/data/review-tiers.default.json, .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md, src/superclaude/agents/*.md, tests/review/...).

Card citations use shorthand ("plan:29", "policy246-249", "models361-378", "story41", "source24", "Makefile218-226"). Resolve every shorthand you use to a full repository-relative path with line numbers, and say so when a shorthand cannot be resolved or the cited lines do not say what the card claims.

## Lead adjudication rules (binding for this merge)

1. Ground every contested claim against the current source, the plan, source.md and story 915.md. Agreement between variants does not prove a claim true.
2. Slot locations: distinguish (a) campaign slot data that the eval-framework design places under `.dev/evals/<campaign>/slots` (verify against .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md before relying on it), (b) the proposed framework code package `cli/lab`, and (c) the plan's own unverified reserve `src/superclaude/cli/eval/slots/`. Do not infer or recommend a replacement package location.
3. Do not broaden a missing-data issue into implementing the future eval framework.
4. Owner answer (2026-11-29): skills and commands stay alias-only; only agent files and the named data folders accept model IDs.
5. Headless `claude -p` model probing stays held. No correction may lift or route around that hold.
6. Do not require production migrations that belong to issue #916 (D3 `model: inherit` on the 32 agents, D13 migration of the 14 alias agents).
7. The scratch-agent lifecycle / verify-sync issue appears twice (Variant 1 F1 and Variant 3 F2). It is one finding and must be deduplicated.
8. Preserve each original nonblocking label/grade unless a concrete consumer consequence establishes blocking under the grading rules below.
9. Calibration does not automatically settle truth (see above).
10. No minor fixes, and no new findings outside the three input cards. The only allowed new material is the invariant probe's validation of the merge itself.

## Grading rules (the review rules this merge applies)

- A finding is **Blocking** only when at least one holds, and the finding must say which, name the affected action and give evidence:
  - **Decision**: correcting the text would change a named decision, recommendation, destination, required behaviour, outcome, acceptance check or quoted number that the plan (or a named later step) rests on; or the stated reason for such an item is false or unsupported.
  - **Missing**: a required deliverable, section, behaviour or step, named by the task, the template or the acceptance criteria (here: the source, the story, or the plan's own acceptance criteria), is absent in substance.
  - **Safety**: following the text would lose or expose data or a secret, break a safety boundary, or act outside the declared scope. Never downgraded. An unverified safety claim stays open; it is not a Note.
- **Medium**: a real defect in substance that nothing named rests on. Never fails a review.
- **Note**: a defect of form only (wording, a wrong tag/label/citation/line number on a true statement).
- The label a reviewer used (HIGH, MEDIUM, LOW) is information, not the grade. If no consumer can be established, keep the reviewer's own label and tag the row `consumer-unknown`.
- Only Blocking findings make the verdict FAIL. A zero-blocking result is a valid PASS (with notes).
- Deviation categories (reflect taxonomy): Authorized expansion, Necessary deviation, Drift, Regression. For a pre-execution plan review, a plan gap against source/story is normally Drift; say so if another category fits better.

## Write discipline for every agent

- Write ONLY your assigned file(s) under A. Create the file first as a stub (headers plus `<!-- TODO -->` placeholders), then fill sections in place as you finish each one. Never write anywhere else. No product edits, no git operations, no Bash that mutates anything, no headless `claude -p`, no network calls.
- Return only the path(s) you wrote and a one-line status.
