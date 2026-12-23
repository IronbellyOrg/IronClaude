---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecR1-20261223-002127
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Keep bulky evidence out of commits: capture, summaries, guard

Source: ./source.md
Goal: Full logs, retry prompts and transcripts are written to an ignored spool and backed up by the existing worktree archive, committed files hold only bounded summaries that point to the full copy, and a mechanical guard refuses bulky evidence at the commit planner, the pre-commit hook, the pull-request check and CI.

## Constraints

- Every edit to a skill, command or reference file is made under `src/superclaude/` first. A byte-identical copy under `plugins/superclaude/` exists only where git tracks one: today for the git, implement and workflow skills (for example `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`). The pull-request, reflect, troubleshoot, auggie-review and post-release skills have no tracked copy, so a task that names a mirror says "where one is tracked" and creates none. Run `make sync-dev` and `make verify-sync` before a task is complete. Never stage a path under `.claude/`.
- No installed skill, command or reference names a `src/superclaude/` path; they call `superclaude evidence ...` only.
- The always-staged rule for `.dev/tasks/` is unchanged in wording and effect, and the existing `.gitignore` re-allow lines for logs under `.dev/tasks/` and the 1000 KB `check-added-large-files` setting stay as they are.
- The launch-level pre-push hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` is not changed.
- No git history rewrite, no new storage service, no network call from the new code. No secret value appears in any summary, spool file, test fixture or message; test tokens are built from parts at run time.
- Limits for each evidence kind come from the measurement of the first task, never from a guess; each is the 99th percentile of the non-raw past files of its kind plus a 10 percent headroom, never the largest file; an output with too few samples is recorded as such and uses the generic limit of the unknown kind, and a legitimate past file above a limit is written through `superclaude evidence capture` and committed as a summary; a derived limit that would not refuse the raw fixtures, or that is not below the median size of the excluded raw files of its kind, stops the rollout and is reported to the owner.
- Pure policy code uses only the Python standard library, because `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` runs under `uv run --no-project`.
- New text added to this plan's edited files and to the plan itself has no numbered lines, no requirement id outside a `Covers:` line, no absolute path and no package-folder prefix (package-relative `./...` or repo-relative paths only).
- Rollout slices of the requirements and the tasks that deliver them (S0 to S6). At the end of each slice `make test`, `make lint` and `make verify-sync` pass. A slice becomes its own commit only when the person typed `--commit-tasks` for the run (the executor commits only then, at most 3 tasks per commit, so a slice of more than 3 tasks is committed in parts at task boundaries); otherwise the whole run ends in one commit after the last slice. No rule asks for one commit per task.

| Slice | Content | Tasks |
|---|---|---|
| S0 | calibrate limits | Task 1 |
| S1 | policy, parser, capture command | Tasks 2 to 6 |
| S2 | archive safety and backup handoff | Tasks 7 and 8 |
| S3 | pytest verbosity | Task 9 |
| S4 | producer wording for the workflow and implement protocols | Tasks 10 to 12 |
| S5 | guard wiring: stage planner, pre-commit hook, pull-request check, CI | Tasks 13 to 16 |
| S6 | other producers and the inventory closure | Tasks 17 and 18 |

## Phase 1: Calibrate evidence limits

## Task 1: Write the read-only limit measurement script

Add `scripts/measure_evidence_limits.py` and `tests/evidence/test_measure_limits.py`. The script reads the tracked files (git ls-files) in the `artifacts/` folder of every package in the finished and waiting package folders of `.dev/tasks/`, classifies each by exact basename into the kinds `review`, `repair`, `notes`, `brief`, `readme`, `saved-prompt`, `old-plan`, `prior-findings`, `plan-diff`, `retry-diff` and `unknown`, and prints per kind the sample count, median, 95th percentile, 99th percentile and maximum of line and byte size. A file is raw-role and excluded when its name ends `.log`, `.jsonl`, `.json`, `.tgz`, `.tar`, `.gz`, `.diff`, `.tsv`, `.zip` or `.html`, starts with `gate-`, `prompt-` or `review-input-`, matches `t*-lc*`, or holds pytest result lines (`::` followed by PASSED, FAILED, ERROR or SKIPPED). The tracked `.dev/` tree holds about 51,600 files with `.jsonl` files up to 46 MB and an archive file of 28 MB, so a raw-role rule that names only logs would derive useless limits.

The script derives every number the later tasks read, each as a number, or as `too few samples` where a kind has fewer than the minimum samples (the table records it and uses the generic limit of the unknown kind): a limit for each kind; the generic decision-file limit for the unknown kind; the summary cap of each summary kind (`pytest`, `lint`, `command`, `diff`, `prompt`, `review`, `transcript`) from the legitimate summary-shaped examples of the matching kind; the margin of the saved-prompt rule; the limit for any `.dev/` file (sample source: tracked `.dev/` files outside the package `artifacts/` folders, raw-role files excluded); and the commit-range budget (sample source: the bytes of distinct evidence blobs introduced per commit in the repository history). Each of these limits (the limit of each kind, the generic limit of the unknown kind, each summary cap, the limit for any `.dev/` file and the commit-range budget) is the 99th percentile of the non-raw past files of that kind plus a 10 percent headroom, never the largest file. A legitimate past file above a limit is not a stop: it is written through `superclaude evidence capture` and committed as a summary. The script stops with a non-zero exit and a message "report to the owner: <what and why>" when a derived limit would not refuse the raw fixtures (the 5,241-line saved prompt copy `review-input-T3-A2.md`, the 2,000-line `t3-lc1.md` and the 70,000-line file of pytest PASSED lines), or when it is not below the median size of the excluded raw files for that kind. The executor of this plan ends the run at either of those two stops and reports the table to the owner; no later task runs after it. It writes nothing under the repository except the file named by an `--out` argument.

Covers: REQ-1591001

Acceptance criteria:
- `uv run python scripts/measure_evidence_limits.py --out ./artifacts/limits.md` prints and saves the per-kind table; the table includes the unknown kind, every summary cap, the saved-prompt margin, the `.dev/` file limit and the commit-range budget, each as a number or as `too few samples`.
- Fixtures generated at test time show a 418-line `old-plan.md` and a 688-line `prior-findings.md` accepted, a 70,000-line file under a prose heading refused as raw, and a generated `.jsonl` file of 5 MB classified raw-role and left out of every derived limit.
- A test with generated samples whose generic limit would let a 5,241-line prompt copy through shows the script exits non-zero and prints "report to the owner".
- A test shows that for an output with fewer than the minimum samples the table records `too few samples`, uses the generic limit of the unknown kind, and the script exits 0 for that case alone; the script still prints "report to the owner" at every stop that remains.
- A test shows the 99th percentile rule: a generated sample set whose largest file is far above its 99th percentile gives a limit from the percentile plus the 10 percent headroom, not from the largest file.
- The script is read-only: a test confirms `git status --porcelain` is unchanged after a run with `--out` pointing outside the repository.

## Phase 2: Pure evidence policy

## Task 2: Add the pure policy module with the guard rules

Depends on: Task 1

Create `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (standard library only, no file or process access) and the byte-identical copy `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`. It exposes `decide(fact, limits)` and `decide_range(facts, limits)` returning Allow or Refuse(rule, measure, limit). Rules in order: E4 any path under `.dev/evidence/`; E2 saved prompt copies matching `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md` and `**/superseded-prompts/T*-prompt-*-*.md`, refused when longer than the template line count plus one line per slot plus the margin; E1 shape of every file added or changed under `<pkg>/artifacts/`, `retries/`, `superseded-prompts/` or `.dev/implement/<slug>/retries/`, whatever its extension, which must be a valid summary, a registry kind matched by exact basename under its own limit, or a small unknown file under the generic limit; E3 any `.dev/` file over the calibrated size; E5 range budget of distinct introduced blobs, in range mode only; exception X1 for `.dev/releases/**/artifacts/**/fixture-*.log`. A blob moved unchanged in a whole-package move and a deleted path are exempt; an old blob copied to a new evidence path is checked. Limits are read from one table at the top of the module, filled with every number Task 1 printed. The behavioural red test of the stage planner (a bulky file staged for commit is refused by `vcs stage-plan`) is written here as `tests/vcs/test_stage_plan_bulky_evidence.py`, its failure on the base commit is recorded in `./artifacts/`, and it carries a strict expected-failure mark so the default suite stays green until the guard is wired. A refusal line reads `EVIDENCE-<RULE>: <path> <measure> > <limit>; write raw output with 'superclaude evidence capture' and commit the summary` and never carries file content. A limit refuses only when the count is greater than the limit.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` is table-driven over every rule and the X1 exception, with unique rule ids and cases at the limit and one above it.
- A 5,241-line `review-input-T3-A2.md` and a `t3-lc1.md` of 2,000 pytest PASSED lines under a heading are refused; an `old-plan.md` and a `prior-findings.md`, each exactly as long as that kind's limit in the table of Task 1, and a 40-line `commit-refused-1.log` are allowed; the same two files one line longer are refused (a legitimate old file above its limit, such as a 688-line `prior-findings.md`, is written as a summary instead).
- A whole-package move of unchanged bytes is allowed and a copy of an old blob to a new evidence path is checked.
- `tests/vcs/test_stage_plan_bulky_evidence.py` exists after this task, its failure on the base commit is recorded in `./artifacts/`, and the default suite passes with the strict expected-failure mark in place.
- The module imports only the standard library, checked by a test that parses its import statements.
- Both copies are byte-identical, checked by a test, and `make verify-sync` passes.

## Task 3: Add the summary header parser and consistency check

Depends on: Task 2

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its plugin copy) add `parse_summary_header(text)` returning a header mapping or a HeaderError, and `raw_status(header, raw_present, raw_sha_matches)`. The header lines, in order after any caller-kept first lines, are `argv:`, `exit code:` (a number or `none`), `result:` (`pass`, `fail`, `error`, `interrupted` or `not-run`), `complete:` (`yes` or `no`), `summary:` (`kind=`, `kept=`, `of=`, `truncated=`) and `raw:` (`.dev/evidence/<owner>/<file> sha256=<64 hex> bytes=<n> lines=<n> redactions=<n|unknown>`). Consistency checks: `complete: no` never pairs with `result: pass`; `exit code: none` only with `result: not-run` or `interrupted`; counts are non-negative integers; the file ends with exactly one line feed. Carriage returns: the summarizer drops a CR before a line feed and writes any other lone CR as the two characters `\r`, so a summary that still holds a raw CR byte is rejected with a named reason. Kept blocks open with `@@ raw <a>-<b> sha256=<hex>` using one-based inclusive line ranges. `raw_status` returns `available` when the raw file exists and its hash matches, `mismatch` when it exists with another hash, and `unavailable` when the raw bytes are gone; it never returns a passing state for `unavailable`.

Covers: REQ-1591002

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` gains cases: a summary whose header pairs `complete: no` with `result: pass` is refused, and a pytest run with exit code 5 is accepted only as `result: not-run`.
- A summary without a final line feed, with a malformed `raw:` hash, with a raw CR byte, or with a range where `a` is greater than `b` is rejected with a named reason.
- `raw_status` returns `unavailable` for a missing raw file and `mismatch` for a changed one; a test shows neither is reported as a pass.
- The workflow launch-evidence shape (first line the launch result line, second line `argv:`) is accepted when those two lines precede the header, and the typed `result:` line never replaces the first launch line.
- Both module copies stay byte-identical and `make verify-sync` passes.

## Phase 3: Evidence capture command

## Task 4: Add the spool writer and the secret-pattern copy

Depends on: Task 3

Create `src/superclaude/cli/evidence/__init__.py`, `src/superclaude/cli/evidence/spool.py` and `src/superclaude/cli/evidence/secrets.py`. The spool writer creates `.dev/evidence/<owner-id>/<stem>-<UTC yyyymmddThhmmssZ>-<sha8>.<ext>` with exclusive creation, never overwrites, requires `<owner-id>` and `<stem>` to match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$` with no dot component and resolved containment under `.dev/evidence/`, refuses any symlink in the source, spool or summary path and any non-regular input, creates `.dev/evidence/.gitignore` holding `*` and refuses `spool-not-ignored` when `git check-ignore -q` does not match the target before the first raw byte, imports by rename through private staging (refusing a cross-filesystem move without deleting the source), sanitizes in staging and publishes the final record exclusively. The sanitized raw copy is made durable before any summary is written. `secrets.py` holds a copy of the token patterns of `scripts/worktree_cleanup.py` lines 2617 to 2635, replaces each match by `[redacted:<pattern-id>]`, counts replacements once over the full spool copy, records `redactions=unknown` when prior sanitation is not known, and computes the SHA-256 over the redacted bytes. The identity of a capture is owner, task start, attempt, kind and logical output; one writer per identity holds a lock file; the same identity, equal bytes and equal execution facts (argv, exit code and result) reuse the first completed record, and a difference in the bytes or in any of those facts stops with the code `E-EVIDENCE-CONFLICT`.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_spool.py` covers bad names, dot components, symlinks in each position, a cross-filesystem move that leaves the source in place, a full disk giving an error and never a success, and exclusive creation.
- `tests/evidence/test_redaction.py` builds a token-shaped string from parts at run time, asserts it is absent from the spool copy, counts replacements once under double sanitation, and has a parity test asserting the pattern table equals the one in `scripts/worktree_cleanup.py`.
- A test shows the same identity with the same bytes reuses the first record and the same identity with different bytes stops with `E-EVIDENCE-CONFLICT`, and so does the same bytes with a different exit code.
- Failure-injection tests in `tests/evidence/test_spool.py` stop the writer after staging and after the raw rename and show the raw copy is whole or absent and no summary exists yet.
- A test shows a spool file without a summary is recovered as `result: interrupted` and `complete: no` with no invented exit code, and two conflicting orphans stop with `E-EVIDENCE-CONFLICT`.

## Task 5: Add the per-kind summarizers

Depends on: Task 4

Create `src/superclaude/cli/evidence/summarize.py` with one registry mapping kind to summarizer for `pytest`, `lint`, `command`, `diff`, `prompt`, `review` and `transcript`, each producing the summary of Task 3 with byte-copied kept lines. Line rule: lines are copied byte for byte, except that a CR before a line feed is dropped and any other lone CR is written as the two characters `\r`; the file ends with exactly one line feed. pytest keeps the session header up to the collected line, the failures and errors sections, the short test summary section and the final result line; pytest exit code 5 is `not-run`; empty output is `error` unless the kind allows it. An exit code of zero never makes failing or unrecognized output, or an incomplete capture, `pass`, and incomplete or unknown diagnostics are never accepted as launch-success evidence. lint keeps diagnostics, the count line and the result line. command keeps the first lines, error lines with context and the last lines. diff keeps the whole diff within its cap, else the stat block and hunk headers. review keeps the review report (verdict and findings with `path:line`) whole within its cap. transcript keeps the first and last 30 lines, every line matching `error|fail|refused` in any case, and the result line. prompt keeps the start-sha first line, then the header block of Task 3 (the `argv:` to `raw:` lines, which is not template text), and the template text verbatim, and replaces each non-empty slot body by one line `<<slot elided: name=<slot> sha256=<hex> lines=<n> raw=<spool path>>>`. When a cap is reached the summary keeps the header, the outcome line and one line per failing id, drops traceback blocks first, then writes `failures-elided: <n> raw: <a>-<b>`, and when even the header and outcome cannot fit it writes a bounded error summary, never a shortened success. Caps come from the table of Task 2.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_summarize_pytest.py`, `test_summarize_lint.py`, `test_summarize_command.py`, `test_summarize_diff.py` and `test_summarize_prompt.py` generate fixtures at test time (for example a 10,000-line verbose pytest log with two failures) and assert the cap, verbatim `@@ raw` ranges, the result line, determinism, and that the header SHA-256 equals the spool bytes.
- A CRLF line has its CR dropped and a lone CR becomes the two characters `\r`, shown by one test case for each input; the summary ends with exactly one line feed.
- A saved prompt with an elided diff slot keeps every template line outside the slots unchanged.
- Tests over generated fixtures show an exit-zero run with failing output is not `pass`, unrecognized output is not `pass`, and an incomplete or interrupted diagnostic is rejected as launch-success evidence.
- `tests/evidence/test_summarize_review.py` and `tests/evidence/test_summarize_transcript.py` generate one fixture each: the review report stays whole within the cap with its verdict and every `path:line` finding, and the transcript summary keeps the first and last 30 lines, every `error`, `FAIL` or `refused` line and the result line.
- The summarizers stream their input: a generated 50 MB raw log is summarized with at most 64 MiB of memory, the measured peak is recorded in `./artifacts/`, and a runner that exceeds the bound stops the task with a report instead of loosening it.
- A new kind is added by one function and one registry row with no change to any other module, shown by a test that registers a fake kind.

## Task 6: Add the evidence command group and register it

Depends on: Task 5

Create `src/superclaude/cli/evidence/cli.py` with the click group `evidence` and two verbs, register it in `src/superclaude/cli/main.py` after the `estimate_group` registration with `main.add_command(evidence_group, name="evidence")`, and in the same task add `evidence` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (that test fails when a top-level command is added without it). `capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary to a temp file beside `--out` and swaps it in with `os.replace` only after the sanitized raw copy is durable, and exits with argv's exit code, or non-zero with `E-EVIDENCE-CAPTURE <why>` on a capture failure even when argv exited zero. `capture --kind <k> --from <file> --out <summary.md> --owner <id>` moves existing output into the spool and summarizes it, refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `file:line` citation in any brief, saved review, advice or notes file of the same owner. `--keep-first <n>` copies the first n existing lines of `--out` before the header (the launch shape of Task 3), and an unknown `--kind` exits 2. `check` takes `--staged` (the index against HEAD), `--range <a>...<b>` (every commit introduced by the range), `--files <path>...` (the work-tree bytes of files that are written but not staged) and the optional `--limits <file>` (a JSON object mapping a kind to `[max_lines, max_bytes]`; a file that is unreadable, names an unknown kind or holds a non-integer or negative value exits 2 with a named reason; a valid file overrides the default of each kind it names and no other). Every verb prints one line per problem. `check` exits 0 allow, 1 refuse, 2 cannot decide. The command loads `vcs_evidence.py` by file path, looking first in the installed copy of the sc-git-protocol skill scripts under the user's home Claude folder, then in the project's synced copy, found under the git top-level of the current directory (`git rev-parse --show-toplevel`), then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` under the same top-level as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists, never falling back to writing raw output.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_capture.py` shows `capture -- false` exits 1 and still writes the summary and the spool, a spool write failure writes no summary, and a nonzero exit follows a capture failure when argv exited zero; failure-injection cases stop the run before and after the `os.replace` swap and show `--out` holds either the old file or the whole new summary, never a partial one.
- `tests/evidence/test_capture.py` also has one case where `--keep-first 2` leaves the first two existing lines of `--out` ahead of the header, and one where an unknown `--kind` exits 2 and writes nothing.
- `tests/evidence/test_check.py` shows add-then-delete in a range is refused, a whole-package move of unchanged bytes is allowed, a force-added `.dev/evidence/` file is refused, an empty range and a 500-commit range are read, a git failure gives exit 2, an unstaged bulky file given with `--files` is refused, and a valid and an invalid `--limits` file behave as stated.
- The lookup tests run in a temporary repository with the home folder pointed at a temporary folder: sentinel copies in the installed, project and checkout places show the order, and with all three absent `check` exits non-zero with `E-EVIDENCE-POLICY-MISSING` and writes nothing.
- On generated fixtures, `check --staged` finishes in under 2 s on a 200-file index and `check --range` in under 15 s on 50 commits; the measured values are recorded in `./artifacts/`, and a runner too slow for either bound stops the task with a report instead of loosening the bound.
- `uv run superclaude evidence --help` lists `capture` and `check`, and `uv run pytest tests/cli/test_cli_registration.py` passes with `evidence` in the roster.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:627

## Phase 4: Archive keeps the spool

## Task 7: Protect the spool in the worktree archive

Depends on: Task 4

In `scripts/worktree_cleanup.py` group every status-listed path under `.dev/evidence/<owner-id>/` into one `SaveUnit` per owner folder with `files=1` in the unit-building loop of `archive_worktree` (around lines 4296 to 4333), keep each member in the listed expansion so the untracked and ignored lists still hold every file, and make `split_for_limit` (around line 2966) treat a path beginning `.dev/evidence/` as a fixed, never-droppable unit. An explicit `--skip` that matches a protected spool member makes the save fail with a message naming `.dev/evidence/`, instead of dropping it (the disposable-name exclusion `not_saved_name` matches only `.dev/issues/<n>/gate-*` names and cannot match a spool path). Reword the comment at `SAVE_MAX_FILES` (line 77 to 79) and the overflow message (around line 4321) to say the spool is counted by owner folder and travels inside the archive, and make the archive log report spool files and bytes per owner. Update the old save rule at line 17 of `src/superclaude/commands/worktrees.md` ("A save writes at most 200 files per package") to say the spool is counted by owner folder, and update `tests/commands/test_worktrees_command.py`, which reads that file. Extend `tests/worktree_cleanup/test_save_limit.py`.

Covers: REQ-1591002

Acceptance criteria:
- A test with 250 spool files under one owner folder shows one unit, never dropped, with the archive written and its members verified, and shows that `saved-paths.txt` of that archive lists every spool member with its original path; the task stops and reports if it does not.
- A test shows a `--skip` that matches a spool member fails the save with a message naming `.dev/evidence/`.
- A test shows an overflow caused by files outside `.dev` still fails closed with the reworded message.
- `tests/commands/test_worktrees_command.py` passes with the reworded line 17 of the command file.
- Full evidence is archived and backed up by the existing archive and not dropped; a pending or failed backup blocks retire and never a valid summary commit, stated in the archive log text.

## Task 8: Report the backup state in the worker handoff and the coordinator follow-up

Depends on: Task 7

In `src/superclaude/core/WORKER-CONTRACT.md` add to the worker's final handoff (the `worker_done` body, rule WC-14 and the steps after the last chain command) one line that reports the backup status of the worker's spool, one of `local-only`, `pending`, `failed` or `verified`, and its owner; and add to the coordinator handoff steps (the steps H1 to H6, step H5 around line 461 records `cleanup.claim` with `handoff-mark --set`) a step that records `cleanup.backup=<verified|pending|failed|local-only>` the same way, tells the person about a pending or failed archive, and clears the record only after the archive verifies. A pending or failed backup blocks retire and never a valid summary commit. Make `backup` an optional fifth key of the cleanup record in `src/superclaude/cli/issue_pipeline/handoff.py`: the key set at line 103, the validator at line 219, the constructor at line 382 and the writable-key list (lines 467 to 470 list `cleanup.claim`, `cleanup.reason`, `cleanup.by`, `cleanup.at`) accept both the four-key and the five-key shape, an absent `backup` means `pending`, and records already on disk with four keys still validate. A summary whose raw bytes are gone is read as `unavailable` through `raw_status` of Task 3, never as a pass. Update every test that pins the edited wording, found by searching `tests/` for the changed lines (for example `tests/skills/test_worker_contract.py`). The installed text names `superclaude evidence ...` only and no `src/superclaude/` path.

Covers: REQ-1591002

Acceptance criteria:
- A wording test shows the worker handoff names the four backup states and an owner, and the coordinator steps name recording, telling the person and clearing only after verification.
- `handoff-mark --set cleanup.backup=pending` is accepted and read back as `pending`, an old four-key record is still read and validated, and an unknown `cleanup.` key is still refused, shown by tests next to the existing allow-list test.
- `tests/skills/test_worker_contract.py` and the other tests that pin the edited lines pass.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:73

## Phase 5: pytest default verbosity

## Task 9: Remove default verbosity with its collection callers

In `pyproject.toml` remove `"-v"` from `addopts` (lines 107 to 111), keeping `--strict-markers` and `--tb=short`. In the same change update `scripts/ci_selection.py` (the `_collect` command at line 1140 and its docstring at line 1139) and `tests/ci_support/test_serial_guard.py` (the collection call near line 32) from `-qq` to `-q`, the example comment near line 25 of `Makefile` to `--collect-only -q`, and the matching example at line 89 of `docs/developer-guide/test-suite-and-ci.md`, because the code callers read node ids only because `-v` from `addopts` cancels one `-q`. `tests/ci_support/test_selection_check.py` (line 661) also passes `-qq` but reads the generated record, not printed lines, and stays unchanged. Leave `.github/workflows/test.yml` pytest calls unchanged; they pass `-v` themselves.

Acceptance criteria:
- `tests/ci_support/test_selection_trials.py::test_the_real_collection_returns_one_id_per_line` and `tests/ci_support/test_serial_guard.py::test_collection_succeeds_without_the_worker_variable_and_lists_every_test` pass with `-v` gone from `addopts`.
- A quiet `uv run pytest` run still lists every failed test id in its short summary, shown by one test that runs a failing sample under a temporary config.
- `make test` passes in full and a grep of `scripts/`, `tests/`, `Makefile`, `docs/` and `.github/` finds no consumer of per-test result lines that this change breaks.

## Phase 6: Protocol wording for producers

## Task 10: Change the plan template and gate wording to summaries

Depends on: Task 6

Edit `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (lines 20 and 29) so launch evidence and other task-owned evidence is a Markdown summary written by `superclaude evidence capture`, with the example names ending `.md` and raw output never placed under `./artifacts/`, and edit `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` (lines 18 to 22) to match. Copy both files byte-identically to their `plugins/superclaude/skills/sc-workflow-protocol/refs/` copies. Update `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_launch_context.py` and `tests/skills/test_workflow_remediation.py` where they pin the old wording or example names.

Acceptance criteria:
- A generated plan's evidence acceptance criteria name a `.md` summary, shown by the updated wording tests.
- The launch-evidence first two lines rule (result line, then `argv:`) is unchanged in the template text.
- Both template copies are byte-identical and `make verify-sync` passes.

## Task 11: Change the implement protocol to capture evidence and check before citing

Depends on: Task 10

Edit `src/superclaude/skills/sc-implement-protocol/SKILL.md` (steps after Q1 and after Q6, lines 140 to 157) so the executor runs `superclaude evidence check --files <every file the task wrote>` after Q1 and before the diff step (the executor stages nothing before Q7 and may not add files to the user index for the Q2 snapshot, so the `--files` input reads the work tree), and again after Q6 before the ledger line is written, repairing a refusal at once with `capture --from` so no `evidence=` or `notes@` token ever names a refused file, and runs Q6 test and lint commands through `superclaude evidence capture`. A cited summary whose raw bytes are gone is read as `unavailable`, never as a pass. Edit `refs/managed-workspace.md` (lines 33 to 37) so evidence files in `artifacts/` are summaries and delegate raw output goes to `.dev/evidence/<owner-id>/` with only each delegate's report or contract kept in `artifacts/<name>/`, and `refs/ledger.md` (the example near line 259) to cite a summary `.md` line. Mirror every changed file byte-identically under `plugins/superclaude/skills/sc-implement-protocol/`. Update `tests/skills/test_task_workspace_lifecycle.py`, `tests/skills/test_implement_commit_rules.py` and `tests/skills/test_workflow_archive.py` where they pin the old wording.

Covers: REQ-1591002

Acceptance criteria:
- The new wording test shows the check points exist after Q1 and after Q6, name `check --files` as the invocation and `capture --from` as the repair.
- A new managed-run fixture test: Q6 writes a 5,000-line pytest log and the ledger complete line cites only the summary path; `capture --from` on that cited summary refuses `cited-evidence`; `vcs stage-plan` over the package returns `ok`.
- Committed summaries point to the full evidence through the `raw:` line and support progress.md citations, shown by a ledger citation resolving to the summary line equal to the raw line in its range.
- All mirror copies are byte-identical and `make verify-sync` passes.

## Task 12: Change retry and review prompt handling

Depends on: Task 11

Edit `src/superclaude/skills/sc-implement-protocol/refs/retry.md` so procedure step 0 writes `extras-<k>.md` through `capture` (kind `pytest` or `command`), procedure step 2 writes `attempt-<k>.md` through `capture` (kind `diff`) replacing the 256 KiB cut and keeping the spool copy readable by the adviser, adviser citations name the `.md` files, the executor runs `check --files` on them before the adviser runs and before a re-review complete line, and line 26 notes the exception for `.dev/evidence/`. Edit `refs/qa.md` so the saved reviewer prompt keeps line one (start sha) and the template text and elides each non-empty slot body to one line, adds one sentence that an elision line is slot content for the final comparison and that the header block directly after the start-sha line (the `argv:` to `raw:` lines) is not compared with the template, resends the spool copy only when its hash matches, its header shows zero redactions with verified original provenance, and otherwise builds a new template-exact prompt as the next unused `j`, and names the superseded copies `superseded-prompts/T<id>-prompt-<k>-<j>.md`. Mirror both under `plugins/superclaude/skills/sc-implement-protocol/refs/`. Update `tests/skills/test_implement_saved_prompt_rule.py`, `tests/skills/test_implement_retry_revert.py` and `tests/skills/test_task_workspace_lifecycle.py` where they pin the old wording.

Covers: REQ-1591002

Acceptance criteria:
- A test shows the retry wording names `extras-<k>.md` and `attempt-<k>.md` and keeps legacy `.log` and `.diff` names readable.
- The managed-run fixture of Task 11 gains a retry step 2 that produces a 20,000-line attempt diff: the brief cites only `attempt-<k>.md`, `capture --from` refuses to move that cited summary, and `vcs stage-plan` over the package returns `ok`.
- A test shows a spool file created before the retry revert and before the Q0 snapshot survives both unchanged.
- The saved-prompt wording tests pass, including the plugin copy byte-identity, and an elided diff slot passes the final template comparison wording; a test defines its own comparator, which drops the start-sha line, the header block through `raw:` and the slots and compares the remaining lines with the reviewer template, runs it over a real `capture --kind prompt` output and passes with the header block present.
- `make verify-sync` passes.

## Phase 7: Commit planner guard

## Task 13: Add the bulky-evidence check to the stage planner

Depends on: Task 12

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` import the policy beside `vcs_rules` and add a check over the assembled `commit_paths` in `plan_stage`, right after `commit_paths = sorted(set(kept) | extra)` (line 1312) and before the pathless list cap (line 1317). It is a new check, not an entry in `REFUSING_WHYS`, because the refusal filter at line 1305 only tests skipped paths. Byte source per mode: path and ledger modes commit with `commit --only`, so size and line count come from the work-tree file; the pathless commit uses the index, so size comes from the index blob. A path of `commit_paths` that is absent or a directory is skipped by this check (other rules own it). A hit returns `_empty_plan("refused", "bulky-evidence", detail, head, skipped_list)` with one refusal line per hit, at most `LIST_CAP` lines. In `plan_ledger` with `candidate=True` run the same check over the blobs of the candidate tree built by `_tree_with` (around line 1855). Add the new reason text beside `_REFUSAL_TEXT`, and copy the changed files byte-identically to `plugins/superclaude/skills/sc-git-protocol/scripts/`. `vcs_rules.py` needs no change (`cat-file` already allows `-s` and `--batch-check`). The command stays read-only. Add one sentence naming the `bulky-evidence` reason to `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `src/superclaude/skills/sc-git-protocol/SKILL.md`, copy both byte-identically to their tracked mirrors under `plugins/superclaude/skills/sc-git-protocol/`, and update the wording tests that pin those files.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_stage_plan_bulky_evidence.py`, written in Task 2, loses its strict expected-failure mark in this task: in a temporary repository it stages a 400 KiB raw task log and a full retry prompt copy, both below 1000 KB, and runs the real `vcs stage-plan`; after the change it returns `refused` with reason `bulky-evidence` and the test passes without the mark; a compliant summary and an elided prompt return `ok`.
- Tests cover a file that grows after the first plan in pathless and `--only` modes, a candidate-tree case, a deleted path in `commit_paths` (skipped, no error) and more than `LIST_CAP` hits (detail capped at `LIST_CAP` lines).
- A pathless commit over the list cap that holds a bulky file reports `bulky-evidence`, not `too-many-paths`.
- A wording test shows both git skill files name the `bulky-evidence` reason and the mirrors are byte-identical.
- A mechanical guard catches prohibited bulky evidence at the commit planner while `git add .dev/tasks` still stages the packages as before.
- `tests/vcs/test_stage_plan.py` and the other tests under `tests/vcs/` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:449

## Task 14: Make an uncited bulky-evidence refusal repairable

Depends on: Task 13

In `_retry_decision` of `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (around line 2349) treat a previous refusal with reason `bulky-evidence` like `hook-rewrite-evidence`: a retry is allowed without a product re-review when the product paths equal the accepted tree, and a refusal with reason `bulky-evidence-cited` (a cited path changed after it was cited) is never retried automatically. The `HOOK_CLASSES` tuple is not touched. Update `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (the refusal rule near line 145 and the retry rule near line 152) and its plugin copy so the executor repairs an uncited path with `superclaude evidence capture --from` and a later flagged run retries, while a cited path stops with `E-COMMIT-REFUSED reason=bulky-evidence-cited` and the owner choices. Update the pinning tests named by the changed wording.

Acceptance criteria:
- `tests/vcs/` gains a test showing reconcile names `retry` after a `bulky-evidence` refusal once the file is replaced by a summary, and `stop-unsettled` after `bulky-evidence-cited`.
- The sidecar `refused` line grammar accepts both reasons without a regex change, shown by a parse test.
- `tests/skills/test_implement_commit_rules.py` and the commit-step wording tests pass with the updated text, and both copies of `commit-step.md` are byte-identical.

## Phase 8: Guard wiring

## Task 15: Ignore the spool and add the pre-commit hook

Depends on: Task 14

Add one line `.dev/evidence/` with a comment line above it to `.gitignore` after line 92, leaving lines 85 to 92 unchanged. Add `scripts/precommit_dev_evidence_guard.sh`, modelled on `scripts/precommit_block_claude_mirrors.sh`, that runs `superclaude evidence check --staged` and prints its refusal lines, and register it in `.pre-commit-config.yaml` as a `repo: local` hook `dev-evidence-guard` with `language: script`, `pass_filenames: false` and `files: '^\.dev/'`, after the existing local mirror hook. Add `tests/evidence/test_gitignore_evidence.py` and a shell-hook test.

Covers: REQ-1591003

Acceptance criteria:
- `git check-ignore` matches `.dev/evidence/x/y.log` and does not match `.dev/tasks/pkg/artifacts/t1.log`; the test also pins the existing re-allow lines so a later removal fails.
- With the root `.gitignore` line removed in a fixture, the spool's own `.gitignore` still ignores the folder.
- The hook script refuses a staged raw log of 400 KiB under `.dev/tasks/` and allows a compliant summary, with exit code 1 and 0.
- A mechanical guard catches the bulky file at the pre-commit stage and `.dev/tasks/` stays always staged by `git add .dev/tasks`.
- Start state: none, launch path unchanged: .pre-commit-config.yaml:140

## Task 16: Add the pull-request range check and the CI job

Depends on: Task 15

Add an offline job `evidence-guard` to `.github/workflows/test.yml` for `pull_request` into `master`, `integration` and `staging` that checks out with `fetch-depth: 0`, installs the project, and runs `superclaude evidence check --range origin/${{ github.base_ref }}...HEAD` with no secrets and no archive credentials. Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 0 pre-PR checks near line 328) so the pre-PR checks run `superclaude evidence check --range origin/integration...HEAD` before the first push and stop with `E-EVIDENCE-GUARD` and the refusal lines on a refusal; that skill has no tracked copy under `plugins/superclaude/` today, so no mirror is edited unless one is tracked when the task runs. State in the skill text that the job protects a merge only when the repository owner makes it a required check. When the range refuses a blob that an earlier commit of this branch introduced (history is never rewritten), the task records the refusal in `./artifacts/range-check.md` and stops for the owner. Update the pr-submit wording tests that pin the pre-PR check list.

Covers: REQ-1591003

Acceptance criteria:
- A workflow test parses `.github/workflows/test.yml` and shows the job exists, has `fetch-depth: 0`, and uses no `secrets.` reference.
- A wording test shows the pr-submit pre-PR text names the range check and the stop code; if a plugin copy of that skill is tracked, the two copies are byte-identical.
- The same range command run locally on this branch exits 0 or, if it refuses an earlier blob, the refusal and the owner stop are recorded; the exit code is recorded in `./artifacts/range-check.md` through `superclaude evidence capture`.
- A mechanical guard also runs in CI so the rule holds even when an agent forgets it.

## Phase 9: Other producers and closure

## Task 17: Route raw output of reflect, troubleshoot, review and post-release to the spool

Depends on: Task 16

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (verification log paths near lines 581 to 583) so `stdout_path` and `stderr_path` point into `.dev/evidence/<run folder basename>/` and `invocations.yaml` stays in the output folder; `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` (job log near line 210) and `refs/hypothesis-card-template.md` so the job log goes to the spool through `capture --from --kind command` and a card embeds the summary and the `raw:` pointer; `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (near line 180) so raw JSON and stderr go to the spool; `src/superclaude/skills/sc-post-release-protocol/SKILL.md` (near line 253) and its report template so the transcript goes to the spool and the report holds a transcript summary and pointer. None of these skills has a tracked copy under `plugins/superclaude/` today; mirror a changed file only where git lists a tracked copy when the task runs. Update any test that pins the old wording.

Acceptance criteria:
- Wording tests for each edited skill show the raw output paths point into `.dev/evidence/` and the decision files stay where they were.
- Every tracked plugin copy that exists is byte-identical to its source and `make verify-sync` passes.
- No edited skill names a `src/superclaude/` path, shown by `grep -rn 'src/superclaude' ` over the edited files returning only allowed maintainer text.

## Task 18: Close the producer inspection inventory

Depends on: Task 17

For each inventory row of the source (adversarial debate transcripts in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, brainstorm outputs in `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, eval design transcripts in `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the swarm event writer in `src/superclaude/cli/swarm/logging_.py` and `src/superclaude/cli/swarm/config.py`, the issue-folder copy in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the restart handoff text in `src/superclaude/core/WORKER-CONTRACT.md`, the pr-submit conflict evidence in `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md`, the eval run layout in `src/superclaude/cli/eval/artifact_layout.py`, and this plan's own brainstorm folder) read the cited lines, confirm whether the output is tracked and bulky and who reads it, and record the row as changed, already safe or excluded with the lines read in `./artifacts/producer-inventory.md`. Change a producer only where bulk and readers are both confirmed, using the capture command and the same mirror and pin rules as the earlier tasks. The run that executes this plan reads the installed protocol, which writes raw logs under this package's `artifacts/` folder, so this task also runs `superclaude evidence check --files` over every file under `./artifacts/`, converts each uncited file with `superclaude evidence capture --from` before the commit, lists each refusal for a cited file in the closing record and ends the run `partial` with that list, because a worker run has no owner to ask. It records the result in `./artifacts/range-check.md`, or states there that the pre-commit hook is not installed in this run. The `--range` check stays a separate check after the commit and is not proof that a pending conversion is done.

Covers: REQ-1591001, REQ-1591004

Acceptance criteria:
- `./artifacts/producer-inventory.md` has one row per inventory item with the verdict and the file and line read, so the producers are identified by search and none stays unverified without a stated reason.
- Any producer changed here has its wording or code test updated and `make test`, `make lint` and `make verify-sync` pass.
- `superclaude evidence check --files` over every file under `./artifacts/` exits 0 after the conversion, or the closing record lists each cited refusal and the run ends `partial`; `superclaude evidence check --range origin/integration...HEAD` is recorded after the commit as a separate result, not as proof of the conversion; or `./artifacts/range-check.md` states that the pre-commit hook is not installed in this run and lists each raw log left in place.
- The implemented design follows the brainstorm: the file records which requirement section each earlier task delivered and names any requirement left out with a reason.
