cc942cb2f0e5cab97b28fbb309bfc4e7309be621
Review one task for spec compliance.

Task brief: Task 1: Write the model-free regression `tests/cli/reflect/test_preview_matches_process.py` and record that it fails on the unfixed code. Create `tests/cli/reflect/test_preview_matches_process.py` following the section "Acceptance" of `./source.md` (the bullets about the fake process boundary, anti-vacuity guards, fixtures, preview arm, real arm, legacy route, no-credentials, unreadable and large tasklists, options line and route predicate). Adapt the working probe at `.dev/troubleshoot/bug-reflect-print-command-preview-shows-20261222012330/probe/test_probe_real_route.py` (it already fakes the process boundary as required, with the production `ClaudeProcess` in place). The module imports `superclaude.cli.pipeline.process as process_mod`, `superclaude.cli.reflect.runner as runner_mod`, `reflect_group` from `superclaude.cli.reflect.commands`, `resolve_config` from `superclaude.cli.reflect.config` and `StubTransport` from `superclaude.cli.swarm.transports.stub`, and uses the existing fixtures `temp_tasklist`, `patch_git`, `patch_runner_env` and `cli_runner` from `tests/cli/reflect/conftest.py`. The test docstring states that the real arm pins the stub transport launching one scorer, the behaviour issue 565 reports. The test code must not import `subprocess` in a way that patches the shared module, and it must not run any model: the stub transport and the fake `Popen` are the only channels. Then run the module once on the UNFIXED code (before any edit to `src/`) with `uv run pytest tests/cli/reflect/test_preview_matches_process.py -q -p no:cacheprovider` and keep the output.
Acceptance criteria (ids T1.AC1 to T1.AC5):
T1.AC1: `tests/cli/reflect/test_preview_matches_process.py` exists, is collected by pytest, and contains: the preview-arm test parametrized over depth `standard` and `deep`, reviewer counts 1, 2 and 3 and the flags `--print-command` and `--dry-run`; the real-arm comparison of scorer argv, scorer stdin and reviewer brief against the preview; the legacy-route test with a patched `runner.ClaudeProcess`; the no-credentials test with the default `openai_compat` transport; the unreadable-tasklist and 300 KB-tasklist tests; the options-line test; and the `_uses_ensemble_route()` truth table.
T1.AC2: Every test that installs the fake asserts `runner_mod.ClaudeProcess is runner_mod._ProductionClaudeProcess`, `process_mod.subprocess.Popen is FakePopen` and `subprocess.Popen is not FakePopen`; `FakePopen.wait()` sets `returncode = 0`; the real arm records the expected number of fake calls so a vacuous pass is impossible.
T1.AC3: The failing run on the unfixed code is saved to `./artifacts/t1-unfixed-fail.log`, whose first line is the command and which shows the preview-arm and real-arm tests FAILING because the preview prints `/sc:reflect --mode post` and no `[1/2] REVIEWERS` or `[2/2] SCORER` section (and the route-predicate test failing because `_uses_ensemble_route` does not exist yet); a log in which those tests pass or are not collected fails this task.
T1.AC4: No file under `src/` is changed by this task; `git status` lists only the new test file under `tests/cli/reflect/` as a source change.
T1.AC5: Before any edit is saved, `uv run --extra dev mypy src/superclaude/cli/reflect/runner.py tests/cli/reflect/test_promote_plumbing.py` is run and its output saved to `./artifacts/t1-mypy-baseline.log`: the first line is the command and the log ends with mypy's own result line (`Success: no issues found` or `Found N errors`); a spawn error fails this task.
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: cc942cb2f0e5cab97b28fbb309bfc4e7309be621
Diff against the start snapshot: Tracked files: no tracked file is changed by this task (`git status` shows no modified or deleted tracked file; nothing under `src/`, `docs/`, `Makefile` or `pyproject.toml` changed). Untracked files created by this task, absent from the start snapshot, so each is a full new file, to be read from disk (repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`): the new test module `tests/cli/reflect/test_preview_matches_process.py`; task-owned evidence in the package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024` (the base for `./artifacts/` tokens): `./artifacts/t1-unfixed-fail.log` and `./artifacts/t1-mypy-baseline.log`.
Delta diff from the previous reviewed tree (empty on the first review): the only change since the previous review is in the new test module (the two log files were regenerated by the same command with the same result line `30 failed, 2 passed`):
diff --git a/tests/cli/reflect/test_preview_matches_process.py b/tests/cli/reflect/test_preview_matches_process.py
index f861e790d..d0ccfed43 100644
--- a/tests/cli/reflect/test_preview_matches_process.py
+++ b/tests/cli/reflect/test_preview_matches_process.py
@@ -175,6 +175,12 @@ def _list_after(tokens: list[str], flag: str) -> list[str]:
     return tokens[tokens.index(flag) + 1].split(",")
 
 
+def _index_of(pattern: re.Pattern[str], path: str) -> int:
+    match = pattern.match(Path(path).name)
+    assert match is not None, path
+    return int(match.group(1))
+
+
 # ---------------------------------------------------------------- preview arm
 
 
@@ -275,10 +281,8 @@ def test_preview_equals_real_process_input(
         real_paths = _list_after(real_tokens, flag)
         shown_paths = _list_after(preview_tokens, flag)
         assert {Path(p).parent for p in real_paths + shown_paths} == {swarm_dir}
-        real_index = [int(REAL_NAME.match(Path(p).name).group(1)) for p in real_paths]
-        shown_index = [
-            int(PREVIEW_NAME.match(Path(p).name).group(1)) for p in shown_paths
-        ]
+        real_index = [_index_of(REAL_NAME, p) for p in real_paths]
+        shown_index = [_index_of(PREVIEW_NAME, p) for p in shown_paths]
         assert real_index == shown_index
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
