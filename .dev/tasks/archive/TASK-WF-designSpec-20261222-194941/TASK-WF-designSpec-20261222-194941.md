---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-194941
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Keep bulky evidence out of commits: capture, summaries, guard

Source: ./source.md
Goal: Full logs, retry prompts and transcripts are written to an ignored spool and backed up by the existing worktree archive, committed files hold only bounded summaries that point to the full copy, and a mechanical guard refuses bulky evidence at the commit planner, the pre-commit hook, the pull-request check and CI.

## Constraints

- Every edit to a skill, command or reference file is made under `src/superclaude/` first; where the repository tracks a byte-identical copy under `plugins/superclaude/` (for example `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`), the same bytes go there in the same task. Run `make sync-dev` and `make verify-sync` before a task is complete. Never stage a path under `.claude/`.
- No installed skill, command or reference names a `src/superclaude/` path; they call `superclaude evidence ...` only.
- The always-staged rule for `.dev/tasks/` is unchanged in wording and effect, and the existing `.gitignore` re-allow lines for logs under `.dev/tasks/` and the 1000 KB `check-added-large-files` setting stay as they are.
- The launch-level pre-push hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` is not changed.
- No git history rewrite, no new storage service, no network call from the new code. No secret value appears in any summary, spool file, test fixture or message; test tokens are built from parts at run time.
- Limits for each evidence kind come from the measurement of the first task, never from a guess; a derived limit that would refuse a verified legitimate file stops the rollout.
- Pure policy code uses only the Python standard library, because `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` runs under `uv run --no-project`.

## Phase 1: Calibrate evidence limits

## Task 1: Write the read-only limit measurement script

Add `scripts/measure_evidence_limits.py` and `tests/evidence/test_measure_limits.py`. The script reads the tracked files (git ls-files) in the `artifacts/` folder of every package in the finished and waiting package folders of `.dev/tasks/`, classifies each by exact basename into the kinds `review`, `repair`, `notes`, `brief`, `readme`, `saved-prompt`, `old-plan`, `prior-findings`, `plan-diff`, `retry-diff` and `unknown`, excludes raw-role files (names ending `.log`, starting `gate-`, matching `t*-lc*`, or holding pytest result lines with `::` followed by PASSED, FAILED, ERROR or SKIPPED), and prints per kind the sample count, median, 95th percentile and maximum of line and byte size. It derives a limit for each kind above that kind's maximum non-raw example, and stops with a non-zero exit and a message when a derived limit would refuse a verified legitimate file, when it is not below the median size of the excluded raw files for that kind, or when a kind has too few samples (it reports insufficient samples and invents no threshold). It writes nothing under the repository except the file named by an `--out` argument.

Covers: REQ-1591001

Acceptance criteria:
- `uv run python scripts/measure_evidence_limits.py --out ./artifacts/limits.md` prints and saves the per-kind table, and the table includes the unknown kind for a generic decision-file limit.
- Fixtures generated at test time show a 418-line `old-plan.md` and a 688-line `prior-findings.md` accepted, and a 70,000-line file under a prose heading refused as raw.
- A test shows the script exits non-zero and prints "insufficient samples" for a kind with fewer than the minimum samples.
- The script is read-only: a test confirms `git status --porcelain` is unchanged after a run with `--out` pointing outside the repository.

## Phase 2: Pure evidence policy

## Task 2: Add the pure policy module with the guard rules

Depends on: Task 1

Create `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (standard library only, no file or process access) and the byte-identical copy `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`. It exposes `decide(fact, limits)` and `decide_range(facts, limits)` returning Allow or Refuse(rule, measure, limit). Rules in order: E4 any path under `.dev/evidence/`; E2 saved prompt copies matching `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md` and `**/superseded-prompts/T*-prompt-*-*.md`, refused when longer than the template line count plus one line per slot plus a margin; E1 shape of every file added or changed under `<pkg>/artifacts/`, `retries/`, `superseded-prompts/` or `.dev/implement/<slug>/retries/`, whatever its extension, which must be a valid summary, a registry kind matched by exact basename under its own limit, or a small unknown file under the generic limit; E3 any `.dev/` file over a calibrated size; E5 range budget of distinct introduced blobs, in range mode only; exception X1 for `.dev/releases/**/artifacts/**/fixture-*.log`. A blob moved unchanged in a whole-package move and a deleted path are exempt; an old blob copied to a new evidence path is checked. Limits are read from one table at the top of the module, filled from the result of Task 1. A refusal line reads `EVIDENCE-<RULE>: <path> <measure> > <limit>; write raw output with 'superclaude evidence capture' and commit the summary` and never carries file content. A limit refuses only when the count is greater than the limit.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` is table-driven over every rule and the X1 exception, with unique rule ids and cases at the limit and one above it.
- A 5,241-line `review-input-T3-A2.md` and a `t3-lc1.md` of 2,000 pytest PASSED lines under a heading are refused; a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log` are allowed.
- A whole-package move of unchanged bytes is allowed and a copy of an old blob to a new evidence path is checked.
- The module imports only the standard library, checked by a test that parses its import statements.
- Both copies are byte-identical, checked by a test, and `make verify-sync` passes.

## Task 3: Add the summary header parser and consistency check

Depends on: Task 2

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its plugin copy) add `parse_summary_header(text)` returning a header mapping or a HeaderError. The header lines, in order after any caller-kept first lines, are `argv:`, `exit code:` (a number or `none`), `result:` (`pass`, `fail`, `error`, `interrupted` or `not-run`), `complete:` (`yes` or `no`), `summary:` (`kind=`, `kept=`, `of=`, `truncated=`) and `raw:` (`.dev/evidence/<owner>/<file> sha256=<64 hex> bytes=<n> lines=<n> redactions=<n|unknown>`). Consistency checks: `complete: no` never pairs with `result: pass`; `exit code: none` only with `result: not-run` or `interrupted`; counts are non-negative integers; the file ends with exactly one line feed; the summary holds no tab-free CR. Kept blocks open with `@@ raw <a>-<b> sha256=<hex>` using one-based inclusive line ranges.

Covers: REQ-1591002

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` gains cases: a summary whose header pairs `complete: no` with `result: pass` is refused, and a pytest run with exit code 5 is accepted only as `result: not-run`.
- A summary without a final line feed, with a malformed `raw:` hash, or with a range where `a` is greater than `b` is rejected with a named reason.
- The workflow launch-evidence shape (first line the launch result line, second line `argv:`) is accepted when those two lines precede the header, and the typed `result:` line never replaces the first launch line.
- Both module copies stay byte-identical and `make verify-sync` passes.

## Phase 3: Evidence capture command

## Task 4: Add the spool writer and the secret-pattern copy

Depends on: Task 3

Create `src/superclaude/cli/evidence/__init__.py`, `src/superclaude/cli/evidence/spool.py` and `src/superclaude/cli/evidence/secrets.py`. The spool writer creates `.dev/evidence/<owner-id>/<stem>-<UTC yyyymmddThhmmssZ>-<sha8>.<ext>` with exclusive creation, never overwrites, requires `<owner-id>` and `<stem>` to match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$` with no dot component and resolved containment under `.dev/evidence/`, refuses any symlink in the source, spool or summary path and any non-regular input, creates `.dev/evidence/.gitignore` holding `*` and refuses `spool-not-ignored` when `git check-ignore -q` does not match the target before the first raw byte, imports by rename through private staging (refusing a cross-filesystem move without deleting the source), sanitizes in staging and publishes the final record exclusively. `secrets.py` holds a copy of the token patterns of `scripts/worktree_cleanup.py` lines 2617 to 2635, replaces each match by `[redacted:<pattern-id>]`, counts replacements once over the full spool copy, records `redactions=unknown` when prior sanitation is not known, and computes the SHA-256 over the redacted bytes. The identity of a capture is owner, task start, attempt, kind and logical output; one writer per identity holds a lock file; the same identity and bytes reuse the first completed record, different bytes are a conflict.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_spool.py` covers bad names, dot components, symlinks in each position, a cross-filesystem move that leaves the source in place, a full disk giving an error and never a success, and exclusive creation.
- `tests/evidence/test_redaction.py` builds a token-shaped string from parts at run time, asserts it is absent from the spool copy, counts replacements once under double sanitation, and has a parity test asserting the pattern table equals the one in `scripts/worktree_cleanup.py`.
- A test shows the same identity with the same bytes reuses the first record and the same identity with different bytes stops with a conflict.
- A test shows a spool file without a summary is recovered as `result: interrupted` and `complete: no` with no invented exit code, and two conflicting orphans stop.

## Task 5: Add the per-kind summarizers

Depends on: Task 4

Create `src/superclaude/cli/evidence/summarize.py` with one registry mapping kind to summarizer for `pytest`, `lint`, `command`, `diff`, `prompt`, `review` and `transcript`, each producing the summary of Task 3 with byte-copied kept lines. pytest keeps the session header up to the collected line, the failures and errors sections, the short test summary section and the final result line; pytest exit code 5 is `not-run`; empty output is `error` unless the kind allows it. lint keeps diagnostics, the count line and the result line. command keeps the first lines, error lines with context and the last lines. diff keeps the whole diff within its cap, else the stat block and hunk headers. prompt keeps the start-sha first line and the template text verbatim and replaces each non-empty slot body by one line `<<slot elided: name=<slot> sha256=<hex> lines=<n> raw=<spool path>>>`. When a cap is reached the summary keeps the header, the outcome line and one line per failing id, drops traceback blocks first, then writes `failures-elided: <n> raw: <a>-<b>`, and when even the header and outcome cannot fit it writes a bounded error summary, never a shortened success. Caps come from the table of Task 2.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_summarize_pytest.py`, `test_summarize_lint.py`, `test_summarize_command.py`, `test_summarize_diff.py` and `test_summarize_prompt.py` generate fixtures at test time (for example a 10,000-line verbose pytest log with two failures) and assert the cap, verbatim `@@ raw` ranges, CR and final-line-feed handling, the result line, determinism, and that the header SHA-256 equals the spool bytes.
- A saved prompt with an elided diff slot keeps every template line outside the slots unchanged.
- A new kind is added by one function and one registry row with no change to any other module, shown by a test that registers a fake kind.

## Task 6: Add the evidence command group and register it

Depends on: Task 5

Create `src/superclaude/cli/evidence/cli.py` with the click group `evidence` and two verbs, and register it in `src/superclaude/cli/main.py` after the `estimate_group` registration with `main.add_command(evidence_group, name="evidence")`. `capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary, and exits with argv's exit code, or non-zero with `E-EVIDENCE-CAPTURE <why>` on a capture failure even when argv exited zero. `capture --kind <k> --from <file> --out <summary.md> --owner <id>` moves existing output into the spool and summarizes it, refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `file:line` citation in any brief, saved review, advice or notes file of the same owner. `check --staged` and `check --range <a>...<b>` call the pure policy and exit 0 allow, 1 refuse, 2 cannot decide. The command loads `vcs_evidence.py` by file path, looking first in the installed copy of the sc-git-protocol skill scripts under the user's home Claude folder, then in the project's synced copy of the same skill, then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists, never falling back to writing raw output.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_capture.py` shows `capture -- false` exits 1 and still writes the summary and the spool, a spool write failure writes no summary, and a nonzero exit follows a capture failure when argv exited zero.
- `tests/evidence/test_check.py` shows add-then-delete in a range is refused, a whole-package move of unchanged bytes is allowed, a force-added `.dev/evidence/` file is refused, an empty range and a 500-commit range are read, and a git failure gives exit 2.
- `uv run superclaude evidence --help` lists `capture` and `check`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:627

## Phase 4: Archive keeps the spool

## Task 7: Protect the spool in the worktree archive

Depends on: Task 4

In `scripts/worktree_cleanup.py` group every status-listed path under `.dev/evidence/<owner-id>/` into one `SaveUnit` per owner folder with `files=1` in the unit-building loop of `archive_worktree` (around lines 4296 to 4333), keep each member in the listed expansion so the untracked and ignored lists still hold every file, and make `split_for_limit` (around line 2966) treat a path beginning `.dev/evidence/` as a fixed, never-droppable unit. An explicit `--skip` or a disposable-name exclusion that matches a protected spool member makes the save fail with a message naming `.dev/evidence/`, instead of dropping it. Reword the comment at `SAVE_MAX_FILES` (line 77 to 79) and the overflow message (around line 4321) to say the spool is counted by owner folder and travels inside the archive, and make the archive log report spool files and bytes per owner. Extend `tests/worktree_cleanup/test_save_limit.py`.

Covers: REQ-1591002

Acceptance criteria:
- A test with 250 spool files under one owner folder shows one unit, never dropped, with the archive written and its members verified.
- A test shows a `--skip` that matches a spool member fails the save with a message naming `.dev/evidence/`.
- A test shows an overflow caused by files outside `.dev` still fails closed with the reworded message.
- Full evidence is archived and backed up by the existing archive and not dropped; a pending or failed backup blocks retire and never a valid summary commit, stated in the archive log text.

## Phase 5: pytest default verbosity

## Task 8: Remove default verbosity with its collection callers

In `pyproject.toml` remove `"-v"` from `addopts` (lines 107 to 111), keeping `--strict-markers` and `--tb=short`. In the same change update `scripts/ci_selection.py` (the `_collect` command at line 1140 and its docstring at line 1139) and `tests/ci_support/test_serial_guard.py` (the collection call near line 32) from `-qq` to `-q`, and the example comment near line 25 of `Makefile` to `--collect-only -q`, because those callers read node ids only because `-v` from `addopts` cancels one `-q`. Leave `.github/workflows/test.yml` pytest calls unchanged; they pass `-v` themselves.

Acceptance criteria:
- `tests/ci_support/test_selection_trials.py::test_the_real_collection_returns_one_id_per_line` and `tests/ci_support/test_serial_guard.py::test_collection_succeeds_without_the_worker_variable_and_lists_every_test` pass with `-v` gone from `addopts`.
- A quiet `uv run pytest` run still lists every failed test id in its short summary, shown by one test that runs a failing sample under a temporary config.
- `make test` passes in full and a grep of `scripts/`, `tests/`, `Makefile` and `.github/` finds no consumer of per-test result lines that this change breaks.

## Phase 6: Commit planner guard

## Task 9: Add the bulky-evidence check to the stage planner

Depends on: Task 3

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` import the policy beside `vcs_rules` and add a check over the assembled `commit_paths` in `plan_stage`, right after `commit_paths = sorted(set(kept) | extra)` (line 1312) and before the pathless list cap (line 1317). It is a new check, not an entry in `REFUSING_WHYS`, because the refusal filter at line 1305 only tests skipped paths. Byte source per mode: path and ledger modes commit with `commit --only`, so size and line count come from the work-tree file; the pathless commit uses the index, so size comes from the index blob. A hit returns `_empty_plan("refused", "bulky-evidence", detail, head, skipped_list)` with one refusal line per hit. In `plan_ledger` with `candidate=True` run the same check over the blobs of the candidate tree built by `_tree_with` (around line 1855). Add the new reason text beside `_REFUSAL_TEXT`, allow the git verbs needed (`cat-file -s`, `--batch-check`) in `vcs_rules.py` only if they are not already allowed, and copy the changed files byte-identically to `plugins/superclaude/skills/sc-git-protocol/scripts/`. The command stays read-only.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_stage_plan_bulky_evidence.py` is written first: in a temporary repository it stages a 400 KiB raw task log and a full retry prompt copy, both below 1000 KB, and runs the real `vcs stage-plan`; on the base commit it returns `ok` and the assertion fails, and after the change it returns `refused` with reason `bulky-evidence`; a compliant summary and an elided prompt return `ok`.
- Tests cover a file that grows after the first plan in pathless and `--only` modes, and a candidate-tree case.
- A pathless commit over the list cap that holds a bulky file reports `bulky-evidence`, not `too-many-paths`.
- A mechanical guard catches prohibited bulky evidence at the commit planner while `git add .dev/tasks` still stages the packages as before.
- `tests/vcs/test_stage_plan.py` and the other tests under `tests/vcs/` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:449

## Task 10: Make an uncited bulky-evidence refusal repairable

Depends on: Task 9

In `_retry_decision` of `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (around line 2349) treat a previous refusal with reason `bulky-evidence` like `hook-rewrite-evidence`: a retry is allowed without a product re-review when the product paths equal the accepted tree, and a refusal with reason `bulky-evidence-cited` (a cited path changed after it was cited) is never retried automatically. Update `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (the refusal rule near line 145 and the retry rule near line 152) and its plugin copy so the executor repairs an uncited path with `superclaude evidence capture --from` and a later flagged run retries, while a cited path stops with `E-COMMIT-REFUSED reason=bulky-evidence-cited` and the owner choices. Update the pinning tests named by the changed wording.

Acceptance criteria:
- `tests/vcs/` gains a test showing reconcile names `retry` after a `bulky-evidence` refusal once the file is replaced by a summary, and `stop-unsettled` after `bulky-evidence-cited`.
- The sidecar `refused` line grammar accepts both reasons without a regex change, shown by a parse test.
- `tests/skills/test_implement_commit_rules.py` and the commit-step wording tests pass with the updated text, and both copies of `commit-step.md` are byte-identical.

## Phase 7: Protocol wording for producers

## Task 11: Change the plan template and gate wording to summaries

Depends on: Task 6

Edit `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (lines 20 and 29) so launch evidence and other task-owned evidence is a Markdown summary written by `superclaude evidence capture`, with the example names ending `.md` and raw output never placed under `./artifacts/`, and edit `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` (lines 18 to 22) to match. Copy both files byte-identically to their `plugins/superclaude/skills/sc-workflow-protocol/refs/` copies. Update `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_launch_context.py` and `tests/skills/test_workflow_remediation.py` where they pin the old wording or example names.

Acceptance criteria:
- A generated plan's evidence acceptance criteria name a `.md` summary, shown by the updated wording tests.
- The launch-evidence first two lines rule (result line, then `argv:`) is unchanged in the template text.
- Both template copies are byte-identical and `make verify-sync` passes.

## Task 12: Change the implement protocol to capture evidence and check before citing

Depends on: Task 11

Edit `src/superclaude/skills/sc-implement-protocol/SKILL.md` (steps after Q1 and after Q6, lines 140 to 157) so the executor runs `superclaude evidence check` over every file the task wrote after Q1 and before the diff step, and after Q6 before the ledger line is written, repairing a refusal at once with `capture --from` so no `evidence=` or `notes@` token ever names a refused file, and runs Q6 test and lint commands through `superclaude evidence capture`. Edit `refs/managed-workspace.md` (lines 33 to 37) so evidence files in `artifacts/` are summaries and delegate raw output goes to `.dev/evidence/<owner-id>/` with only each delegate's report or contract kept in `artifacts/<name>/`, and `refs/ledger.md` (the example near line 259) to cite a summary `.md` line. Mirror every changed file byte-identically under `plugins/superclaude/skills/sc-implement-protocol/`. Update `tests/skills/test_task_workspace_lifecycle.py`, `tests/skills/test_implement_commit_rules.py` and `tests/skills/test_workflow_archive.py` where they pin the old wording.

Covers: REQ-1591002

Acceptance criteria:
- The new wording test shows the check points exist after Q1 and after Q6 and name `capture --from` as the repair.
- A new managed-run fixture test: Q6 writes a 5,000-line pytest log and the ledger complete line cites only the summary path; `capture --from` on that cited summary refuses `cited-evidence`; `vcs stage-plan` over the package returns `ok`.
- Committed summaries point to the full evidence through the `raw:` line and support progress.md citations, shown by a ledger citation resolving to the summary line equal to the raw line in its range.
- All mirror copies are byte-identical and `make verify-sync` passes.

## Task 13: Change retry and review prompt handling

Depends on: Task 12

Edit `src/superclaude/skills/sc-implement-protocol/refs/retry.md` so procedure step 0 writes `extras-<k>.md` through `capture` (kind `pytest` or `command`), procedure step 2 writes `attempt-<k>.md` through `capture` (kind `diff`) replacing the 256 KiB cut and keeping the spool copy readable by the adviser, adviser citations name the `.md` files, the executor checks the files before the adviser runs and before a re-review complete line, and line 26 notes the exception for `.dev/evidence/`. Edit `refs/qa.md` so the saved reviewer prompt keeps line one (start sha) and the template text and elides each non-empty slot body to one line, adds one sentence that an elision line is slot content for the final comparison, resends the spool copy only when its hash matches, its header shows zero redactions with verified original provenance, and otherwise builds a new template-exact prompt as the next unused `j`, and names the superseded copies `superseded-prompts/T<id>-prompt-<k>-<j>.md`. Mirror both under `plugins/superclaude/skills/sc-implement-protocol/refs/`. Update `tests/skills/test_implement_saved_prompt_rule.py`, `tests/skills/test_implement_retry_revert.py` and `tests/skills/test_task_workspace_lifecycle.py` where they pin the old wording.

Covers: REQ-1591002

Acceptance criteria:
- A test shows the retry wording names `extras-<k>.md` and `attempt-<k>.md` and keeps legacy `.log` and `.diff` names readable.
- A test shows a spool file created before the retry revert and before the Q0 snapshot survives both unchanged.
- The saved-prompt wording tests pass, including the plugin copy byte-identity, and an elided diff slot passes the final template comparison wording.
- `make verify-sync` passes.

## Phase 8: Guard wiring

## Task 14: Ignore the spool and add the pre-commit hook

Depends on: Task 6

Add one line `.dev/evidence/` with a comment line above it to `.gitignore` after line 92, leaving lines 85 to 92 unchanged. Add `scripts/precommit_dev_evidence_guard.sh`, modelled on `scripts/precommit_block_claude_mirrors.sh`, that runs `superclaude evidence check --staged` and prints its refusal lines, and register it in `.pre-commit-config.yaml` as a `repo: local` hook `dev-evidence-guard` with `language: script`, `pass_filenames: false` and `files: '^\.dev/'`, after the existing local mirror hook. Add `tests/evidence/test_gitignore_evidence.py` and a shell-hook test.

Covers: REQ-1591003

Acceptance criteria:
- `git check-ignore` matches `.dev/evidence/x/y.log` and does not match `.dev/tasks/pkg/artifacts/t1.log`; the test also pins the existing re-allow lines so a later removal fails.
- With the root `.gitignore` line removed in a fixture, the spool's own `.gitignore` still ignores the folder.
- The hook script refuses a staged raw log of 400 KiB under `.dev/tasks/` and allows a compliant summary, with exit code 1 and 0.
- A mechanical guard catches the bulky file at the pre-commit stage and `.dev/tasks/` stays always staged by `git add .dev/tasks`.
- Start state: none, launch path unchanged: .pre-commit-config.yaml:140

## Task 15: Add the pull-request range check and the CI job

Depends on: Task 6

Add an offline job `evidence-guard` to `.github/workflows/test.yml` for `pull_request` into `master`, `integration` and `staging` that checks out with `fetch-depth: 0`, installs the project, and runs `superclaude evidence check --range origin/${{ github.base_ref }}...HEAD` with no secrets and no archive credentials. Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 0 pre-PR checks near line 328) and its `plugins/superclaude/` copy so the pre-PR checks run `superclaude evidence check --range origin/integration...HEAD` before the first push and stop with `E-EVIDENCE-GUARD` and the refusal lines on a refusal. State in the skill text that the job protects a merge only when the repository owner makes it a required check. Update the pr-submit wording tests that pin the pre-PR check list.

Covers: REQ-1591003

Acceptance criteria:
- A workflow test parses `.github/workflows/test.yml` and shows the job exists, has `fetch-depth: 0`, and uses no `secrets.` reference.
- A wording test shows the pr-submit pre-PR text names the range check and the stop code, and both skill copies are byte-identical.
- The CI job passes on the current branch history, shown by running the same command locally and recording the exit code in `./artifacts/range-check.md` through `superclaude evidence capture`.
- A mechanical guard also runs in CI so the rule holds even when an agent forgets it.

## Phase 9: Other producers and closure

## Task 16: Route raw output of reflect, troubleshoot, review and post-release to the spool

Depends on: Task 6

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (verification log paths near lines 581 to 583) so `stdout_path` and `stderr_path` point into `.dev/evidence/<run folder basename>/` and `invocations.yaml` stays in the output folder; `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` (job log near line 210) and `refs/hypothesis-card-template.md` so the job log goes to the spool through `capture --from --kind command` and a card embeds the summary and the `raw:` pointer; `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (near line 180) so raw JSON and stderr go to the spool; `src/superclaude/skills/sc-post-release-protocol/SKILL.md` (near line 253) and its report template so the transcript goes to the spool and the report holds a transcript summary and pointer. Mirror every changed file under `plugins/superclaude/` where a copy is tracked, and update any test that pins the old wording.

Acceptance criteria:
- Wording tests for each edited skill show the raw output paths point into `.dev/evidence/` and the decision files stay where they were.
- Every tracked plugin copy is byte-identical to its source and `make verify-sync` passes.
- No edited skill names a `src/superclaude/` path, shown by `grep -rn 'src/superclaude' ` over the edited files returning only allowed maintainer text.

## Task 17: Close the producer inspection inventory

Depends on: Task 16

For each inventory row of the source (adversarial debate transcripts in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, brainstorm outputs in `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, eval design transcripts in `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the swarm event writer in `src/superclaude/cli/swarm/logging_.py` and `src/superclaude/cli/swarm/config.py`, the issue-folder copy in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the restart handoff text in `src/superclaude/core/WORKER-CONTRACT.md`, the pr-submit conflict evidence in `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md`, the eval run layout in `src/superclaude/cli/eval/artifact_layout.py`, and this plan's own brainstorm folder) read the cited lines, confirm whether the output is tracked and bulky and who reads it, and record the row as changed, already safe or excluded with the lines read in `./artifacts/producer-inventory.md`. Change a producer only where bulk and readers are both confirmed, using the capture command and the same mirror and pin rules as the earlier tasks.

Covers: REQ-1591001, REQ-1591004

Acceptance criteria:
- `./artifacts/producer-inventory.md` has one row per inventory item with the verdict and the file and line read, so the producers are identified by search and none stays unverified without a stated reason.
- Any producer changed here has its wording or code test updated and `make test`, `make lint` and `make verify-sync` pass.
- The implemented design follows the brainstorm: the file records which requirement section each earlier task delivered and names any requirement left out with a reason.
