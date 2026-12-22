8d499ceb9888024f872e9b8568cbe73fffd7708e
Review one task for spec compliance.

Task brief: Task 6: Update the release test `docs/testing/release/G03-review-reflect.md` for the new preview output. Depends on: Task 3. In `docs/testing/release/G03-review-reflect.md` update the `reflect run ... --dry-run --base HEAD` step (line 129) and its expected result (lines 133 to 135), which currently say the first printed line starts with `claude ` and the second starts `/sc:reflect --mode post --diff HEAD --tasklist `. After Task 3 the printed preview starts with the line `Tier 2 ensemble route (preview only: nothing is launched and no output directory is created)`, then the `depth=... transport=... reviewers=...` line, then the `[1/2] REVIEWERS` section with the reviewer brief and the `[2/2] SCORER` section; adjust the command's line selection (the existing `cut -c1-70`) so that the documented output stays short, and rewrite the expected result to describe what the command now prints, keeping the last sentence that `ls -A` shows `.git`, `TASK.md` and `app.txt` only because a dry run launches nothing and writes nothing. Run the step's commands in a scratch directory (`mktemp -d`) to capture the real output, with `<repository root>/.venv/bin` first on `PATH` so that `superclaude` is this checkout's copy and not another installed one.
Acceptance criteria (ids T6.AC1 to T6.AC4):
T6.AC1: The documented expected result matches the output of running the updated step 129 in a scratch directory, saved to `./artifacts/t6-g03-dryrun.log` (first line: the exact command run; second line: the output of `command -v superclaude`, which must be `<repository root>/.venv/bin/superclaude`), whose first printed preview line starts with `Tier 2 ensemble route`, including `dry-run exit=0` and an `ls -A` listing of `.git`, `TASK.md` and `app.txt` only.
T6.AC2: `uv run pytest tests/skills/test_release_testing_step_files.py -q -p no:cacheprovider` passes (it pins only G03 Step 6, so the edit must not touch that step).
T6.AC3: The repository test command named in the Makefile (`make test`) passes, or every failure that remains is shown to fail identically on a clean copy of `origin/integration`.
T6.AC4: Only `docs/testing/release/G03-review-reflect.md` is changed by this task.
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: 8d499ceb9888024f872e9b8568cbe73fffd7708e
Diff against the start snapshot: `git diff 8d499ceb9888024f872e9b8568cbe73fffd7708e -- docs/testing/release/G03-review-reflect.md` (the only tracked file changed by this task; repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`):
diff --git a/docs/testing/release/G03-review-reflect.md b/docs/testing/release/G03-review-reflect.md
index bc965e2ad..05b329084 100644
--- a/docs/testing/release/G03-review-reflect.md
+++ b/docs/testing/release/G03-review-reflect.md
@@ -115,7 +115,7 @@ A target with fewer than 50 non-whitespace bytes stops at preflight with `imm4.t
 
 #### cli: reflect
 
-`--help` of every runnable leaf, then two read-only runs. The `run` leaf is called only with `--dry-run`, which prints the composed command and writes nothing.
+`--help` of every runnable leaf, then two read-only runs. The `run` leaf is called only with `--dry-run`, which prints the plan of the route that would run and writes nothing.
 
 **Do:**
 
@@ -126,13 +126,13 @@ for c in "" contract-status run; do superclaude reflect $c --help >/dev/null; ec
 mkdir "$T/repo" && cd "$T/repo" && git init -q . && printf 'hello\n' > app.txt && git add app.txt
 git -c user.name=rt -c user.email=rt@example.invalid commit -q -m base
 printf -- '---\nid: TASK-RT\nstatus: Doing\n---\n\n# Task: say hello\n\n- [x] Write app.txt\n' > TASK.md
-env -u ANTHROPIC_MODEL superclaude reflect run "$T/repo/TASK.md" --dry-run --base HEAD | cut -c1-70; echo "dry-run exit=${PIPESTATUS[0]}"
+env -u ANTHROPIC_MODEL superclaude reflect run "$T/repo/TASK.md" --dry-run --base HEAD | sed -n '1,2p' | cut -c1-70; echo "dry-run exit=${PIPESTATUS[0]}"
 ls -A
 ```
 
 **Expected result:** three `help exit=0` lines, `state: missing` and `override_present: False` with `contract-status exit=0`, then two printed lines and `dry-run exit=0`.
 
-The first printed line starts with `claude ` and carries the model flag; the second starts `/sc:reflect --mode post --diff HEAD --tasklist `. The last `ls -A` shows `.git`, `TASK.md` and `app.txt` only: no `reflect` folder, because a dry run launches nothing and writes nothing.
+The first printed line starts `Tier 2 ensemble route (preview only` and the second starts `depth=standard transport=openai_compat reviewers=3 fallback=on`. They are the first two lines of the full preview, which goes on with the `[1/2] REVIEWERS` section (the reviewer brief) and the `[2/2] SCORER` section (the scorer `argv:` and `stdin:` lines); `sed -n '1,2p'` keeps the output short. The last `ls -A` shows `.git`, `TASK.md` and `app.txt` only: no `reflect` folder, because a dry run launches nothing and writes nothing.
 
 **Result:** (the runner fills this in)
Untracked files created by this task, to be read from disk (package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024`, the base for `./artifacts/` tokens): `./artifacts/t6-g03-dryrun.log`, `./artifacts/t6-release-steps.log` (90 passed), `./artifacts/t6-make-test.log` (the full `make test`, second run: 44433 passed, 91 skipped, 8 xfailed, `make-test-rc=0`) and `./artifacts/t6-make-test-first-run.log` (the first run: 18 failed, 11 errors, all environment causes: an unsynced `.claude/` mirror and scripts at mode 700 where git records 755; fixed with `make sync-dev` and `chmod 755`). Do not run `make test` yourself (it takes 50 minutes); run only focused tests.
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
