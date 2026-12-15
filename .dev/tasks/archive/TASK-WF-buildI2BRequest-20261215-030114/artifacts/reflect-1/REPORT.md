# Plan review 1 (UC-1, pre-execution, shortened Tier 1 form): TASK-WF-buildI2BRequest-20261215-030114

Reviewer: one fresh read-only `reflect-reviewer` agent, no blind-calibration agent, no debate (same shortened form the earlier I-2 plans used). Persisted from the reviewer's reply by the orchestrator. Nothing was run; every claim is from reading files at the current head.

Verdict: FAIL (three blocking findings).

finding_counts: blocking 3, label_high 0, medium 2, note 6.

## Blocking

- F1 Blocking (Decision). Task 12, second acceptance bullet says nothing in `src/`, `tests/` or `docs/` names `refs/files.md` or `refs/errors.md`, while the same task requires `check_layout` to assert those two files do not exist and a negative test for "a `refs/files.md` that exists again". A literal search of `tests/` always finds them, and `docs/designs/sc-iteration-plan.md` names them today (lines 127, 143, 774, 835, 843, 1070, 1202). Correct: no live reference other than the existence assertion in `check_layout` and its negative test; no design text under `docs/` names them after Tasks 1 and 2.
- F2 Blocking (Decision). Task 8 says "only the order-constraining kinds put a story out at wave 5". Wave 5 reads only `hard` edges (`selection.py:353-383`); the code's wider set is `hard`, `partial`, `completion`, `planned-order` (`themes.py:34-39`); wave 7 lanes use `hard`, `partial`, `planned-order` (`workmap.py:32`); a `completion` link adds only a note (`workmap.py:215-216`). The audit says "only hard edges put a story out". Correct the premise and the line-28 sentence of `refs/dependencies.md`; list the `completion` "Constrains order: yes" cell as a candidate for `t8-notes.md`.
- F3 Blocking (Missing). No task fills `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` (still a stub with placeholders), a deliverable of the request. Task 12 touches it only for two open items, and the stub has no open-items section. Add a step (or extend Task 18) that fills every placeholder and gives the stub an open-items section for the audit's open items.

## Medium (follow-up candidates, not repaired)

- F4. Tasks 5 and 6 append to DV15, created by Tasks 1 and 2, but say "Depends on: Task 3" only.
- F5. `check_copied_values` (Tasks 9 and 14) does not say where `refs/approve.md` puts copied values, so the check may find nothing to compare and its negative nothing to break. The data file holds `status_words`, `pipeline_args` and `launch_routes`.

## Notes (not repaired)

- F6. The `stale` branch (`selection.py:191-192`) has no `# n` marker; the marker `# 9` sits on the `close-candidate` line above it.
- F7. Task 2's last acceptance bullet ("the shipped copy and the design file only") ignores the design folder's `result.md` edited in Task 1.
- F8. The ClickUp skill's tests are not at this head; the plan's import check is adequate (eight names found, not nine; the "keep every module-level name" rule covers both counts). Task 18 should say they were not run.
- F9. The `find` command in Task 12 lists all 18 stale refs; only `errors.md` and `files.md` go.
- F10. The other design copies (review snapshots, design-parts, merged-requirements, seed-brief) are history and are not patched; the plan should say so.
- F11. Task 15's command test cannot pass until Task 16 (already stated in Task 15).

## What was checked

Coverage of audit items 1 to 10 and every rule of the request; order and dependencies; grounding of files, symbols, test names and data keys at the current head; acceptance criteria against the plan's own text rules; safety (no GitHub write, no `.claude/` staging, no edit of `.dev/tasks/done/`, no Python change, no size limit).
