c6618f8d8febe9f69e35dd0f4ce6f33b88280e76
Review one task for spec compliance.

Task brief: ## Task 19: Write the final report of the work

Depends on: Task 18

Write `./artifacts/t19-report.md`, the report that step 7 of the source's implementation sequence asks for, in three parts and with a fourth part for the pull request. Part one, probe results: copy the table of `./artifacts/t4-probe-decisions.md` and the pytest summary line of the probe module. Part two, the acceptance statement, written in plain words as these five bullets: Protected: in a worktree whose claim reports the version 5 hook as owned, a governed push that newly adds a file the ignore rules match is refused, however the file was staged or committed; ignored files already in the remote branch stay allowed; file contents are not scanned. Partly protected: the first push of a new branch is checked only against the clone's own remote-tracking refs, which a session can forge; closing that needs the first owner choice. Protected, with a cost: weakened tracked ignore rules refuse; a negation or a newly tracked ignored file merged in from integration refuses once per branch and a person pushes that merge; rules removed from personal or global exclude files are not protected. Not protected: ordinary and unknown actors, worktrees with an old, foreign or missing hook, and pushes that skip hooks stay outside this protection until the rollout step is done and the follow-ups land. Not protected: this is not server enforcement and does not cover API or MCP writes; when the hook cannot inspect a push it refuses, and that does not close every route for publishing a secret. Part three, the five owner choices at their defaults: new-ref route (the first push is checked against remote-tracking refs, residual named), unknown actors (unchanged), stale-hook replacement (manual rollout step with the printed `rm` command), a `.gitignore` negation for issue logs (none), and residual sentences (accepted as written in the source). Part four, the text for the pull request body: a summary of the change, the five bullets above and the artifact paths, ready for the `/sc:pr-submit` step; the issue line of that body is chosen by the submit step, not here.

Acceptance criteria:
- T19.AC1: `./artifacts/t19-report.md` exists and holds the four parts, with the probe table copied from `./artifacts/t4-probe-decisions.md` and the final pytest summary lines of `./artifacts/t18-final-suites.md`.
- T19.AC2: The acceptance statement holds exactly the five bullets above, in plain words, and part three names all five owner choices with their default.
- T19.AC3: The task writes only that artifact; nothing is committed or pushed and no issue, label or pull request is touched.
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
Start sha: c6618f8d8febe9f69e35dd0f4ce6f33b88280e76
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t19-report.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t19-report.md
new file mode 100644
index 000000000..79e77f90c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t19-report.md
@@ -0,0 +1,63 @@
+# Task 19: the final report of the work (issue 1169)
+
+## In plain words
+
+Background: the launch guard used to refuse a forced add of an ignored file by reading the shape of the `git add` command, and that missed quoted separators, ANSI-C quoting, process substitution, intent-to-add, stdin feeding and plumbing commands. The pre-push hook (now version 5) checks the paths the pushed commits carry against the ignore rules instead.
+What each answer does: no answer is needed to ship this; the five owner choices are built at their defaults (part three), and a non-default is a separate change.
+Risks: protection applies only where the claim reports the version 5 hook as owned; the residuals are listed in the acceptance statement and below the owner choices.
+
+## Part 1: probe results
+
+Source: `./artifacts/t4-probe-decisions.md` (host git 2.47.3, bash 5.2.37). Pytest summary line of the probe module after the corrections: `20 passed in 1.40s` (final run, `./artifacts/t18-final-suites.md`).
+
+| # | Probe | First run | Fallback every later task followed |
+|---|---|---|---|
+| 1 | git path and discovery | pass | none |
+| 3 | parent-directory patterns | pass | none |
+| 4 | process substitution, mapfile, wait | pass | none |
+| 5 | combined diff filter A | pass | none |
+| 6 | log -z empty records | pass | none |
+| 7 | check-ignore exit codes | pass | none |
+| 8 | diff -U0 shape | pass | none |
+| 9 | untracked rules listing | pass | none |
+| 10 | lower precedence cannot unignore | pass | none |
+| 11 | grafts and replace | FAIL | `GIT_NO_REPLACE_OBJECTS=1` does not disable `info/grafts`: the hook refuses `L2-PATHS-UNKNOWN` (why `history grafts present`) when `<git-common-dir>/info/grafts` exists |
+| 12 | glob magic with literal pathspecs | FAIL | the runner carries no `--literal-pathspecs`; only the allowance `ls-tree` passes it; rule files of a tip are listed with `diff --raw` against the empty tree |
+| 13 | lazy fetch variable | pass | none |
+| 14 | SECONDS import | pass | none (the stage's `SECONDS=0` is required in practice) |
+| 15 | symlink, submodule, colon names | FAIL (2 of 3 parts) | `check-ignore` rejects `--literal-pathspecs`, so candidates are fed as `./<path>` with one `./` stripped; a path inside a submodule is judged as an ordinary path (only the gitlink is listed); a path below a symlink exits 128 and refuses `L2-PATHS-UNKNOWN` |
+| 16 | apply -N of an ignored file | pass | none |
+| 17 | ls-tree exact entry | pass | none |
+| 18 | cat-file batch-check missing | pass | none |
+
+Probe 2 (the version 4 hook publishes a force-added file) is carried by Task 6: all six end-to-end tests failed against the version 4 hook because the push exited 0 and the remote branch gained a commit (`./artifacts/t6-v4-evidence.md`).
+
+Two findings after the probes, fixed in the hook: a `color.ui=always` setting could hide the rule-change diff markers (`--no-color` added), and `log.showRoot=false` or `diff.ignoreSubmodules=all` in the person's git config hid a root-commit or gitlink add (both failed open on the old runner; the runner now pins `log.showRoot=true` and `diff.ignoreSubmodules=none`).
+
+## Part 2: the acceptance statement
+
+- Protected: in a worktree whose claim reports the version 5 hook as owned, a governed push that newly adds a file the ignore rules match is refused, however the file was staged or committed; ignored files already in the remote branch stay allowed; file contents are not scanned.
+- Partly protected: the first push of a new branch is checked only against the clone's own remote-tracking refs, which a session can forge; closing that needs the first owner choice.
+- Protected, with a cost: weakened tracked ignore rules refuse; a negation or a newly tracked ignored file merged in from integration refuses once per branch and a person pushes that merge; rules removed from personal or global exclude files are not protected.
+- Not protected: ordinary and unknown actors, worktrees with an old, foreign or missing hook, and pushes that skip hooks stay outside this protection until the rollout step is done and the follow-ups land.
+- Not protected: this is not server enforcement and does not cover API or MCP writes; when the hook cannot inspect a push it refuses, and that does not close every route for publishing a secret.
+
+## Part 3: the five owner choices at their defaults
+
+1. New-ref route: the first push of a branch is checked against remote-tracking refs; the forged-ref residual is named above.
+2. Unknown actors: unchanged (they run no path check; the unknown-boundary test documents it).
+3. Stale hook replacement: a manual rollout step with the printed `rm` command; the claim never replaces a hook.
+4. A `.gitignore` negation for issue logs: none (a new issue evidence log under the `*.log` rule refuses until a person decides).
+5. Residual sentences: accepted as written in the source.
+
+Named residuals found while building, for the coordinator: an untracked `sub/.gitignore` that lists its own name is skipped by the untracked-rule listing although git still reads it, and a rule file that is on disk but absent from every pushed tip, or a line in the clone's `info/exclude`, is read by `check-ignore` without being checked; a `submodule.<name>.ignore=all` entry in the repository's own config was not tested; an old test guide `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md` still mentions hook version 3.
+
+## Part 4: text for the pull request body
+
+Summary: the launch-level pre-push hook is bumped from version 4 to version 5. For a governed push it runs one new read-only path stage (`l2_paths`): it checks that the object ids exist, that the ignore rules on disk equal the rules in the pushed tips, that the push does not weaken the rules, and that no pushed commit newly adds a path the ignore rules match; any failure refuses the whole push with `L2-IGNORED`, `L2-IGNORE-RULES` or `L2-PATHS-UNKNOWN`. The runner clears the git environment, never uses the network and writes no file. Tests cover the five staging shapes of the issue plus a plumbing commit, history and merge cases, rule-trust cases, runner and byte-safety cases, rollout and publication contract.
+
+Acceptance statement and owner choices: as in parts two and three above.
+
+Evidence: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/` (baseline, probe decisions, version 4 evidence, final suites).
+
+The issue line of the pull request body is chosen by the submit step, not here.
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
