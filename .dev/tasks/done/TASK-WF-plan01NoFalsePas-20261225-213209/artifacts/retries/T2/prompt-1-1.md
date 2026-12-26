3184546099770d5278da910c17d66709a6fb906b
Review one task for spec compliance.

Task brief: 
## Task 2: Make `tests/cli/eval/test_no_pty_exclusion.py` parse `result.stdout`, not `result.output`

Source item 7. The test in `tests/cli/eval/test_no_pty_exclusion.py` that runs `eval run ... --no-pty --max-disk-mb 0 --json` with `_run_one_spec` replaced by a function that raises, then calls `json.loads(result.output)`. With the locked click version (8.5.1, `uv.lock`), `result.output` holds standard output and standard error mixed. Today the warning of `eval run` is not printed under `--json`, so the mix is clean JSON. Task 4 prints the warning on stderr under `--json` too; the mixed text then no longer parses. Change that one call to `json.loads(result.stdout)`. The failure message of the exit-code assertion just above it may keep `result.output`. Change nothing else in the file.

Acceptance criteria:
- In `tests/cli/eval/test_no_pty_exclusion.py` the JSON of the run is parsed from `result.stdout`; `git diff` of the file shows only that call changed.
- `./artifacts/t2-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: the same tests pass as before.

AC ids (in source order):
T2.AC1: In `tests/cli/eval/test_no_pty_exclusion.py` the JSON of the run is parsed from `result.stdout`; `git diff` of the file shows only that call changed.
T2.AC2: `./artifacts/t2-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: the same tests pass as before.

Global constraints: 
## Constraints

- Owner answer on how a not-run evaluation is reported, given in chat to the coordinator on 2026-12-25 at 20:41 UTC and relayed by the coordinator (message msg_ffa639bb0bef). The question put to the owner was: until the evaluation tool can really run evaluations, should `superclaude eval run` report each evaluation as skipped or as errored. The owner's own words, verbatim: "eval tool reports as skipped". So the shipped value of `_NOT_RUN` is the SKIPPED one. The ERRORED value is never shipped; it appears only as the second value in the test `test_not_run_status_is_one_switch`.
- Only these files change: `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/conftest.py`, `tests/cli/eval/test_eval_run.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `docs/eval/runtime.md`, `docs/eval/validation-commands.md`. Evidence goes under `./artifacts/`.
- Issue 924 also plans edits to `src/superclaude/cli/eval/commands.py`. The changes there stay small: one constant, one value read once, one branch in `run_one`, the warning condition, and the comments and docstrings that describe them.
- Not changed: the rule in `src/superclaude/cli/eval/runner.py` that an empty list of checks is PASS; `src/superclaude/cli/eval/coverage.py`; `src/superclaude/cli/eval/models.py`; the summary schema; `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`. No new field is added to any JSON output. The class `_NullLifecycleExecutor`, the function `_resolve_executor_factory` and its tag `produces_null_executor` stay.
- Not built: a real executor; connecting the checks of a suite file; `--no-mcp`.
- No real evaluation run and no model call. A run without an executor starts no model and is allowed.
- Texts outside the allowed files that describe the warning (`docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, the files of `src/superclaude/skills/sc-cli-eval-protocol/`) are not changed here; the pull request names them as a follow-up.
- The pull request text is written at the pull request step, not by a task: one line for audit finding C-0379 (fixed, with the commit), the `summary.json` saved by Task 5, "Refs" with sub-issue 1828 and with issue 1763, and no closing word.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run twice: before the first edit as the baseline (Task 1, R2:M4) and in Task 5 before the commit.
- Use `uv` for every Python command.
- (R2:M3) Scheduling: this part may be built beside parts 2, 3, 4 and 7 of issue 1763, must not be built beside parts 5 and 6 (they need it), and merges first.

Start sha: 3184546099770d5278da910c17d66709a6fb906b
Diff against the start snapshot: 
diff --git a/tests/cli/eval/test_no_pty_exclusion.py b/tests/cli/eval/test_no_pty_exclusion.py
index 63fd6ae62..675817706 100644
--- a/tests/cli/eval/test_no_pty_exclusion.py
+++ b/tests/cli/eval/test_no_pty_exclusion.py
@@ -364,7 +364,7 @@ def test_eval_run_no_pty_skips_real_suite_end_to_end(
     # eval is in the SKIPPED bucket with the --no-pty trigger.
     import json
 
-    payload = json.loads(result.output)
+    payload = json.loads(result.stdout)
     assert payload["totals"]["skipped"] == len(payload["evals"])
     assert payload["totals"]["passed"] == 0
     assert payload["totals"]["failed"] == 0

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t2-no-pty.log ---
## uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q (after the Task 2 change; the baseline t0-baseline.log shows the whole folder passing before)
..............                                                           [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
14 passed, 1 warning in 1.07s
rc=0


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
