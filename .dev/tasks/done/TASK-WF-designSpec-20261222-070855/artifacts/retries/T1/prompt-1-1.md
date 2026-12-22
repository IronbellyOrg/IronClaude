4c4c3fe2ab23678fdb979304640804aceb2164e4
Review one task for spec compliance.

Task brief: ## Task 1: Record the baseline of the affected test suites and the governed synthetic-object inventory

Run each suite once with `uv run pytest <file> -q` before any edit: `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_records.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_l2_install.py`, the `tests/cli` folder (run as `uv run pytest tests/cli -q`; see the Constraints on the install-hooks test file), `tests/identity/test_staging_parity.py` and `tests/skills/test_worker_contract.py`. Write `./artifacts/t1-baseline.md` holding, per entry, only the pytest summary line and any failure lines. Add an inventory table of every test that makes a governed actor push a synthetic or unresolvable object id or runs the hook from a directory that is not a git repository. Read these ranges for it: `tests/hooks/test_launch_level_pre_push_records.py` lines 149-161 and 208-248 (class `Hook`, line 53, runs the hook with `cwd=self.tmp`, not a repository, and uses the synthetic id `"a" * 40`; line 248 expects exit 0 for a governed push of `OTHER`), and `tests/hooks/test_launch_level_pre_push.py` lines 846-879, 1109-1200 and 1228-1293. For each inventory row give the test name, the expectation today, and the outcome it will have once the path stage exists (a refusal `L2-PATHS-UNKNOWN`, or unchanged).

Acceptance criteria:
- T1.AC1: `./artifacts/t1-baseline.md` exists with one summary line for each of the eight entries (seven files and the `tests/cli` folder) and no verbose log.
- T1.AC2: The inventory table names every governed test in the ranges above that pushes a synthetic object id, including the `OTHER` case at line 248 of `tests/hooks/test_launch_level_pre_push_records.py`, with the expected change of outcome.
- T1.AC3: Any failure present before the work starts is listed by test name so that it is not later mistaken for a regression; no source file is edited by this task.
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: 4c4c3fe2ab23678fdb979304640804aceb2164e4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t1-baseline.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t1-baseline.md
new file mode 100644
index 000000000..1177f0a9e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t1-baseline.md
@@ -0,0 +1,51 @@
+# T1 baseline (before any source edit)
+
+Taken 2026-12-22 on branch ironbelly/issue-1169 at HEAD 3fd543b2c627b33b2fa808d17a6a8bef717db955. Each entry ran once with `uv run pytest <entry> -q -p no:cacheprovider`. Only the pytest summary line and failure lines are kept.
+
+## Summary lines
+
+| Entry | Summary line |
+|---|---|
+| tests/hooks/test_launch_level_pre_push.py | 267 passed, 1 skipped in 290.71s (0:04:50) |
+| tests/hooks/test_launch_level_pre_push_records.py | 28 passed in 2.33s |
+| tests/hooks/test_launch_level_guard.py | 4422 passed in 440.65s (0:07:20) |
+| tests/hooks/test_launch_level_guard_l2_tokens.py | 139 passed in 3.58s |
+| tests/skills/test_issue_l2_install.py | 56 passed, 2 skipped in 10.98s |
+| tests/cli (folder) | first run: 5 failed, 2726 passed, 5 skipped, 5 warnings in 112.57s (0:01:52); after the environment fix below: 2731 passed, 5 skipped, 5 warnings in 108.85s (0:01:48) |
+| tests/identity/test_staging_parity.py | 51 passed in 8.99s |
+| tests/skills/test_worker_contract.py | 1562 passed in 5.27s |
+
+## Failures of the first tests/cli run (environment, fixed before the edits start)
+
+- tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+- tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+- tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero
+- tests/cli/test_verify_sync_hooks.py::test_V2_missing_claude_hook_detected
+- tests/cli/test_verify_sync_hooks.py::test_V7_regression_to_master
+
+Cause: the first two ran `python -m ruff`, and the checkout's virtual environment had no ruff (`No module named ruff`); the other three found the gitignored `.claude/` copies missing (`MISSING in .claude/skills/...`). Fix applied as the plan's Constraints allow: `uv sync --extra dev` and `make sync-dev`. The second tests/cli run is green (line above). No source file was edited, so no failure remains before the work starts.
+
+## Inventory of governed tests that meet the path stage (synthetic or unresolvable object ids, hook run outside a repository)
+
+The `Hook` class of `tests/hooks/test_launch_level_pre_push_records.py` (line 53) runs the hook with `cwd=self.tmp`, which is not a git repository. Its record `OTHER` (line 28) is `refs/heads/feature <A> refs/heads/feature <Z>` with `A = "a" * 40` (line 21) and `Z = "0" * 40`, so for a governed actor it is a new-ref push of a synthetic object that git cannot read: once the stage exists it refuses `L2-PATHS-UNKNOWN`. A governed push of `PROTECTED` (refs/heads/main) refuses `L2-PROTECTED` first and is unchanged. Unknown actors, ordinary actors and released sessions never reach the stage.
+
+| Test (file) | Expectation today | Outcome once the path stage exists |
+|---|---|---|
+| test_td1_actor_mapping, row GOVERNED (records, line 149; the `OTHER` assert at line 152) | governed push of `OTHER` exits 0, no output | refusal `L2-PATHS-UNKNOWN` (changes; Task 17) |
+| test_td1_actor_mapping, rows ORDINARY and RELEASED (records, line 149) | exit 0 | unchanged (no git call) |
+| test_td1_unknown_mapping (records, line 155) | unknown actor, `OTHER` exits 0 | unchanged (unknown actors keep today's behaviour) |
+| test_td4_final_line_without_newline (records, line 208; the `OTHER.rstrip` assert at line 215) | governed push of `OTHER` without final newline exits 0 | refusal `L2-PATHS-UNKNOWN` (changes; Task 17); the later `OTHER + last` malformed case still exits 2 (unchanged) |
+| test_option_named_remote_and_args_are_ignored, row (GOVERNED, OTHER) (records, line 244; the `OTHER` row at line 248) | exit 0, no output | refusal `L2-PATHS-UNKNOWN` (changes; Task 17) |
+| test_td2_malformed_record (records, line 178; both asserts, `OTHER + record` included) | exit 2 malformed | unchanged (malformed stream exits before any array is used) |
+| test_td5_hook_writes_no_file (records, line 230) | the listing of the temporary tree is unchanged after governed `OTHER` runs; exit codes are not asserted | unchanged (the stage runs read-only git and writes no file) |
+| test_governed_session_with_an_unusable_record_pushes_nothing (records, line 105) | `OTHER` refused `L2-OFF-BRANCH` | unchanged (earlier refusal) |
+| test_td3_ordinary_does_not_read_stdin (records, line 186) | exit 0, stdin never read | unchanged |
+| test_t18_invalid_data_file_or_selector, stat tests (pre_push, lines 846-879) | unknown actor: protected refused, `feature` allowed | unchanged (unknown actors) |
+| test_t19_t19a_malformed_stdin, T-19 `chunked` and `no_lf` cases (pre_push, lines 928-941) | governed, refused for `refs/heads/main` (protected) or malformed exit 2 | unchanged (earlier refusals) |
+| test_t23_hook_sha256_pinned_with_version_line (pre_push, line 1109) | pins read from the cli install-hooks test file | fails while the hook bytes differ from the pin (digest-pin test named in the Constraints; Task 14 re-pins) |
+| test_t24_no_bypass_hint_in_any_refusal (pre_push, line 1117) | governed refusals carry no bypass hint | unchanged; Task 9 extends it to the three new codes |
+| test_hook_placed_by_install_l2 (pre_push, line 1162) | the installed hook equals the source hook | unchanged after Task 10 moves the version constants together with the hook line |
+| test_fr101_bypass_reaches_remote_under_governed_actor (pre_push, line 1188; LEAKS at line 1174) | every bypass shape (`--no-verify`, hooksPath, send-pack) reaches the remote | unchanged (the hook is not run) |
+| test_l2_full_submit_pushes_its_recorded_branch and the other `test_l2_*` tests (pre_push, lines 1228-1293) | real commits in a real repository: `feature` and `alt` pushed, off-branch and protected refs refused | unchanged (real objects, no ignored file; the stage allows) |
+
+No other test of the eight entries pushes a synthetic or unresolvable object id as a governed actor or runs the hook outside a repository.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
