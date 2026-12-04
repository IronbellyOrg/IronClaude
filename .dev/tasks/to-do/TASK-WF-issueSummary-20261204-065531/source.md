# Summary: #954 [FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/954
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex (new CLI group, trust validation across sweep modules, coordinator protocol change), so it hands off to `/sc:design`; the issue does state acceptance criteria.

## What the issue asks for

`superclaude sweep run` can only call a worker finished when it reads that worker's `return-contract.yaml`, and the worktree holding it is later removed. The issue asks for a new `superclaude contract keep` command that the coordinator runs at admit to copy the contract (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, a `--check` gate that must pass before `orca worktree rm`, and a read-only sweep fallback that reads the kept copy by dispatch id after strict trust checks. Orca's outcome alone must never finish a row. The accuracy check found the issue still current.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py | Register the new `contract` group (none exists). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/ (new `contract.py`, assumed) | Writer, receipt and `--check`. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py | `_read_contracts` skips absent candidates; `WORKTREE_GONE_REASON` exists at line 2001 but only for out-of-root paths. Fallback goes here. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/models.py, classify.py, report.py | Carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md | Add keep-at-admit and the pre-removal gate (removal rule at line 292). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/.gitignore | No `.dev/run-contracts/` rule yet. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/ and tests/cli/ | Extend sweep tests; add `tests/cli/test_contract_keep.py` (proposed). |
| Orca (worker-list, worktree rm, Run binding) | Source of dispatch id and run id; Run binding risk (#755, #786). |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1: review findings to fix in the new plan

The previous plan, package TASK-WF-issueSummary-20261204-053637, was reviewed before use. The review report is .dev/reflect/pre-issueSummary-20261204054307/REPORT.md and the merged findings with citations are in .dev/reflect/pre-issueSummary-20261204054307/adversarial/merged-output.md. This revision replaces that plan. Fix every Blocking finding below, and do not repeat the Medium and Note defects listed after them. Paths and line numbers are in this repository's own worktree (the cheatsheet paths above name the Coordinator checkout, which holds the same files).

### Blocking findings to fix

- B1, window slack: the previous plan said to derive the slack `KEPT_AT_SLACK` from fixture times. The only times in tests/sweep/fixtures are a worker report time within 1 ms of `dispatch.completedAt` (tests/sweep/fixtures/captured-task-list.json lines 38 and 40, captured-worker-show-3.json line 27); none is a coordinator admit time. A slack taken from them would refuse every real copy. The new plan must say that the slack is measured only from a coordinator admit time, that a worker report time is not one, and that the task stops and asks the owner for the slack when no recorded admit time exists.
- B2, missing start: the issue skips the window check only when `dispatch_ended` is absent. The previous plan also skipped it when only `dispatch_started` was absent and labelled the row "dispatch_ended absent". The new plan must skip only for an absent `dispatch_ended`, check `kept_at <= dispatch_ended + slack` when only the start is missing, label each skip truthfully, and test that case.
- B3, wrong-row attachment: `_contract_for` in src/superclaude/cli/sweep/classify.py (lines 663 to 690) also attaches a contract by named path and by "the only contract under this row's worktree", and a kept copy sits under the sweep root; `_rule_finished` (lines 359 to 379) never compares `kept_dispatch` with the row. The new plan must exclude kept copies from those paths unless they belong to the row's own dispatch, compare the dispatch inside `_rule_finished`, and test a row that has no copy of its own.
- B4, parse check: `_contract_from_text` (src/superclaude/cli/sweep/probes.py lines 839 to 865) turns invalid YAML or a non-mapping into an empty record with a null `worker_status`, so "parses as a mapping through it" refuses nothing. The new plan must require a real mapping with a non-empty string `worker_status`, use one shared helper for the writer and the reader, and test a malformed copy and a status mismatch.
- B5, pinned phrase: tests/skills/test_worker_contract.py line 494 pins the phrase "the coordinator merges the child branch into the feature branch, then removes the child" in src/superclaude/core/WORKER-CONTRACT.md line 292. The new plan must keep that sentence and the guard sentence at line 293 unchanged, add the new rule as separate bullets, and use rule phrases that occur nowhere else in the file.
- B6, leftover row: `_read_contracts` appends a `worktree removed: contract gone` row (probes.py lines 2039 to 2052) and `_source_flags` (classify.py lines 930 to 934) turns any unscanned row named `contract <dispatch>` into could not determine. The new plan must say that, once a copy is accepted, no unscanned row for that dispatch is kept, and test it.

### Defects the new plan must not repeat

These Medium and Note findings counted toward the route.

- M1, receipt serialization: an unquoted `kept_at` loads as a datetime and `parse_time` (probes.py lines 484 to 491) returns None for a non-string. Write the receipt with `yaml.safe_dump`, test a keep-then-read round trip, and have the reader name a refusal for a non-string `kept_at`.
- M2, reader must not crash: `_read_contracts` catches only `OSError`, `ValueError` and `OverflowError`, while `ReadFailed` (probes.py line 150) is a plain `Exception` raised by `_stable` (line 706).
- M3, dependency: Task 8 listed only Task 7 although its test needs the skipped-window text of Task 6.
- M4, wording: the plan said "the sweep writes no file", but the sweep publishes its own report, JSON pair, `latest.json` and history trim (src/superclaude/cli/sweep/commands.py lines 431 to 451). State the reading "no file except its own reports under `.dev/sweeps/`; the new fallback writes nothing" and flag it for the owner.
- M5, guard-refused corner: a guard-refused Orca body finishes a row before the contract is read (classify.py lines 361 to 365). State that exception for kept failed or blocked copies and test it.
- M6, discarded child: the new "never remove before `--check` passes" rule has no stated exception for a discarded or never-admitted child (WORKER-CONTRACT.md line 292). Say which.
- M7, vacuous phrase: "bound to" is already in WORKER-CONTRACT.md (lines 93, 367 and 438), so a test on it proves nothing.
- M8, wait age: a kept copy's file time is the keep time. Use the receipt's `source_mtime_ns` for the record's time so a blocked wait age is not wrong (report.py lines 177 to 187).
- M9, `--check` is not sufficient: it cannot test the Orca-side checks (run id, brief-named path, window). It must also compare the receipt's dispatch id with `--dispatch`, and the rule text must say `--check` is necessary and not sufficient.
- M10, default root: `keep` finds its root by walking up to the first `.git` (commands.py lines 73 to 93), and a child worktree has a `.git` file. The documented command must pass `--root`, and both modes must print the root they used.
- M11, partial write: if `keep` stops after the copy is replaced and before the receipt is written, a rerun with the same bytes must write the missing receipt.
- M12, other source rows: another unscanned candidate row of the same dispatch still forces could not determine after a copy is accepted (probes.py lines 2026 to 2052).
- M13, spelling of the source path: the receipt's `source_path` must be spelled like a brief-named path. The coordinator passes the path as written in the brief, and both sides compare with `os.path.normpath`.
- M14, after removal: nobody has shown that Orca still reports a settled outcome after the worktree is removed. The live check needs a stop-blocked branch when the removed worker's row is not finished.
- N1: the live-check task must list the tasks it uses in its `Depends on:` line.
- N2: the source's route line names `/sc:design` while the saved issue names `/sc:workflow`; the plan states the route it was built from.
- N3: the `.gitignore` test must skip comment lines and lines starting with `!` (.gitignore lines 83 to 85 mention `.dev/tasks`).
- N4: `--check` validates `--dispatch` against the dispatch id pattern.
- N5: say what happens to kept copies when the Coordinator checkout is retired.
- N6: the constraint about `.dev/issues/` and `.dev/tasks/` covers kept copies only; plan artifacts under the package are separate.
- Advisory: a kept `partial` copy with Orca outcome `partial` (classify.py lines 103, 123 to 128 and 366 to 378). The source is silent, so the plan states a rule and flags it for the owner.

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261204-061559 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-061559/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/reflect/pre-issueSummary-20261204061920/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-issueSummary-20261204-064938 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-064938/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/reflect/pre-issueSummary-20261204061920/rereview/re-review-1-card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
