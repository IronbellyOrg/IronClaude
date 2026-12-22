# Reflect Reviewer - Merged Deviation Findings

**Reviewer persona**: analyzer + qa (merged)
**Merged from**: reviewer 1 (analyzer lens, haiku class, calibrated C 0.73) and reviewer 2 (qa lens, opus class, calibrated C 0.70), plus the Round 2.5 invariant probe
**Base variant**: variant-1-original
**Convergence**: 0.81
**Grounding root**: `/home/coder/workspaces/worktrees/IronClaude/issue-618` (live worktree, no snapshot)
**Diff scope**: Pre-execution audit of plan version 1 against its source spec; no implementation diff supplied
**Timestamp**: 2026-12-22
**Total deviations**: 19

Plan citations refer to `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md`.
Spec citations refer to `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md`.

Row format: Category is `Drift` on every row (the grade prefix of the "What diverged" cell carries the meaning). Rows are ordered Blocking, Medium, Note. Confidence is the debate confidence; rows added by the invariant probe were not debated. Provenance names the source: V1 (reviewer 1), V2 (reviewer 2), probe (invariant probe INV id).

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity | Confidence | Provenance |
|---|----------|----------|---------------|----------------------|----------|------------|------------|
| 1 | Drift | `plan:116` | Blocking (Decision): Task 5's check `uvx pre-commit run ruff-format --all-files` exits 0 "after the reformat task" cannot pass at Task 5 (depends only on Task 2, plan:94); the reformat is Task 11 (plan:199, 201). The hook pattern at plan:107 matches `src/**/*.md`, so an early run also reformats `SKILL.md` before Task 8 edits it (plan:157), which breaks the edit-first, format-last order. Affected action: the compliance check for Task 5. | plan:94, 107, 116, 157, 199, 201; spec:96, 145, 148 | HIGH | 63% (both advocates; C-001) | V1 row 1, V2 row 1 |
| 2 | Drift | `plan:77` | Blocking (Decision): Task 3's last bullet needs a pull-request job log that cannot exist when Task 3 completes; the log "shows `scripts/ruff.sh`" also does not prove version 0.17.7. Affected action: the compliance check for Task 3. | plan:67-77; spec:154, 180 | MEDIUM | 84% (X-004) | V1 row 2 (reworded, see Change 2), V2 row 9 |
| 3 | Drift | `plan:149, 166, 211` | Blocking (Missing): no task runs the full suite (`make test`, once, alone) that spec:153 names and spec:173 makes the safety net for ruff callers the search missed. Affected action: the check that removing ruff from the dev extra breaks nothing else. | spec:153, 173; plan:134, 149, 211 | MEDIUM | 83% (X-002) | V1 row 3, V2 row 4 |
| 4 | Drift | `plan:164-166` | Blocking (Missing): no task exercises the VG-4 format gate in both forms (with and without `.ruff-version`); Task 8's third bullet is circular (the fallback "still runs" because its text is unchanged), so a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` passes every Task 8 bullet. Affected action: verifying the second clause of the issue criterion on the `/sc:pr-submit` VG-4 gate. | plan:157, 164-166; spec:155, 165, 182 | HIGH | 78% (C-006) | V1 row 5, V2 row 3 |
| 5 | Drift | `plan:57` | Medium: no acceptance bullet checks that git records the launcher as mode `100755` (`git ls-files -s scripts/ruff.sh`, spec:150); Task 2 checks only `test -x`. A `100644` commit makes both CI ruff steps exit 126 (invariant probe INV-016). Staging the file is the launch step's job. | spec:42, 92, 150; plan:45, 57 | MEDIUM | 78% (X-003) | V1 row 4 (regraded from Blocking (Missing), see Change 2), V2 row 5, probe INV-016 |
| 6 | Drift | `plan:48-50, 57-60` | Medium: launcher behaviours the spec states have no check: the root resolved through a symlink (spec:125), no change of directory (spec:43), exit 127 when `uvx` is missing (spec:45, 123), the 40-character value in the message (spec:44). A launcher with an unresolved `dirname` passes every Task 2 bullet. | plan:48-50, 57-60; spec:43, 44, 45, 123, 125 | MEDIUM | 82% (C-008) | V2 row 6 |
| 7 | Drift | `plan:126-128, 159, 203, 208` | Medium: Tasks 6 and 8 edit Python files (two test files, `fsm.py`) and nothing format-checks them before Task 11, which formats seven fixed paths yet requires `format --check src/ tests/` to exit 0; no task owns that failure (INV-013). | plan:126-128, 159, 203, 208 | MEDIUM | 63% (C-010) | V2 row 8, probe INV-013 |
| 8 | Drift | `plan:218, 223-225` | Medium: Task 12 requires an "open items" heading, not the owner-confirmation item for the direction of the version flow that spec:10 and spec:170 want before merge, so a record that drops it passes. Unresolved in the debate (V1: plan:218 delivers the content; V2: plan:223 cannot catch its omission). | plan:218, 223-225; spec:10, 170 | MEDIUM | 50% (C-012, unresolved) | V2 row 11, V1 Notes (open item at spec:170 and plan:218) |
| 9 | Drift | `plan:126-128` | Medium: after Task 6 the two ruff tests call the launcher, which needs the uv cache or the package index; the CI `test` job (`test.yml:10-30`, parallel) and any offline `make test` now depend on it. No bullet covers it (INV-015). | plan:126-128; `test.yml:10-30` | MEDIUM | not debated | probe INV-015 |
| 10 | Drift | `plan:157` with `plan:48` | Medium: the launcher strips a trailing CR from `.ruff-version`, the VG-4 text `uvx "ruff@$(cat .ruff-version)"` does not, so a CRLF checkout fails VG-4 while CI passes; no bullet runs the skill form with a CRLF file (INV-004). | plan:48, 157 | MEDIUM | not debated | probe INV-004 |
| 11 | Drift | `plan:208` | Medium: the 6 and 7 baseline of the format check holds at the current HEAD; the mandatory rebase onto `origin/integration` before the pull request can bring in a Markdown file with a Python fence that 0.17.7 flags, and nothing re-runs the check after it (INV-017, spec:128). | plan:208; spec:128 | MEDIUM | not debated | probe INV-017 |
| 12 | Drift | `plan:209` | Note: the bullet `git diff --stat` for this task has no baseline in its text; the executor diffs against the task-start snapshot (`git diff "$start"`, `~/.claude/skills/sc-implement-protocol/SKILL.md` Q0 and Q2), so the check is runnable; reword to name the baseline. | plan:209; `~/.claude/skills/sc-implement-protocol/SKILL.md` Q0 and Q2 | LOW | 85% (X-001; V2 conceded its Blocking grade) | V2 row 2 (regraded from Blocking (Decision)), V1 Notes (F2) |
| 13 | Drift | `plan:139, 146` | Note: Task 7's grep covers `.pre-commit-config.yaml` (Task 5's edit) but Task 7 depends only on Task 6; the executor runs in source order, so it cannot fail; add `Depends on: Task 5`. | plan:139, 146 | LOW | 65% (C-009) | V2 row 7 (regraded from Medium), V1 Notes (dependency check) |
| 14 | Drift | `plan:210` | Note: `uv run python -m py_compile` runs through uv (the project rule bans bare `python -m`), and the plan gives no command for "its token stream is unchanged". | plan:210 | LOW | 59% (C-007, X-005) | V2 row 12, V1 Notes (F5) |
| 15 | Drift | `plan:39, 61, 118, 167` | Note: bullets that state nothing a reader can run ("no other file is edited in this task"; the three "Start state: none, reads no runtime id at start" lines). | plan:39, 61, 118, 167 | LOW | 68% (C-015) | V2 row 15, probe INV-012 |
| 16 | Drift | `spec:16` | Note: the spec says "four documentation files" but lists three (spec:81-83); the plan edits those three. | spec:16, 81-83 | LOW | 85% (C-014) | V2 row 14, probe INV-010 |
| 17 | Drift | `plan:203` | Note: "Stage only `src/` and `repro/` paths" is correct inside Task 11 but its "only" can leave an index half-staged; nothing in the plan stages `scripts/ruff.sh` or `.ruff-version`; the launch step that commits must stage every changed path. | plan:203 | LOW | not debated | V2 calibrator note on row 5, probe INV-016 |
| 18 | Drift | `plan:48, 58` | Note: the launcher's pattern accepts any well-formed version (for example `9.9.9`) and then fails with uv's exit code instead of 2; no bullet covers it (INV-005). | plan:48, 58 | LOW | not debated | probe INV-005 |
| 19 | Drift | coverage matrix | Note: the extraction counted the reference tokens `REQ-1` and `REQ-13` (`spec:3`) as requirements, so `coverage_pct` reads 0.75 without any plan gap (`/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/artifacts/coverage-summary.yaml:27-28`); the matrix also marks some rows unmapped that the plan covers in substance (unresolved in the debate, C-013). | spec:3; `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/artifacts/coverage-summary.yaml:27-28` | LOW | unresolved (C-013) | V1 Notes (F6), V2 rows 13 and 16 |

## Adherence summary

- Spec units audited: 29 (6 issue criteria, 14 rows of the verification table, 9 components). Source: V2 Adherence summary.
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 19 findings (4 Blocking, 7 Medium, 8 Note) | Regression: 0
- Fully adherent: not re-scored in the merge (V2 reported 19 of 29 against its 16 findings; V1 reported 15 of 20 at plan level).
- Verdict: FAIL. Four blocking findings remain (rows 1 to 4).

How each issue criterion is delivered and checked (from V2, updated to the merged row numbers):

- **REQ-618001:** delivered by Tasks 1, 2, 7 and 12. The owner-confirmation item is weak (row 8, unresolved).
- **REQ-618002:** delivered by Tasks 5 and 7, checked by the single-source grep.
- **REQ-618003:** delivered by Tasks 3, 9 and 12, checked only by a CI run after the pull request opens (row 2).
- **REQ-618004:** delivered by Task 11, checked by both format checks.
- **REQ-618005:** only partly checked (row 4). The literal command is routed to the section 7 text by spec:129 and spec:165, so not running it is spec-faithful.
- **REQ-618006:** delivered by Tasks 9 and 12.

## Notes

- **Earlier hook-order finding (F1): confirmed.** Row 1 records the execution-order failure (V1 and V2 agree).
- **Earlier task-diff finding (F2): not confirmed as an impossible check.** The plan says the diff is "for this task" (`plan:209`). The executor provides a starting snapshot for every task and defines the task-relative comparison. A bare diff command needs that baseline, but earlier uncommitted edits do not make the task-relative check impossible. Row 12 records it as a Note.
- **Earlier missing-check finding (F3): confirmed, including the full-suite omission.** The executor's optional checks do not guarantee the required standalone full-suite run or clean-base comparison. Row 3 (full suite) and row 5 (launcher mode) record both omissions.
- **Earlier pull-request evidence finding (F4): confirmed and blocking, not merely a note.** It prevents a named task acceptance check from completing at its scheduled point (row 2).
- **Earlier Python-invocation finding (F5): not substantiated as a rule break.** The command at `plan:210` runs through UV; it is not a bare Python invocation. Kept only as the Note in row 14.
- **Earlier coverage-parser finding (F6): confirmed as an evidence issue, not missing work.** The coverage summary explains that the two unmatched labels are endpoints of a prose reference to earlier requirements, not two additional requirements of this spec. See `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/artifacts/coverage-summary.yaml:27-28` (row 19).
- Every `Depends on:` line was checked. All named dependencies precede their consumers. The executor requires sequential source order unless parallel execution is explicitly authorized, so missing redundant dependencies alone do not establish another execution failure (row 13).
- Named existing edit targets and their source anchors were checked against repository contents. The two new implementation files are absent as expected. Searches found none of the six obsolete paths at their specified locations.
- Executor evidence supporting the ordering, task-relative diff and optional-test conclusions is in `/home/coder/workspaces/worktrees/IronClaude/issue-618/src/superclaude/skills/sc-implement-protocol/SKILL.md:100` (the executor ignores `depends-on` and runs in source order), `:118`, `:129-147`, `:149-159` and `:178-192`.
- The brief explicitly supplies a live worktree, not an isolated snapshot. This limits isolation; it is not evidence of a plan defect.
- Reviewer 1 ran no commands and changed no files. Runtime results and private Coder repository changes remain unverified; the version-flow confirmation remains open in `spec:170` and `plan:218` (row 8, unresolved in the debate).
- **Withdrawn and corrected claims (debate and calibrators):**
  - Variant 2's `test_worker_contract.py:3433-3481` pointer is withdrawn: those entries pin prose bullets with gh or git verbs, not the VG-4 line.
  - Variant 2's `python -m` complaint is withdrawn to a Note (row 14).
  - Variant 2's row 2 Blocking grade is withdrawn (row 12).
  - The claim that Task 11 stages the launcher is wrong: `plan:203` stages only `src/` and `repro/` (row 17).
  - Variant 2's coverage-matrix false-negative list was not verified (row 19, unresolved).
- **Invariant probe (Round 2.5, `invariant-probe.md`):** 19 invariants probed, 11 ADDRESSED, 8 UNADDRESSED (HIGH 0, MEDIUM 5, LOW 3), so the probe raised no new blocking finding. The probe added rows 9, 10, 11 and 18. Falsifiers of "the planned fixes alone suffice": the launcher mode bit (row 5, INV-016) and rebase drift (row 11, INV-017).
