---
card: t1-reflection-card
mode: pre
spec: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md
tasklist: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md
hypothesis_source: inline-orchestrator
claim_class: static_defect
evidence_class: source_static
verdict_direction: AFFIRM
self_reported_confidence: 0.72
---

# Tier 1 reflection card (UC-1, second review: the regenerated plan against its design)

Short names: PLAN is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md`. SPEC is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md`. This plan replaces `TASK-WF-designSpec-20261211-162040`, whose review (`.dev/reflect/pre-designSpec-20261211162724/REPORT.md`) found 5 blocking findings (M-1 to M-5), 5 Medium findings (M-6 to M-10) and 7 notes. SPEC is the first design plus its new section 13 (SPEC:429-470), which lists the corrections.

## Coverage and acceptance

- Grounded. All 5 parsed requirement ids appear on `Covers:` lines of PLAN: REQ-1209001 in 6 tasks, REQ-1209002 in 6, REQ-1209003 in 8, REQ-1209004 in 3, REQ-1209005 in 2 (`artifacts/coverage.json` of this run; the gate checks of this package printed the same counts). `coverage_pct` is 1.00.
- Grounded. The union count is 208 of 257 (`coverage_pct_union` 0.8093); 252 inferred rows kept, 22 dropped for overlapping a parsed span. A sample of the 49 unmatched inferred rows (INF-002, 016, 035, 056, 079, 115, 126, 144, 191, 203, 216, 238) shows descriptive sentences, headings and statements the plan carries in other words (for example INF-144 "`not_applicable` writes no mark" is part of the mapping sentence that PLAN Task 7 inserts, INF-056 "the reported reason is the first gate that matches" is the ordered gate run of PLAN Task 2); none is a requirement the plan drops.
- Grounded. Each of the ten corrections of SPEC section 13 is carried: plugin copies by `cp -p` with `cmp` (PLAN:19, PLAN:100, Task 13), the three forced test edits at the start of Task 8 (PLAN:142), the never-a-worker pin narrowed to the command and the contract (Task 10), the O9 pin with backticks as a limit (Task 12, PLAN:196), the write-verb classification entries (Task 12), gate 6 for a missing `dispatch=` value (PLAN:50, PLAN:58, PLAN:148), the lint, format and shellcheck checks (Task 13), the no-send requirement (Task 7's acceptance and Task 14), the pre-push recheck of #869 and #881 (Task 14), and the note corrections (Constraints, Task 4, Task 13 dependencies and user guide line).
- Pre-review self-check, fixed before this review. Two acceptance checks that the first draft of this plan carried could not pass in this workspace, and were corrected in PLAN and SPEC before the snapshot of this run was taken: `uv run ruff format --check src/ tests/` reports 6 files as unformatted at the unchanged baseline because the project environment holds ruff 0.17.6 while `pyproject.toml` pins 0.15.20 (the pinned version reports 1246 files already formatted), and `shellcheck` is not installed (the pinned `shellcheck-py==0.9.0.6` runs through `uvx` and gives exit 0 on the unchanged `settle.sh`). PLAN Task 13 now names the pinned tools.

## Spec against plan deviations

- Grounded. The structure of the first plan is kept: 14 tasks in 6 phases, each task with `Acceptance criteria:`, `Depends on:` naming only lower tasks (PLAN:46-224). The two dependency changes are Task 8 (now Tasks 2 and 3, PLAN:138) and Task 13 (now Tasks 7, 5, 10, 11 and 12, PLAN:207).
- Grounded. Task 8 holds the three edits of existing tests that the new code forces (source scan, `NEVER_IN_A_SCRIPT`, template key set), so the whole-file run that Tasks 8, 9 and 10 require can pass at the point the plan runs it (PLAN:142-148).
- Grounded. The plan no longer names `make build-plugin` as the way to make the plugin copies; it names it only to say it writes `dist/` (PLAN:19, PLAN:100).
- [INFERRED] Tasks 4 to 7 edit `SKILL.md`, the command and the contract before Task 8 runs the whole closeout protocol test file in numeric order, but Task 8 lists only Tasks 2 and 3 as dependencies; a reader who runs by dependency alone could run Task 8 first, which is still safe because Tasks 4 to 7 do not touch anything that file asserts on except the text pinned in Task 10.

## Structure and sizing

- Grounded. Task 2 remains the largest task (13 gates, three snapshots and the release, PLAN:50). Its acceptance criteria exercise the done path, kept paths, the already-released path and the missing `dispatch=` case (PLAN:54-60).
- Grounded. Task 13 is the last edit under `src/superclaude/` and ends with sync, copy, `cmp`, lint, pinned format and shellcheck, then the three test files (PLAN:205-220).

## Risks

- The release is irreversible; the protection is the gates and the readback of Tasks 2 and 9, as before.
- The live checks V-1 and V-2 cannot run in this worker session (the last Constraints bullet, PLAN:27), so the first live proof of the release and of REQ-1209005 comes after the pull request.
- A new risk of this plan: Task 12 lists each new `gh pr` or `gh api` line of `settle.sh` by its exact text in a test table, so any later edit of those lines (in the pull request review, for example) breaks `test_every_write_verb_hit_is_classified` until the entry is updated.

## Recommendations

- Add Tasks 4 to 7 to Task 8's dependencies if the executor runs by dependency only (file: PLAN:138; verifier: `Depends on:` lists Task 7).
- Keep the exact text of the new `gh pr` lines frozen after Task 2, and say so in Task 14's notes (file: PLAN:228; verifier: the notes name the classification table).
