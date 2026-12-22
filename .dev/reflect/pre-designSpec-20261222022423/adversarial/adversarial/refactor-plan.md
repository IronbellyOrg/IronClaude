# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (variant-1-original: reviewer 1, analyzer lens, haiku class, calibrated C 0.73), file `variant-1-original.md`
- Incorporating strengths from: Variant 2 (variant-2-original: reviewer 2, qa lens, opus class, calibrated C 0.70), the debate rounds, and the Round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 7
- Risk level: Low (the output is a review report; no code or plan file is edited)

The result is ONE reflect reviewer report for the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md` against its spec (`source.md`, same folder). Its Deviations table is the final merged findings list below (19 rows: 4 Blocking, 7 Medium, 8 Note), each row graded by the prefix of its "What diverged" cell and carrying its debate confidence. Category is `Drift` on every row (debate point A-002: Drift is the closest category; the grade cell carries the meaning).

## Planned Changes

### Change 1: Final findings list in the Deviations table (from Variant 1, Variant 2 and the debate)
- **Source**: Variant 1 rows 1 to 5, Variant 2 rows 1 to 16, `debate-transcript.md` scoring matrix
- **Target**: Base, section Deviations (restructure to the 19 rows below, ordered Blocking, Medium, Note)
- **Rationale**: Debate points C-001 to C-016, X-001 to X-005 resolved at 80.8% convergence; confidences below come from the scoring matrix.
- **Integration point**: Write each row as `| # | Drift | <location> | <grade>: <what diverged, with the affected action for Blocking> | <evidence> | <label> |`. Final rows:
  - M1 `plan:116` Blocking (Decision): Task 5's check `uvx pre-commit run ruff-format --all-files` exits 0 "after the reformat task" cannot pass at Task 5 (depends only on Task 2, plan:94); the reformat is Task 11 (plan:199, 201). The hook pattern at plan:107 matches `src/**/*.md`, so an early run also reformats `SKILL.md` before Task 8 edits it (plan:157), which breaks the edit-first, format-last order. Affected action: the compliance check for Task 5. Evidence plan:94, 107, 116, 157, 199, 201; spec:96, 145, 148. Label HIGH. Confidence 63% (both advocates; C-001).
  - M2 `plan:77` Blocking (Decision): Task 3's last bullet needs a pull-request job log that cannot exist when Task 3 completes; the log "shows `scripts/ruff.sh`" also does not prove version 0.17.7. Affected action: the compliance check for Task 3. Evidence plan:67-77; spec:154, 180. Label MEDIUM. Confidence 84% (X-004).
  - M3 `plan:149, 166, 211` Blocking (Missing): no task runs the full suite (`make test`, once, alone) that spec:153 names and spec:173 makes the safety net for ruff callers the search missed. Affected action: the check that removing ruff from the dev extra breaks nothing else. Evidence spec:153, 173; plan:134, 149, 211. Label MEDIUM. Confidence 83% (X-002).
  - M4 `plan:164-166` Blocking (Missing): no task exercises the VG-4 format gate in both forms (with and without `.ruff-version`); Task 8's third bullet is circular (the fallback "still runs" because its text is unchanged), so a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` passes every Task 8 bullet. Affected action: verifying the second clause of the issue criterion on the `/sc:pr-submit` VG-4 gate. Evidence plan:157, 164-166; spec:155, 165, 182. Label HIGH. Confidence 78% (C-006).
  - M5 `plan:57` Medium: no acceptance bullet checks that git records the launcher as mode `100755` (`git ls-files -s scripts/ruff.sh`, spec:150); Task 2 checks only `test -x`. A `100644` commit makes both CI ruff steps exit 126 (invariant probe INV-016). Staging the file is the launch step's job. Evidence spec:42, 92, 150; plan:45, 57. Label MEDIUM. Confidence 78% (X-003).
  - M6 `plan:48-50, 57-60` Medium: launcher behaviours the spec states have no check: the root resolved through a symlink (spec:125), no change of directory (spec:43), exit 127 when `uvx` is missing (spec:45, 123), the 40-character value in the message (spec:44). A launcher with an unresolved `dirname` passes every Task 2 bullet. Label MEDIUM. Confidence 82% (C-008).
  - M7 `plan:126-128, 159, 203, 208` Medium: Tasks 6 and 8 edit Python files (two test files, `fsm.py`) and nothing format-checks them before Task 11, which formats seven fixed paths yet requires `format --check src/ tests/` to exit 0; no task owns that failure (INV-013). Label MEDIUM. Confidence 63% (C-010).
  - M8 `plan:218, 223-225` Medium: Task 12 requires an "open items" heading, not the owner-confirmation item for the direction of the version flow that spec:10 and spec:170 want before merge, so a record that drops it passes. Unresolved in the debate (V1: plan:218 delivers the content; V2: plan:223 cannot catch its omission). Label MEDIUM. Confidence 50% (C-012, unresolved).
  - M9 `plan:126-128` Medium: after Task 6 the two ruff tests call the launcher, which needs the uv cache or the package index; the CI `test` job (`test.yml:10-30`, parallel) and any offline `make test` now depend on it. No bullet covers it (INV-015). Label MEDIUM.
  - M10 `plan:157` with `plan:48` Medium: the launcher strips a trailing CR from `.ruff-version`, the VG-4 text `uvx "ruff@$(cat .ruff-version)"` does not, so a CRLF checkout fails VG-4 while CI passes; no bullet runs the skill form with a CRLF file (INV-004). Label MEDIUM.
  - M11 `plan:208` Medium: the 6 and 7 baseline of the format check holds at the current HEAD; the mandatory rebase onto `origin/integration` before the pull request can bring in a Markdown file with a Python fence that 0.17.7 flags, and nothing re-runs the check after it (INV-017, spec:128). Label MEDIUM.
  - M12 `plan:209` Note: the bullet `git diff --stat` for this task has no baseline in its text; the executor diffs against the task-start snapshot (`git diff "$start"`, `~/.claude/skills/sc-implement-protocol/SKILL.md` Q0 and Q2), so the check is runnable; reword to name the baseline. Label LOW. Confidence 85% (X-001, Variant 2 conceded its Blocking grade).
  - M13 `plan:139, 146` Note: Task 7's grep covers `.pre-commit-config.yaml` (Task 5's edit) but Task 7 depends only on Task 6; the executor runs in source order, so it cannot fail; add `Depends on: Task 5`. Label LOW. Confidence 65% (C-009).
  - M14 `plan:210` Note: `uv run python -m py_compile` runs through uv (the project rule bans bare `python -m`), and the plan gives no command for "its token stream is unchanged". Label LOW. Confidence 59% (C-007, X-005).
  - M15 `plan:39, 61, 118, 167` Note: bullets that state nothing a reader can run ("no other file is edited in this task"; the three "Start state: none, reads no runtime id at start" lines). Label LOW. Confidence 68% (C-015).
  - M16 `spec:16` Note: the spec says "four documentation files" but lists three (spec:81-83); the plan edits those three. Label LOW. Confidence 85% (C-014).
  - M17 `plan:203` Note: "Stage only `src/` and `repro/` paths" is correct inside Task 11 but its "only" can leave an index half-staged; nothing in the plan stages `scripts/ruff.sh` or `.ruff-version`; the launch step that commits must stage every changed path. Label LOW.
  - M18 `plan:48, 58` Note: the launcher's pattern accepts any well-formed version (for example `9.9.9`) and then fails with uv's exit code instead of 2; no bullet covers it (INV-005). Label LOW.
  - M19 coverage matrix Note: the extraction counted the reference tokens `REQ-1` and `REQ-13` (`spec:3`) as requirements, so `coverage_pct` reads 0.75 without any plan gap (`artifacts/coverage-summary.yaml:27-28`); the matrix also marks some rows unmapped that the plan covers in substance (unresolved in the debate, C-013). Label LOW.
- **Risk**: Low: wording of a report only.

### Change 2: Grade corrections taken from the debate
- **Source**: `debate-transcript.md` Round 2 rebuttals
- **Target**: Base rows 4 and 2 (modify)
- **Rationale**: Variant 1's mode-check row (Blocking (Missing)) is regraded Medium (M5; its own advocate withdrew it, C-005, 78%); Variant 1's row 2 text "the format step cannot be green until Task 11" is dropped because plan:77 asks only for a job log naming `scripts/ruff.sh` and ruff 0.17.7 (calibrator note).
- **Integration point**: Row M5 and row M2 as written in Change 1.
- **Risk**: Low.

### Change 3: Executor-protocol evidence for the baseline (from Variant 1)
- **Source**: Variant 1 Notes (U-007)
- **Target**: Base, Notes (keep, extend)
- **Rationale**: This evidence resolved X-001 and A-001 in favour of Variant 1.
- **Integration point**: Keep the Notes bullet citing `sc-implement-protocol/SKILL.md` lines 118, 129-147, 149-159, 178-192 and add the 100 line (the executor ignores `depends-on` and runs source order).
- **Risk**: Low.

### Change 4: Withdrawn and corrected claims (from the debate and the calibrators)
- **Source**: Round 1 and Round 2 "rows I would withdraw", both calibration reports
- **Target**: Base, Notes (append)
- **Rationale**: Make the corrections visible.
- **Integration point**: List: Variant 2's `test_worker_contract.py:3433-3481` pointer is withdrawn (those entries pin prose bullets with gh or git verbs, not the VG-4 line); Variant 2's `python -m` complaint is withdrawn to a Note (M14); Variant 2's row 2 Blocking grade is withdrawn (M12); the claim that Task 11 stages the launcher is wrong (plan:203 stages only `src/` and `repro/`, M17); the coverage-matrix false-negative list was not verified.
- **Risk**: Low.

### Change 5: Invariant probe summary (from Round 2.5)
- **Source**: `invariant-probe.md`
- **Target**: Base, Notes (append)
- **Rationale**: The probe added M9, M10, M11, M18 and confirmed that nothing blocks.
- **Integration point**: One bullet: 19 invariants probed, 11 ADDRESSED, 8 UNADDRESSED (HIGH 0, MEDIUM 5, LOW 3); falsifiers of "the planned fixes alone suffice": the launcher mode bit (M5) and rebase drift (M11).
- **Risk**: Low.

### Change 6: Adherence summary and verdict (restructure)
- **Source**: Variant 2 Adherence summary and its per-criterion delivery list
- **Target**: Base, Adherence summary
- **Rationale**: Variant 2's per-criterion delivery list is the stronger completeness evidence (COMP-4).
- **Integration point**: Spec units audited 29 (6 issue criteria, 14 verification-table rows, 9 components); Drift 19 findings (4 Blocking, 7 Medium, 8 Note); Authorized 0, Necessary 0, Regression 0. Verdict: FAIL, four blocking findings. Add the per-criterion list: REQ-618001 delivered by Tasks 1, 2, 7, 12 (owner-confirmation item weak, M8); REQ-618002 delivered by Tasks 5, 7 (checked by the single-source grep); REQ-618003 delivered by Tasks 3, 9, 12, checked only by a CI run after the pull request opens (M2); REQ-618004 delivered by Task 11, checked by both format checks; REQ-618005 only partly checked (M4; the literal command is routed to the section 7 text by spec:129 and spec:165, so not running it is spec-faithful); REQ-618006 delivered by Tasks 9 and 12.
- **Risk**: Low.

### Change 7: Header and provenance
- **Source**: Base header
- **Target**: Base, header (modify)
- **Rationale**: The result is a merged report of two reviewers.
- **Integration point**: Header lines: persona `analyzer + qa (merged)`, grounding root `/home/coder/workspaces/worktrees/IronClaude/issue-618` (live worktree, no snapshot), total deviations 19, convergence 0.81, base variant-1-original.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002, X-001 | Variant 2's Blocking grade for the `git diff --stat` bullet | The executor gives a task-start snapshot; Variant 2 conceded (85%) |
| C-007, X-005 | Variant 2's Note that `uv run python -m` breaks the project rule | The command runs through uv; kept only as the Note M14 |
| C-011 | Variant 2's row that the literal criterion command is never run | spec:129 and spec:165 route it to the section 7 text; Variant 2 conceded (69%) |
| C-013 | Variant 2's list of nine false-negative matrix rows | Not verified by anyone; kept only as an unresolved Note (M19) |
| C-009 | Variant 2's Medium grade for Task 7's missing dependency | Source-order execution makes it unable to fail; Note (M13) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A finding is mis-graded in the report | Edit the row; the debate transcript holds the evidence |
| 2 | Low | A grade reads wrong | Restore the Variant 1 row |
| 3 to 7 | Low | Notes or header incomplete | Re-run the merge |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T03:03:00Z
