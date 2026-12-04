# Merged reflection card (UC-1), run 2

Base variant: reviewer 3 (opus, refactorer), with findings merged from reviewers 1 and 2, the debate (two rounds) and the invariant probe. Grades follow the review severity rule; reviewer labels (HIGH, MEDIUM) are information only.

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md` (cited as PLAN:<line>). Source: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/source.md` (cited as source.md:<line>). Code paths are relative to the repository root.

Result: 3 Blocking, 5 Medium, 17 Note. The six Blocking findings of the earlier review (B1 to B6 of source.md:36-41) are each fixed in the plan text; the three below are new in this plan.

## Blocking

### B1. Task 6's skipped-window label contradicts Task 5's exact-text acceptance (Blocking, Decision)

Task 5 requires an accepted copy to give coverage exactly `read (kept copy)` (PLAN:101) and its test file to pass (PLAN:104); its tests follow the `_read` helper style (PLAN:98), which builds an Orca row with no dispatch times (tests/sweep/test_probes_allowlist.py:2540-2548). Task 6 then gives every accepted row that has no `dispatch_ended` the text `read (kept copy; window check skipped: dispatch_ended absent)` (PLAN:112) and requires the same test file to pass (PLAN:119). A Task 5 accept test written as instructed fails when Task 6 lands, and nothing says which text wins or that Task 5's tests change. Affected action: Task 6's acceptance run and the final review of Task 5's acceptance lines. Found by reviewers 1 and 3; all three advocates agree. Fix: say in Task 5 that its accept tests build the Orca row with `dispatch_started` and `dispatch_ended` inside the window, or restate PLAN:101 as "coverage starts with `read (kept copy)`", and say Task 6 updates the affected Task 5 test lines.

### B2. Task 10 needs "a Run created after Tasks 1 to 9", an owner decision the plan does not list (Blocking, Missing owner step and Decision)

Task 10 runs the live check "on a Run created after Tasks 1 to 9" (PLAN:171) and its acceptance says "on the new Run" (PLAN:175). The worker contract keeps one Run per project, allows a second Run only on the owner's decision in chat, and forbids a rollover while the old Run has open workers (src/superclaude/core/WORKER-CONTRACT.md:95-99). The plan's list of owner decisions (PLAN:27) has no such decision. The "authorized operations only" and stop-blocked clauses in Task 10 (PLAN:171) keep this from being a safety breach, but they leave no route to a pass. The issue's own acceptance wording asks for a new Run (.dev/issues/954/issue-body.md:72), so dropping the words changes the issue's acceptance. Found by reviewer 3; all three advocates agree after Round 2. Fix: add the owner decision about a second Run to PLAN:27 and Task 10, or ask the owner to accept a dispatch admitted after the change on the bound Run.

### B3. Task 7's guard-refused test cannot pass with a realistic fixture (Blocking, Decision)

Task 7 says a row with a kept `blocked` copy and a guard-refused Orca body is finished by the guard rule, and its acceptance says each case passes (PLAN:127, 129, 132). Rule 1 (`blocked_contract`) runs before rule 7 (`finished`) (src/superclaude/cli/sweep/classify.py:432-443), and for a `blocked` contract with a settled Orca outcome it returns waiting (classify.py:225-252; `_settled` at classify.py:118-119); a guard refusal reports `worker_done --outcome failed`, which is settled. The worker contract also says a guard-refused body comes with no contract at all, because nothing ran (src/superclaude/core/WORKER-CONTRACT.md:327), so no kept copy can exist for such a row. The premise of the earlier review's M5 (source.md:51) holds only for non-blocked contracts. This also removes the narrower question of the conflict force against the guard branch (diff point DP-7): there is no row that has both. Found by the invariant probe and verified by the orchestrator in the code. Fix: replace the test with "a guard-refused row with no copy is finished by the guard rule and no kept copy is read for it", and state that rule 1 keeps a kept `blocked` copy at waiting.

## Medium

### M1. The fallback runs only for `WORKTREE_GONE_REASON` (Medium)

The fallback starts only when a candidate's reason is `WORKTREE_GONE_REASON` (PLAN:94). That reason is returned only when `obs.worktree_path` is known and the folder is gone (src/superclaude/cli/sweep/probes.py:2004-2012). Two cases never reach it: a removed folder nested under the sweep root, which is always an allowed base (probes.py:1763) and so gets "absent" and is skipped (probes.py:2030-2041); and a row whose Orca record no longer names the worktree [INFERRED; ended workers keep a path per probes.py:542-550]. Orca places worktrees outside the checkout, so the first case is narrow, and Task 10 stops blocked on a miss (PLAN:171). Reviewer 2 graded it Blocking; the other two reviewers and two of three advocates graded it Medium. No test covers either case (PLAN:98, 101).

### M2. "Named in the brief" is tested against paths from the result body too (Medium)

Task 5 compares the receipt's `source_path` with `_contract_candidates(obs)` (PLAN:96), which reads both `task_spec_text` and `body_text` (src/superclaude/cli/sweep/probes.py:1251-1266). A path that appears only in the worker's result body passes a check the plan calls "named in the brief", and the planned negative test does not separate the two (PLAN:98). Only the coordinator writes the receipt, and the dispatch id, run id and hash must still match (PLAN:96), so no forged copy results. Fix: compare against `task_spec_text` candidates only, or name the check "task text or result body".

### M3. "Its own distinct reason" is not what the reason table gives (Medium)

PLAN:102 requires every refusal to have its own distinct `kept copy refused:` reason, while PLAN:96 gives one reason to several listed cases (a wrong-dispatch receipt and a prior dispatch's copy; invalid YAML, a list document and a missing status; a symlinked folder and a folder outside the root), and PLAN:98 lists them as separate tests. The controlling sentence at PLAN:96 says each check is its own constant, so the intent is clear; the acceptance wording is what cannot be met literally.

### M4. Task 9's `--from` wording cannot be followed by Task 2's rules (Medium)

Task 9 says to pass the contract path "exactly as the brief names it" (PLAN:155). Task 2 refuses a `--from` that is not absolute or not named `return-contract.yaml` (PLAN:52). A brief names a report folder, or a relative path (src/superclaude/cli/sweep/models.py:42-55, 75-91). Followed literally, keep refuses, `--check` fails and the removal gate stops (PLAN:65), so nothing is lost. Fix: say the coordinator passes the brief's report folder joined with `return-contract.yaml`, as an absolute path against the worker's worktree.

### M5. Task 2 and Task 3 do not check the folders above the kept-copy folder (Medium)

Task 2 creates `<root>/.dev/run-contracts/<dispatch>/` (PLAN:52) and Task 3 refuses only a symlinked or missing leaf folder (PLAN:65). A symlink at `.dev/run-contracts` itself would pass keep and `--check` while the sweep refuses the copy as outside the root (PLAN:96). Planting it needs same-user write access to the Coordinator checkout, and nothing is overwritten or lost, so the result is a gate and sweep disagreement that fails closed. Found by the advocate for reviewer 2; graded Medium by all three advocates after Round 2. Fix: apply the sweep's containment check in Task 2 and Task 3 and add an ancestor-symlink test.

## Note

- N1: a real-clock `kept_at` against fixed-clock tests is a trap only if a test adds fixed dispatch times; a row with no `dispatch_ended` skips the window (PLAN:52, 98, 112, 142; tests/sweep/conftest.py:170-172).
- N2: the slack can come only from the owner in practice, because the only recorded admit time comes from Task 10, which depends on Task 6 (PLAN:110, 138, 169); intended by source.md:36.
- N3: Task 1 says `contract_status` returns a value "only when `_yaml_top(text)` is a mapping", but `_yaml_top` always returns a dict (PLAN:35; src/superclaude/cli/sweep/probes.py:824-836).
- N4: the edit constraint omits the package's `./artifacts/` folder that Tasks 6 and 10 write (PLAN:26, 117, 174).
- N5: Task 9's list of tests that read WORKER-CONTRACT.md omits tests/skills/test_run_use_procedure.py (PLAN:159).
- N6: the pinned phrase `only the coordinator writes a kept copy` is lower case (PLAN:157) while a bullet that starts with it would be capitalized (PLAN:155); the existing phrase check is case sensitive (`assert phrase in text`, tests/skills/test_worker_contract.py:1254).
- N7: the kept record needs its own key in `_read_contracts`, which keys records by candidate path, so two dispatches sharing a worktree do not overwrite each other (src/superclaude/cli/sweep/probes.py:2024, 2042-2043; PLAN:98).
- N8: Task 7's stricter rule for kept copies (no commit-refused exemption) is flagged in Task 7 but not in the owner-decision list (PLAN:27, 127).
- N9: the new CLI must exist in the Coordinator checkout for Task 10; the stop-blocked clause catches a missing command (PLAN:171).
- N10: Task 2 adds a `--task` option the source does not list; marked as an assumption (PLAN:50).
- N11: Task 2 imports the private helper `_check_root` from src/superclaude/cli/sweep/commands.py (PLAN:50; commands.py:91).
- N12: `--check` fails once the original is gone, so it cannot re-verify after removal; Task 9 orders it before removal (PLAN:65, 155).
- N13: a kept `blocked` copy gives "waiting (a)" through rule 1, as an original `blocked` contract does today (PLAN:127, 129; src/superclaude/cli/sweep/classify.py:225-252).
- N14: the plan never names which path an accepted copy's `ContractRecord.path` holds; the copy's path is implied by "parsed kept copy <path>" (PLAN:96, 127), and `_scope_guard` drops contracts outside the sweep folders (src/superclaude/cli/sweep/probes.py:1968-1970).
- N15: the exemption is per child while keep is per dispatch; a settled but never admitted dispatch gets no copy and stays could not determine, as today (PLAN:129, 155; src/superclaude/core/WORKER-CONTRACT.md:291-292).
- N16: every read error maps to "kept copy refused: not readable", hiding the inconsistent-observation signal (PLAN:96; src/superclaude/cli/sweep/probes.py:692-706; src/superclaude/cli/sweep/classify.py:930-934).
- N17: a rerun of keep with different bytes after the original changed is refused and the rule text names no way out (PLAN:52, 65, 155).

## Checked and found sound

B1 to B6 of source.md:36-41 each have a real fix in the plan: B1 slack (PLAN:110-117), B2 missing start (PLAN:112-118), B3 wrong-row attachment (PLAN:127-133), B4 parse check (PLAN:35-43, 52, 96), B5 pinned phrase (PLAN:155-163), B6 leftover row (PLAN:94-101). The Medium and Note items M1 to M14 and N1 to N6 of the source each have plan text. `Depends on:` lines match what each task uses. Reuse of `_check_root`, `RUN_ID_RE`, `DISPATCH_ID_RE`, `CONTRACT_LIMIT`, `parse_time`, `_stable` and `_inside`. `models.py` stays standard-library only. `ContractRecord` gets its new field last with a default. Registration point (src/superclaude/cli/main.py:585-587) and `.gitignore` line 256 match. New reason constants avoid the `FORBIDDEN_VERBS` test (tests/sweep/test_probes_allowlist.py:89-102, 563-572). `OrcaObservation` has `dispatch_started` and `dispatch_ended` (src/superclaude/cli/sweep/models.py:149-150).

## Inferred-requirements postscript (coverage rows)

The spec has no labelled requirement ids; 39 rows were inferred (parsed-sparse). 33 matched a task by word containment at 0.6 or more (coverage_pct_union 0.8462). The six unmatched rows (INF-012, INF-021, INF-022, INF-034, INF-036, INF-038) are covered in the plan text by reading (PLAN:23, 138, 21, 20, 65, 23); the matcher missed them. Each quote below is verbatim from its cited spec line.

| id | spec line | verbatim quote | matched task (containment >= 0.6) |
|---|---|---|---|
| INF-001 | source.md:11 | The issue asks for a new `superclaude contract keep` command that the coordinator runs at admit to copy the contract (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout | Task 2 (0.83) |
| INF-002 | source.md:11 | a `--check` gate that must pass before `orca worktree rm` | Task 9 (0.86) |
| INF-003 | source.md:11 | a read-only sweep fallback that reads the kept copy by dispatch id after strict trust checks. | Task 5 (0.92) |
| INF-004 | source.md:11 | Orca's outcome alone must never finish a row. | Task 7 (0.71) |
| INF-005 | source.md:17 | Register the new `contract` group (none exists). | Task 2 (0.83) |
| INF-006 | source.md:18 | Writer, receipt and `--check`. | Task 2 (1.00) |
| INF-007 | source.md:19 | `_read_contracts` skips absent candidates; `WORKTREE_GONE_REASON` exists at line 2001 but only for out-of-root paths. Fallback goes here. | Task 5 (0.62) |
| INF-008 | source.md:20 | Carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source. | Task 7 (0.67) |
| INF-009 | source.md:21 | Add keep-at-admit and the pre-removal gate (removal rule at line 292). | Task 9 (1.00) |
| INF-010 | source.md:22 | No `.dev/run-contracts/` rule yet. | Task 1 (1.00) |
| INF-011 | source.md:23 | Extend sweep tests; add `tests/cli/test_contract_keep.py` (proposed). | Task 3 (0.90) |
| INF-012 | source.md:24 | Source of dispatch id and run id; Run binding risk (#755, #786). | none (best 0.50, Task 1) |
| INF-013 | source.md:36 | A slack taken from them would refuse every real copy. The new plan must say that the slack is measured only from a coordinator admit time, that a worker report time is not one, and that the task stops and asks the owner for the slack when no recorded admit time exists. | Task 6 (0.74) |
| INF-014 | source.md:37 | The previous plan also skipped it when only `dispatch_started` was absent and labelled the row "dispatch_ended absent". The new plan must skip only for an absent `dispatch_ended`, check `kept_at <= dispatch_ended + slack` when only the start is missing, label each skip truthfully, and test that case. | Task 6 (0.67) |
| INF-015 | source.md:38 | `_contract_for` in src/superclaude/cli/sweep/classify.py (lines 663 to 690) also attaches a contract by named path and by "the only contract under this row's worktree", and a kept copy sits under the sweep root; `_rule_finished` (lines 359 to 379) never compares `kept_dispatch` with the row. The new plan must exclude kept copies from those paths unless they belong to the row's own dispatch, compare the dispatch inside `_rule_finished`, and test a row that has no copy of its own. | Task 7 (0.69) |
| INF-016 | source.md:39 | `_contract_from_text` (src/superclaude/cli/sweep/probes.py lines 839 to 865) turns invalid YAML or a non-mapping into an empty record with a null `worker_status`, so "parses as a mapping through it" refuses nothing. The new plan must require a real mapping with a non-empty string `worker_status`, use one shared helper for the writer and the reader, and test a malformed copy and a status mismatch. | Task 5 (0.75) |
| INF-017 | source.md:40 | tests/skills/test_worker_contract.py line 494 pins the phrase "the coordinator merges the child branch into the feature branch, then removes the child" in src/superclaude/core/WORKER-CONTRACT.md line 292. The new plan must keep that sentence and the guard sentence at line 293 unchanged, add the new rule as separate bullets, and use rule phrases that occur nowhere else in the file. | Task 9 (0.92) |
| INF-018 | source.md:41 | `_read_contracts` appends a `worktree removed: contract gone` row (probes.py lines 2039 to 2052) and `_source_flags` (classify.py lines 930 to 934) turns any unscanned row named `contract <dispatch>` into could not determine. The new plan must say that, once a copy is accepted, no unscanned row for that dispatch is kept, and test it. | Task 5 (0.81) |
| INF-019 | source.md:47 | an unquoted `kept_at` loads as a datetime and `parse_time` (probes.py lines 484 to 491) returns None for a non-string. Write the receipt with `yaml.safe_dump`, test a keep-then-read round trip, and have the reader name a refusal for a non-string `kept_at`. | Task 5 (0.75) |
| INF-020 | source.md:48 | `_read_contracts` catches only `OSError`, `ValueError` and `OverflowError`, while `ReadFailed` (probes.py line 150) is a plain `Exception` raised by `_stable` (line 706). | Task 5 (0.71) |
| INF-021 | source.md:49 | Task 8 listed only Task 7 although its test needs the skipped-window text of Task 6. | none (best 0.55, Task 6) |
| INF-022 | source.md:50 | the plan said "the sweep writes no file", but the sweep publishes its own report, JSON pair, `latest.json` and history trim (src/superclaude/cli/sweep/commands.py lines 431 to 451). State the reading "no file except its own reports under `.dev/sweeps/`; the new fallback writes nothing" and flag it for the owner. | none (best 0.47, Task 8) |
| INF-023 | source.md:51 | a guard-refused Orca body finishes a row before the contract is read (classify.py lines 361 to 365). State that exception for kept failed or blocked copies and test it. | Task 7 (0.90) |
| INF-024 | source.md:52 | the new "never remove before `--check` passes" rule has no stated exception for a discarded or never-admitted child (WORKER-CONTRACT.md line 292). Say which. | Task 9 (0.78) |
| INF-025 | source.md:53 | "bound to" is already in WORKER-CONTRACT.md (lines 93, 367 and 438), so a test on it proves nothing. | Task 9 (0.92) |
| INF-026 | source.md:54 | a kept copy's file time is the keep time. Use the receipt's `source_mtime_ns` for the record's time so a blocked wait age is not wrong (report.py lines 177 to 187). | Task 5 (1.00) |
| INF-027 | source.md:55 | it cannot test the Orca-side checks (run id, brief-named path, window). It must also compare the receipt's dispatch id with `--dispatch`, and the rule text must say `--check` is necessary and not sufficient. | Task 3 (0.90) |
| INF-028 | source.md:56 | `keep` finds its root by walking up to the first `.git` (commands.py lines 73 to 93), and a child worktree has a `.git` file. The documented command must pass `--root`, and both modes must print the root they used. | Task 2 (0.61) |
| INF-029 | source.md:57 | if `keep` stops after the copy is replaced and before the receipt is written, a rerun with the same bytes must write the missing receipt. | Task 2 (0.77) |
| INF-030 | source.md:58 | another unscanned candidate row of the same dispatch still forces could not determine after a copy is accepted (probes.py lines 2026 to 2052). | Task 5 (0.65) |
| INF-031 | source.md:59 | the receipt's `source_path` must be spelled like a brief-named path. The coordinator passes the path as written in the brief, and both sides compare with `os.path.normpath`. | Task 2 (0.69) |
| INF-032 | source.md:60 | nobody has shown that Orca still reports a settled outcome after the worktree is removed. The live check needs a stop-blocked branch when the removed worker's row is not finished. | Task 10 (0.75) |
| INF-033 | source.md:61 | the live-check task must list the tasks it uses in its `Depends on:` line. | Task 5 (0.75) |
| INF-034 | source.md:62 | the source's route line names `/sc:design` while the saved issue names `/sc:workflow`; the plan states the route it was built from. | none (best 0.36, Task 2) |
| INF-035 | source.md:63 | the `.gitignore` test must skip comment lines and lines starting with `!` (.gitignore lines 83 to 85 mention `.dev/tasks`). | Task 4 (0.82) |
| INF-036 | source.md:64 | `--check` validates `--dispatch` against the dispatch id pattern. | none (best 0.50, Task 2) |
| INF-037 | source.md:65 | say what happens to kept copies when the Coordinator checkout is retired. | Task 9 (0.71) |
| INF-038 | source.md:66 | the constraint about `.dev/issues/` and `.dev/tasks/` covers kept copies only; plan artifacts under the package are separate. | none (best 0.36, Task 4) |
| INF-039 | source.md:67 | a kept `partial` copy with Orca outcome `partial` (classify.py lines 103, 123 to 128 and 366 to 378). The source is silent, so the plan states a rule and flags it for the owner. | Task 7 (0.60) |
