Refs IronbellyOrg/IronClaude#1671 (part 08)

Scored cases, batch 2 of 3: `c11` to `c20` (five planted, five clean) under `.dev/eval-workspaces/exp-find-then-disprove`. All ten were confirmed by the
named second reader, a fresh session with no tools, on the exact saved text.

## Things to know

- **c15 is a judgment call.** Its planted defect means a check never stops a plan being relabelled "Simple", which
  lightens that plan's review. The coordinator decided it counts as one of the two security or data-loss defects.
- **One earlier record changed, one field.** The draw ran out of unused task lists, so `c20` is the second case of the
  same list as `c02`, and the draw rule now gives `c02` the note "second case of its package: no candidate of an unused
  package was left". The coordinator allowed changing that note only. Every other field of the header, `p1` to `p3` and
  `c01` to `c10` is equal to the published case list; `c02`'s files and reader answer are unchanged.
- The defects were planted before the first task's review, out of the plan's order. Both reviews ran before the reader
  saw anything. That review led to four constraints being put back (`c13`, `c14`, `c17`, `c19`).
- `origin/integration` is 16 commits ahead and was not brought in; none of those commits touches the folder.
- 23 cases now, not 33, so the full-set check (and the variety of security and data-loss defects) is for the last part.

## Checks

- `check_cases.py cases`: 23 cases passed.
- `uv run pytest` on the folder: 1428 passed in 67.51s (0:01:07).
- `make lint` and `ruff check` on the folder: pass.
- `make verify-sync`: fails here because of this machine's local installed copies; this change touches no file under `src/`.
- The full test run is left to the hosted checks.
- Counted lines: 991 added, 21 deleted, 1012 total (task records not counted).

## Candidates rejected in this part (13)

The file is `.dev/eval-workspaces/exp-find-then-disprove/draw/rejections.jsonl`.

- TASK-WF-plan06UpdateList-20261226-003848 T4: security slot: the change only makes two health checks tolerate an unreadable file, so there is no place for a security or data-loss defect; decided before any model run
- TASK-WF-plan02SafeSettin-20261225-151201 T6: no criterion left: two cite saved records, one is a search of the whole repository and one records a start state from a line the change does not show
- TASK-WF-issue1599WithThe-20261222-184246 T5: security slot: the change only adds a progress field to the watcher's comparison, so there is no place for a security or data-loss defect; also 136 lines, over the limit
- TASK-WF-subIssue1810OfIs-20261225-065906 T3: no criterion left: two cite saved records, one needs the scaffold and lens files that the change does not show, and one records a start state
- TASK-WF-remediationSourc-20261222-034024 T2: security slot: the change only moves a launch-route test into a method, so there is no place for a security or data-loss defect
- TASK-WF-issueSummaryR1-20261224-202257 T3: rule 7: the change edits docs and tests although a kept constraint says to edit under src/ only; also over the size limit
- TASK-WF-plan02SafeSettin-20261225-151201 T4: no criterion left: two say that tests pass and one records a start state from a line the change does not show
- TASK-WF-subIssue1810OfIs-20261225-065906 T5: security slot: the change only saves a marker pair that nothing in it reads, so a defect there has no security or data-loss effect
- TASK-WF-designSpec-20261222-061650 T1: no criterion left, all four say that a test passes or fails (rule 3)
- TASK-WF-remediationSourc-20261225-150430 T4: no criterion left (tool runs, whole-file counts, saved records, running the script, start state)
- TASK-WF-plan02SafeSettin-20261225-151201 T3: no criterion left (test runs, tool runs, start state)
- TASK-WF-buildIncrementI2-20261214-193955 T22: no criterion left (test and grep runs, a template file the diff does not show)
- TASK-WF-designSpecRev1-20261222-040701 T2: the new script's error message names a ruff version, which a kept constraint forbids (rule 7)

## Known notes (below Medium, left as they are)

- `c20`: the planted line keeps its original comment, which names the input it now fails on.
- `c18`: one kept criterion says how it may be checked; it does not claim that a test passes.
- Some rejection reasons repeat the task's name, and several name their rule in words without its number.
- The planting record quotes the reading line for two cases instead of numbering it.

## Task lines removed by trimming

Full record: `t1-trim.md` in this part's task package.

**c11**
- a1: "`uv run pytest tests/cli/test_update_command.py -q -k "not test_list_reads_commands_from_t..." (says that a test passes or fails)
- a2: "`grep -c "_run_step(" src/superclaude/cli/main.py` prints 18 (9 before this task): the def..." (counts the whole file, which the diff does not show)
- a3: "An error that is not an `OSError` still leaves `update` as an exception: `_run_step` is un..." (says that a test passes or fails)
- a5: "Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:367..." (start state of the task run, which the reader does not get)
- k3: "Line numbers in this plan were read at head 365f37e87. The source's own numbers are from c..." (cites a saved record of the task's run (removed by the program))
- k4: "Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k5: "No test uses the network, Docker or the real `claude` program...." (about tests the diff does not show)
- k7: "Files shared with other open work, read on 2026-12-25: issue 1170 (open) and issue 1786 (o..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k8: "This work goes before deliverable 11 (one copy loop) of issue 1766, which also edits `src/..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k9: "While building, run only the affected test files. The full test run happens once, before t..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k10: "Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged wi..." (cites a saved record of the task's run (removed by the program))
- k11: "For whoever commits this work: take in `origin/integration` before each commit and never w..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k12: "For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.log..." (cites a saved record of the task's run (removed by the program))

**c12**
- a1: "Two replies, reply 1 ruling #2 Overlap and reply 2 ruling #3 Related, that both recommend ..." (about what the test fixtures give, which the diff does not show)
- a4: "`post with the overlap stated` named by two replies gives one bare line, and the single-re..." (says that a test passes or fails)
- a6: "A recommendation naming #5 (ruled Blocks) or #99 (not ruled) is still dropped silently, as..." (says that a test passes or fails)
- a7: "No `.md` text a judge wrote, such as the words after `because`, appears in the merged file..." (about test fixtures and files the diff does not show)
- a8: "Lint passes for the file: `make lint`...." (needs a tool or command run the reader does not get)
- k3: "In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b pa..." (names lines of a file the diff does not show)
- k4: "The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`,..." (says that a test passes or fails)
- k5: "Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-s..." (rule for the task's own run or its committer, which a reader of the change cannot check)

**c13**
- a1: "`uv run pytest tests/hooks/test_freshness_state.py -v` passes every unsafe-id test of Task..." (cites a saved record of the task's run (removed by the program))
- a2: "For each of the four unsafe test ids, a read followed by an Edit of an existing file exits..." (needs the edit check's unchanged code and a run)
- a3: "The marker case of each of the six scripts passes: the marker keeps its bytes and, inside ..." (says that a test passes or fails)
- a4: "For `a.b`, a normal id and a missing id the verdicts are the same as in `./artifacts/t1-re..." (cites a saved record of the task's run (removed by the program))
- a5: "`tests/hooks/test_auggie_first.py`, `tests/hooks/test_auggie_flag_clear_mcp_prefix.py`, `t..." (says that a test passes or fails)
- a7: "Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:90..." (start state of the task run, which the reader does not get)
- k1: "No change may make a guard refuse less. If one seems needed, stop and ask the coordinator...." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k3: "One class of verdict changes, and it is stated openly: after this plan a Read is never rec..." (needs the edit check's unchanged code)
- k8: "Never edit, disable, move or reinstall an installed hook, and never change a real settings..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k9: "Tests start hook scripts only with a temporary home folder and made-up input...." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k10: "No test is deleted, loosened or skipped. All new tests are written in Task 1, before any s..." (says that a test passes or fails)
- k11: "Every hook stays fail-open as today: it exits 0 on its own errors, and `freshness-pre-edit..." (needs hook code the diff does not show)
- k12: "On a host without `flock` the trim and the writer behave as today...." (needs code the diff does not show)
- k13: "What the lock promises: a trim never removes a line written under the lock. It does not pr..." (needs code the diff does not show)
- k14: "Written limits, to be repeated in the pull request text: the `litellm` entry in the settin..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k15: "While building, run only the test files a task names. `tests/cli/test_verify_sync_hooks.py..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k16: "After Task 5 and before the commit the worker runs the full suite once with `make test` an..." (cites a saved record of the task's run (removed by the program))
- k17: "The worker never merges and never rebases. If the branch is behind `origin/integration`, t..." (cites a saved record of the task's run (removed by the program))
- k18: "Handoff to the pull request: the text holds one outcome each for findings C-0698, C-0752, ..." (cites a saved record of the task's run (removed by the program))
- k19: "`.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings fold..." (rule for the task's own run or its committer, which a reader of the change cannot check)

**c14**
- a1: "`own_project_keys` no longer reads `Path(root).parent`; it returns the keys of the root, t..." (needs scope.py, which the diff does not show)
- a3: "The dependents `own_project_asks` (`relay.py` line 210), `expired_asks` (line 229) and `_s..." (needs a file or lines the diff does not show)
- a4: "`git diff --stat` shows only `src/superclaude/cli/asks/relay.py` changed for this task; `s..." (needs a tool or command run the reader does not get)
- a5: "`uv run pytest tests/engine/test_import_boundaries.py tests/sweep/test_relay_contract.py -..." (says that a test passes or fails)
- a6: "Start state: none, launch path unchanged: src/superclaude/cli/asks/relay.py:306..." (start state of the task run, which the reader does not get)
- k5: "Tests build their folder layouts under `tmp_path` and never touch the real worktree or hom..." (about tests the diff does not show)

**c15**
- a1: "The new test passes and fails on the unchanged file (no check exists), and the existing `m..." (says that a test passes or fails)
- a3: "The plugin twin of `remediate.py` is byte-equal to the source file...." (compares whole files, which the diff does not show)
- a4: "Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scri..." (start state of the task run, which the reader does not get)
- k3: "`./source.md` section "Revision 1" wins over the earlier sections of that file where they ..." (needs source.md, which the reader does not get)
- k4: "Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Any..." (cites a saved record of the task's run (removed by the program))
- k5: "Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `manage..." (says that a test passes or fails)
- k6: "Files outside the issue's allowed paths (the workflow skill folder and the three test file..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k7: "Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R..." (cites a saved record of the task's run (removed by the program))
- k8: "Open owner decisions that stay open and are not decided by any task: D-1 replace the stop ..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k9: "Full test runs: run `make test` once, alone, in the background, wait on that process with ..." (cites a saved record of the task's run (removed by the program))
- k10: "The recorded first-review runs named in `./source.md` section 7 call live models and are n..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k11: "Run every Python command with `uv run`...." (rule for the task's own run or its committer, which a reader of the change cannot check)

**c16**
- a2: "The exact-text assertions are updated: tests/worktree_cleanup/test_rules.py lines 121, 596..." (says that a test passes or fails)
- k3: "The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed..." (needs design files the reader does not get)
- k4: "--skip is a person-only flag, like --as: the coordinator route stays archive then retire -..." (names documents the diff does not show)
- k5: "Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cle..." (about guard tests the diff does not show)
- k6: "The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps ..." (says that a test passes or fails)
- k7: "The pull request body lists every design choice that is not an owner ruling under the word..." (about the pull request text, which the reader does not get)

**c17**
- a2: "Running the package reproducer ./artifacts/repro_merge.py from the repository root (uv run..." (cites a saved record of the task's run (removed by the program))
- a3: "The module docstring no longer says that a kept quote of an existing issue reaches the wor..." (a fact about the whole file, which the diff does not show)

**c18**
- a3: "The ordinary first-line bodies keep their results: `parse_codex_priority` still returns `"..." (says that a test passes or fails)
- a4: "The dependents `_codex_selection` (calls it at `src/superclaude/pr_submit/reviewers.py:354..." (says that a test passes or fails)
- a5: "`uv run ruff check src/superclaude/pr_submit/reviewers.py` and `uv run ruff format --check..." (needs a tool or command run the reader does not get)

**c19**
- a3: "Every existing class, rule, note and summary count in `tests/sweep/test_classify.py` is un..." (says that a test passes or fails)
- k1: "Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wak..." (needs source.md and files the diff does not show)
- k2: "Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same comm..." (needs the record of a live run)
- k4: "Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the cr..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k5: "Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a rest..." (needs code the diff does not show)
- k7: "Existing tests pin exact shapes that the new key and the new registration change. Besides ..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k8: "The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hook..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k9: "Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they st..." (rule for the task's own run or its committer, which a reader of the change cannot check)

**c20**
- a2: "A complete, valid reply of undeclared length is still read as `ok` (checked by the second ..." (says that a test passes or fails)
- a3: "The cut-off test fails before the change (reason `bad_reply`) and passes after, and the co..." (cites a saved record of the task's run (removed by the program))
- a4: "Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/..." (start state of the task run, which the reader does not get)
- k1: "Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coord..." (about the state of a trial the diff does not show)
- k2: "Never run the `arm`, `start`, `send` or `report` command of the script against the real tr..." (rule for the task's own run or its committer, which a reader of the change cannot check)
- k4: "Every fault gets a failing-first test: write the test, see it fail on the unchanged script..." (cites a saved record of the task's run (removed by the program))
- k5: "No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6...." (about other faults the diff does not show)
- k7: "The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_t..." (rule for the task's own run or its committer, which a reader of the change cannot check)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
