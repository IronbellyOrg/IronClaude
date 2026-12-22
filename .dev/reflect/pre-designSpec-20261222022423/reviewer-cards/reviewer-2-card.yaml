reviewer: 2
persona: qa
model_class: opus
calibration:
  calibrator_model_class: sonnet (claude-gw-tier1b)
  calibrator_diversity: full   # disjoint from the reviewer classes haiku and opus; same class as the executor (partition collision noted)
  calibrated_confidence_C: 0.7
  dimensions:
    citation_grounding: 0.75
    coverage_completeness: 0.85
    deviation_classification_clarity: 0.65
    risk_surface_coverage: 0.8
    recommendation_actionability: 0.45
  notes: "row 4's test_worker_contract.py:3433-3481 claim is misleading (a registry of exact prose lines of the skill file that contain gh/git verbs, not the VG-4 line); row 5 understates (plan:203 stages only src/ and repro/, so nothing stages scripts/ruff.sh or .ruff-version); rows 13 and 16 not verifiable by the calibrator"
report: |
  # Reflect Reviewer: Deviation Findings

  **Reviewer persona**: qa (coverage, acceptance, verification)
  **Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-618 (live worktree, no snapshot)
  **Diff scope**: none. This is a pre-execution audit of the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md` against its spec `source.md`.
  **Timestamp**: 2026-12-22
  **Total deviations**: 16

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | plan:116 | Blocking (Decision): Task 5's check "`uvx pre-commit run ruff-format --all-files` exits 0" cannot pass when Task 5 runs. **Affected action:** the compliance check for Task 5. Task 5 depends only on Task 2 (plan:94). At that point the six Markdown files are not yet reformatted, so the hook rewrites them and pre-commit exits 1. Running the hook there also reformats `SKILL.md` before Task 8 edits it, which breaks the edit-first, format-last order. This confirms Tier 1 finding F1. | plan:94, plan:107, plan:201; spec:96, spec:145, spec:148 | HIGH |
  | 2 | Drift | plan:209 | Blocking (Decision): the check "`git diff --stat` for this task touches only the seven listed paths" has no baseline. **Affected action:** the compliance check for Task 11. The plan never commits between tasks. By Task 11 the working tree also holds the edits from Tasks 3-10 (`Makefile`, `pyproject.toml`, `test.yml`, `.pre-commit-config.yaml`, both test files, `fsm.py`, three docs), so the check fails as written. This confirms Tier 1 finding F2, which it graded Medium. Under the broken-plan-check rule it is Blocking. | plan:69, 83, 96, 126-128, 141, 159, 175, 188 | HIGH |
  | 3 | Drift | plan:164-166 | Blocking (Missing): no task runs the VG-4 format gate (the format check in the `/sc:pr-submit` skill) in either of its forms. **Affected action:** verifying the second clause of issue criterion REQ-618005 ("the `/sc:pr-submit` VG-4 gate passes"). The spec's verification row requires "passes in both forms", with and without `.ruff-version`. Task 8 only greps for text. Its third bullet (plan:166) is circular: "the fallback still runs" because the text is unchanged. Wrong quoting of `uvx "ruff@$(cat .ruff-version)"` would pass every Task 8 bullet. Tier 1 missed this, and the coverage matrix marks REQ-618005 covered even though the VG-4 clause has no check. | spec:155, spec:165, spec:182 | HIGH |
  | 4 | Drift | plan:149, 166, 211 | Medium: the full-suite row (`make test`, run once) is in no task. The spec makes it the safety net for ruff callers the search missed (spec:173). The targeted tests also miss existing tests that read `sc-pr-submit-protocol/SKILL.md`, which Tasks 8 and 11 change. One of them is `tests/skills/test_worker_contract.py:3433-3481`, which pins exact lines of that file. The matrix marks this row (INF-076) unmapped, which is correct. | spec:153, spec:173 | MEDIUM |
  | 5 | Drift | plan:57 | Medium: the mode row (`git ls-files -s scripts/ruff.sh` prints `100755`) has no acceptance bullet. Task 2 checks only `test -x`. The plan does not stage the launcher until Task 11. Design decision DD-3 (spec:92, which the matrix leaves out) makes this mode a requirement of the `language: script` hook and of CI. This confirms Tier 1 finding F3. | spec:42, spec:92, spec:150 | MEDIUM |
  | 6 | Drift | plan:48-50, 57-60 | Medium: several launcher behaviours the spec states have no check: resolving the root through a symlink (spec:125), never changing directory (spec:43), exit 127 when `uvx` is missing (spec:45, spec:123), and the stderr text including the first 40 characters of the bad value (spec:44). A launcher that uses an unresolved `dirname`, or that changes into the root, passes every Task 2 bullet. | spec:43-45, spec:123, spec:125 | MEDIUM |
  | 7 | Drift | plan:146 | Medium: Task 7's grep (`git grep -nE '0\.1[5-9]...' -- ... .pre-commit-config.yaml ...`) needs Task 5's edit, but Task 7 depends only on Task 6 (plan:139). It passes only if tasks run in file order. Run in dependency order, it fails on `.pre-commit-config.yaml:131` (`rev: v0.15.20`). | plan:139; `.pre-commit-config.yaml:131` | MEDIUM |
  | 8 | Drift | plan:126-128, 159, 203, 208 | Medium: Tasks 6 and 8 edit Python files (two tests and `fsm.py`) with no format check. Task 11 then formats exactly seven paths, yet requires `format --check src/ tests/` to exit 0. If an edit from Task 6 or 8 is left unformatted, that Task 11 check fails and no task owns the fix. | plan:208; spec:116 | MEDIUM |
  | 9 | Drift | plan:77 | Medium: Task 3's last bullet needs a pull-request CI run, which does not exist while the tasks run (Tier 1 finding F4, which it graded as a Note). "The job log shows `scripts/ruff.sh`" also does not prove version 0.17.7. | spec:154, spec:180 | MEDIUM |
  | 10 | Drift | plan:146-149, 207-212 | Medium: no bullet runs the literal command in REQ-618005, `uv run ruff format --check src/ tests/`, after the reformat. It could be run here: the venv has no ruff and the ruff on PATH is 0.17.7. The spec puts off amending the criterion (spec:129), but the criterion is never checked even where it would pass. | spec:129, spec:165, spec:182 | MEDIUM |
  | 11 | Drift | plan:223-225 | Medium: the spec requires the owner to confirm the direction of the version flow "before merge". The plan only lists it in Task 12's body (plan:218), and no Task 12 bullet requires the record to contain it. REQ-618001 offers two options, and the design picks a third: IronClaude names the version and Coder follows. So this confirmation underpins the record. | spec:10, spec:170, spec:178 | MEDIUM |
  | 12 | Drift | plan:210 | Note: Task 11 uses `uv run python -m py_compile`, which conflicts with the project rule against `python -m` (Tier 1 finding F5). The plan also gives no command for "token stream is unchanged". | spec:116 | LOW |
  | 13 | Drift | matrix rows | Note: the matrix's "unmapped" rows INF-002, 004, 005, 007, 037, 053, 056, 081 and 082 are false negatives. Each is covered in substance by plan:15, 20, 21, 25, 32, 37, 49-50 or 218. The rows INF-040, 041, 047, 067 and 070 are mapped to the wrong task by word overlap; the content is in plan:20, 22 and Tasks 4, 7 and 11. | coverage slice in the brief | LOW |
  | 14 | Drift | spec:16 | Note: the spec says "four documentation files" but lists three (spec:81-83). The plan edits those three. | spec:16, spec:81-84 | LOW |
  | 15 | Drift | plan:39, 61, 118, 167 | Note: some acceptance bullets cannot be checked: "no other file is edited in this task" (plan:39) and the three "Start state: none..." lines. | n/a | LOW |
  | 16 | Drift | matrix | Note: REQ-1 and REQ-13 are reference tokens to another document, not requirements; they lower `coverage_pct` with no plan gap. This agrees with Tier 1 finding F6. | spec:3 | LOW |

  ## Adherence summary

  - Spec units audited: 29 (6 issue criteria, 14 rows of the verification table, 9 components C1 to C9)
  - Fully adherent: 19
  - Authorized expansion: 0 | Necessary deviation: 0 | Drift: 16 (3 Blocking, 8 Medium, 5 Note) | Regression: 0

  How each issue criterion is delivered and checked:
  - **REQ-618001:** delivered by Tasks 1, 2, 7 and 12. It is checked by greps. The owner-confirmation part is weak (row 11).
  - **REQ-618002:** delivered by Tasks 5 and 7, and checked by the single-source grep. I checked this: after the edits, only the dated docs still name 0.15.20.
  - **REQ-618003:** delivered by Tasks 3, 9 and 12. It is checked only by the CI run after the PR opens (row 9).
  - **REQ-618004:** delivered by Task 11, checked by both format checks. I confirmed that the six named files are gone and that `uv.lock` is ignored (`.gitignore:176`).
  - **REQ-618005:** only partly checked. The VG-4 clause has no check (row 3) and the literal command is never run (row 10).
  - **REQ-618006:** delivered by Tasks 9 and 12, and checked by their text bullets.

  ## Notes

  - **Tier 1 findings F1 to F6, re-checked:**
    - F1 is right. I raise it to Blocking (Decision), as the Tier 1 card already did.
    - F2 is right, but the card graded it Medium. I raise it to Blocking under the broken-plan-check rule.
    - F3 is right. I split it into the mode row (row 5) and the full suite (row 4).
    - F4 is right. I grade it Medium rather than a Note, because the check is both unrunnable during the tasks and too weak to prove the version.
    - F5 and F6 are right.
  - **What Tier 1 missed:** rows 3, 6, 7, 8, 10 and 11.
  - **Facts checked against the repository:**
    - The `test.yml` ruff steps at :100-106 use `run: |` blocks, so the grep in Task 3 does match the old lines.
    - `.pre-commit-config.yaml:126-134` is as the spec describes it.
    - `pyproject.toml:50-54`, :175-220 and `Makefile:50,55` are as described.
    - In `tests/cli/eval/test_ban_import_rule.py:50` and `tests/cli/eval/test_claude_process_adapter.py:437-439,468-470`, `import sys` at :45 becomes unused after the change. Task 11's lint check catches that.
    - `fsm.py:551` is text only, and no test pins the VG-4 text.
    - `scripts/verify_deps.py:82-85` treats a dependency that is allow-listed but not installed as informational, so removing ruff from the dev extra does not break `make verify-deps`.
  - **What I could not check:**
    - whether the executor `/sc:implement` commits after each task (this decides row 2);
    - whether `tests/cli/eval/` passes as a whole;
    - whether `core.fileMode` is on in CI checkouts.
  - **Matrix line numbers:** spec lines are those of `source.md` as read, and the matrix's `source.md:N` anchors agree with them.

  I ran nothing and wrote no file. The biggest risk is row 3: the VG-4 half of REQ-618005 would ship with no check at all.
