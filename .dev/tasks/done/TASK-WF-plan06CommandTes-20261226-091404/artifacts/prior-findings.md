review: 3 of 4

## In plain words

Background: this is the third review of the work plan for issue 1763, part 06 (the command tests of the evaluation harness really run, can fail, and clean up after themselves). The plan was repaired after three blocking findings.
What each answer does: No answer needed.
Risks: all three earlier blockers are closed. One weaker point remains: the closing check on new untracked files would accept a stray file made by the run itself, as long as it is listed and reported to the coordinator.

## Step 1: evidence block

BEFORE (baseline)

```text
< slug: TASK-WF-plan06CommandTes-20261226-075914
< - The machine is busy: while building, run only the test files a task names. `uv run pytest tests/cli/eval`, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync` run once, in Task 8. The one run of the whole test suite of the repository is done after this plan, before the commit, on a tree that holds commit 704c96b49.
< - `git status --porcelain` for the whole repository.
< - `./artifacts/t1-status-before.md` holds the output of `git status --porcelain` taken before the first edit.
< Replace the test by one parametrized test with five cases (ids `FAIL`, `ERRORED`, `TIMEOUT`, `XPASS`, `executor-raises`). It takes the fixtures `inject_executor`, `allowlisted_output_dir` and `monkeypatch`, and runs `eval run --suite eval_smoke --output-dir <a folder under allowlisted_output_dir> --parallel 1 --json` in process with `CliRunner().invoke` on ...
< Proof that the test can fail: change the argument of `sys.exit(RUN_INTERRUPTED_EXIT_CODE)` at the end of `eval_run` to `RUN_CLEAN_EXIT_CODE`, capture a run, undo the edit, capture a second run. Both runs take the whole file with `-v`, so the output names every test and shows that the tests after the interrupt test still ran.
< - `./artifacts/t3-red.md` holds the captured output, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -v` taken with the product line broken: `test_exit_code_3_interrupted_run` is FAILED on the exit code, `test_no_magic_exit_code_literals_in_eval_module` (the test after it in the file) has a result line, and pytest prints its normal last line with the counts ...
< - `./artifacts/t3-green.md` holds the captured output of the same command after the line is restored: `test_exit_code_3_interrupted_run`, `test_interrupt_executor_sends_nothing_without_the_harness_handler` and `test_no_magic_exit_code_literals_in_eval_module` are PASSED, and pytest prints its normal last line with the counts.
< Then run the full checks once and capture each. Make a new empty marker file inside the temporary HOME folder first. The commands: in the recorded form, `uv run pytest tests/cli/eval -q -rxs`; `find /tmp/eval-runs -maxdepth 1 -name 't04_11_*' -newer <the new marker file>` (the same rule as in Task 6 when it prints a name); `make lint`; `uv run ruff format --check src/ tests/`; `make sync-dev && make verify-sync`; ... `git diff --name-only`; `git status --porcelain`.
< Write `./artifacts/t8-files.md` by hand from the last two outputs and `./artifacts/t1-status-before.md`: the tracked files that changed, and every untracked entry that is in the status of the end and not in the status of the start, each with the folder it is under. Its limit is stated in the file: `git status --porcelain` shows an untracked folder as one line, so a new file inside a folder that was already untracked at the start is not seen by this comparison.
< - `./artifacts/t8-lint.md`, `./artifacts/t8-format.md` and `./artifacts/t8-sync.md` hold the summaries of `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`: each ends with exit code 0.
< - `./artifacts/t8-diff-names.md` holds the output of `git diff --name-only`: exactly the six files of the first constraint, and nothing under `src/` or `docs/`.
< - `./artifacts/t8-status-after.md` holds the output of `git status --porcelain` for the whole repository, and `./artifacts/t8-files.md` lists every untracked entry that is new since `./artifacts/t1-status-before.md`: each one is under this package's folder or under a review folder this run made in `.dev/reflect/`.
```

AFTER (candidate)

```text
> slug: TASK-WF-plan06CommandTes-20261226-090411
> - The machine is busy: while building, run only the test files a task names. `uv run pytest tests/cli/eval`, `make lint`, `uv run ruff format --check src/ tests/`, `make sync-dev` and `make verify-sync` (two captures, review finding B3) run once, in Task 8. The one run of the whole test suite of the repository is done after this plan, before the commit, on a tree that holds commit 704c96b49.
> - `git status --porcelain --untracked-files=all` for the whole repository, written by plain shell redirect (not the evidence command) to `./artifacts/t1-untracked.txt` (review finding B2).
> - `./artifacts/t1-untracked.txt` holds the output of `git status --porcelain --untracked-files=all` taken before the first edit (review finding B2).
> Replace the test by one parametrized test with five cases (ids `fail`, `errored`, `timeout`, `xpass`, `executor-raises`; the status values stay upper case; an id `[FAIL]` would make a green summary read as failed, review finding B1). It takes the fixtures `inject_executor`, `allowlisted_output_dir` and `monkeypatch`, and runs `eval run --suite eval_smoke --output-dir <a folder under allowlisted_output_dir> ...
> Proof that the test can fail: change the argument of `sys.exit(RUN_INTERRUPTED_EXIT_CODE)` at the end of `eval_run` to `RUN_CLEAN_EXIT_CODE`, capture a run, undo the edit, capture a second run. Both runs take the whole file with `-v -rfEp` and are captured with `--kind pytest` (review finding B1), so the output names every test and shows that the tests after the interrupt test still ran.
> - `./artifacts/t3-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -v -rfEp` taken with the product line broken: it holds the line `FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_3_interrupted_run`, the failing exit code assertion of that test, the line `PASSED tests/cli/eval/test_exit_codes.py::test_no_magic_exit_code_literals_in_eval_module` (the test after it in the file), and pytest's normal last line with the counts (the signal did not stop the run) (review finding B1).
> - `./artifacts/t3-green.md` holds the summary of the same command after the line is restored: exit code 0, `result: pass`, a `PASSED tests/cli/eval/test_exit_codes.py::<name>` line for each of `test_exit_code_3_interrupted_run`, `test_interrupt_executor_sends_nothing_without_the_harness_handler` and `test_no_magic_exit_code_literals_in_eval_module`, and pytest's normal last line with the counts (review finding B1).
> Then run the full checks once and capture each. ... `make lint`; `uv run ruff format --check src/ tests/`; `make sync-dev` and, only after it ends with exit code 0, `make verify-sync` (review finding B3); in the recorded form, `uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_no_mcp_skip.py -rs -q`; `grep -rn --include="*.py" "_t0410_missing" tests/cli/eval`; `git diff --name-only HEAD -- . ':(exclude).dev/tasks'` (capture kind `command`); and, by plain shell redirect, `git diff --name-only HEAD -- .dev/tasks` to `./artifacts/t8-tasks-diff.txt` and `git status --porcelain --untracked-files=all` to `./artifacts/t8-untracked.txt` (review finding B2).
> Write `./artifacts/t8-files.md` by hand: the tracked files that changed, and every new untracked line, found by `grep -vxFf` with the `grep '^?? '` lines of `t1-untracked.txt` as patterns and those of `t8-untracked.txt` as input (exit code 1 with no output means nothing is new). A new path that this run did not write (for example under `.dev/issues/` or `.dev/decisions/`) is listed with who wrote it and reported to the coordinator; it is never deleted or left out. The file states two limits: ...
> - `./artifacts/t8-lint.md`, `./artifacts/t8-format.md`, `./artifacts/t8-sync.md` and `./artifacts/t8-verify-sync.md` hold the summaries of `make lint`, `uv run ruff format --check src/ tests/`, `make sync-dev` and `make verify-sync` (review finding B3): each ends with exit code 0.
> - `./artifacts/t8-diff-names.md` holds the output of `git diff --name-only HEAD -- . ':(exclude).dev/tasks'`: exactly the six files of the first constraint, and nothing under `src/` or `docs/`. Every path in `./artifacts/t8-tasks-diff.txt` is under this package or an archived earlier plan of this part (`.dev/tasks/archive/TASK-WF-plan06CommandTes-*`); an empty file is accepted (review finding B2).
> - `./artifacts/t8-files.md` lists every new untracked line: each one is under this package's folder or a review folder this run made in `.dev/reflect/`, or is listed with who wrote it and reported to the coordinator (review finding B2).
```

## Prior blocking findings

- **B1 (the interrupt test's evidence could not show the test names): resolved.** The deciding text is "Both runs take the whole file with `-v -rfEp` and are captured with `--kind pytest`", the two criteria that ask for `FAILED ...::<name>` and `PASSED ...::<name>` lines, and the lower-case case ids. The summary tool keeps those short summary lines (`src/superclaude/cli/evidence/summarize.py:263-267`). Its failure pattern matches `FAIL` only in upper case (`summarize.py:101`), so a green run can read `result: pass`.
- **B2 (holes in the "only allowed files changed" check): resolved.** The tracked check is now `git diff --name-only HEAD -- . ':(exclude).dev/tasks'`, with `.dev/tasks` listed separately. The untracked check uses `--untracked-files=all` at start and end. Both named holes are closed. F1 is a separate, weaker point in the new wording.
- **B3 (two sync commands could not be one capture): resolved.** The deciding text is "`make sync-dev` and, only after it ends with exit code 0, `make verify-sync`", with two separate files, `t8-sync.md` and `t8-verify-sync.md`.

## Findings

**F1. Medium, origin=changed.**
- Text: the last criterion of Task 8, "each one is under this package's folder or a review folder this run made in `.dev/reflect/`, or is listed with who wrote it and reported to the coordinator".
- Consequence: the criterion drops the limit "that this run did not write", which the task body has. Read alone, it is met even when the run itself leaves a stray new file elsewhere (for example under `tests/cli/eval/`), if that file is listed and reported.
- Why not blocking: the task body limits the exception to paths the run did not write, no plan step creates such a stray file, and the file would be reported, not passed silently. A wrong outcome needs two further assumptions: the run makes a stray file, and the criterion is read without the body.
- Fix: "... or, for a path this run did not write, is listed with who wrote it and reported to the coordinator".

**F2. Note, origin=unchanged.**
- Text: the Constraints line "`--owner TASK-WF-plan06CommandTes-20261226-075914`". It depends on the changed line `slug: TASK-WF-plan06CommandTes-20261226-090411`.
- Consequence: the raw copies of the evidence go into a folder named after the archived plan. `--owner` only names that folder (`src/superclaude/cli/evidence/cli.py:301`, `spool.py:132`), so no check changes.
- Fix: use `...-090411`.

**F3. Note, origin=unchanged.**
- Text: "Before the first edit, record the state of today, each with the evidence command:". It depends on the changed first bullet, which says "plain shell redirect (not the evidence command)".
- Consequence: wording only, because the bullet is explicit.
- Fix: add "unless a line says otherwise".

## Follow-up candidates

- F1 (Medium): add "for a path this run did not write" to the last criterion of Task 8.

## Covered

- **Read:** the whole diff file `/tmp/sc-1763p06b-rev1.diff`, the whole candidate, the prior report, `source.md`, `summarize.py`, `cli.py` lines 90-169, `tests/cli/eval/test_exit_codes.py`, and a search for `owner` in the evidence tool.
- **Not done:** nothing was run, the two sha256 values were not checked, the baseline file was not opened (its lines come from the diff), and the earlier Notes N1 to N5 were not rechecked.
- **Delivery:** I tried to send this report to `team-lead` with the message tool. The launch-level guard hook blocked it, and I did not work around it, so this final message is the only copy.

verdict: PASS
scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","anchor":"or is listed with who wrote it and reported to the coordinator (review finding B2)","refs":[],"claim":"The last Task 8 criterion, read alone, is met even when the run itself leaves a new untracked file outside the allowed folders, as long as it is listed and reported."}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","anchor":"--owner TASK-WF-plan06CommandTes-20261226-075914 -- <command>","refs":[],"claim":"The raw evidence copies go into a folder named after the archived plan, with no effect on any check."}
{"id":"F3","severity":"MINOR","blocking":false,"category":"contradiction","anchor":"Before the first edit, record the state of today, each with the evidence command:","refs":[],"claim":"The lead sentence says every record uses the evidence command while its first bullet says plain shell redirect, a wording fault only."}
{"prior":"B1","status":"resolved"}
{"prior":"B2","status":"resolved"}
{"prior":"B3","status":"resolved"}
```
