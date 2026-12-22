22d26c5c26b2c8b732157042d03d81ed7257a6b2
Review one task for spec compliance.

Task brief: ## Task 6: Write the five-shape and plumbing end-to-end leak tests and record that version 4 publishes the file

Depends on: Task 5

Covers: REQ-1169001

Add to `tests/hooks/test_launch_level_pre_push.py` six tests `e2e_quoted_separator`, `e2e_ansi_c_quoting`, `e2e_process_substitution`, `e2e_intent_to_add`, `e2e_stdin_feeding` and `e2e_plumbing_commit_tree` (prefixed `test_` as the file's convention requires). Each uses `prepare_leak(shape)`, asserts the file entered a commit, pushes as the governed full-submit actor to its recorded branch, and expects exit 1, the code `L2-IGNORED` and the name `.env` in the output, with the remote refs unchanged afterwards. Run them against the unchanged version 4 hook and write `./artifacts/t6-v4-evidence.md` holding the pytest summary and failure lines showing that each test fails because the version 4 hook allowed the push (exit 0 and the remote ref moved), plus one line per shape stating that the object was published. Also confirm the existing xargs and parallel refusal of the guard stays pinned: `uv run pytest tests/hooks/test_launch_level_guard.py -q -k "test_git_grid_oracle and FORCEADD and not PUSHWORD"` passes unchanged. That selector picks the forced-add grid rows, including the stdin-feeder rows at lines 2404-2411 of that file (the case ids are built from class, number and level at lines 2570-2573, so the words xargs and parallel are not in any id); the evidence line records the passed count (240 on the day of writing) and the exit status.

Acceptance criteria:
- T6.AC1: The six tests exist and fail against the version 4 hook for the stated reason (the push succeeded), proved by `./artifacts/t6-v4-evidence.md`.
- T6.AC2: The tests name the criterion's five shapes (quoted separators, ANSI-C quoting, process substitution, intent-to-add, stdin feeding) and a plumbing case, and each asserts both the refusal code and that no remote ref moved.
- T6.AC3: The guard's forced-add grid, which holds the xargs refusal rows, passes without any edit to `tests/hooks/test_launch_level_guard.py` or to the guard, with a non-zero passed count and exit status 0 in the evidence; an empty selection (pytest exit 5) is a failure, not a pass.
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
Start sha: 22d26c5c26b2c8b732157042d03d81ed7257a6b2
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index cb172273c..dc24e9378 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1462,3 +1462,56 @@ def test_install_fake_git_replaces_only_the_seam_line(repo):
     assert changed == [(changed[0][0], "L2_GIT=/tmp/fake-git")]
     assert changed[0][0].startswith("L2_GIT=")
     assert repo.hook.stat().st_mode & 0o777 == 0o755
+
+
+# --- issue 1169: end-to-end leak tests (written before the version 5 stage) -----------
+def ignored(r, path):
+    line = (
+        f"{P} L2-IGNORED: a governed launch session may not push {path}, which the "
+        "ignore rules match and which a pushed commit adds; the whole push was "
+        "refused. A person reviews and pushes."
+    )
+    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
+    assert r.before == r.after
+
+
+def leak_push_is_refused(repo, shape):
+    commit = prepare_leak(repo, shape)
+    assert_in_commit(repo, commit, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    # The message shows whether the push published the commit (version 4 does).
+    assert r.rc == 1, (
+        f"push exit {r.rc}; remote feature ref: {repo.remote_ref('feature')}"
+    )
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") is None
+
+
+def test_e2e_quoted_separator(repo):
+    # `git add 'a;b' -f .env`: a quoted ';' hides the forced add from the guard.
+    leak_push_is_refused(repo, "quoted_separator")
+
+
+def test_e2e_ansi_c_quoting(repo):
+    # `git add $'\x2df' .env`: ANSI-C quoting spells -f without a literal -f.
+    leak_push_is_refused(repo, "ansi_c_quoting")
+
+
+def test_e2e_process_substitution(repo):
+    # `--pathspec-from-file=<(...) -f`: the path list is hidden in a substitution.
+    leak_push_is_refused(repo, "process_substitution")
+
+
+def test_e2e_intent_to_add(repo):
+    # `git apply -N` then `commit -a`: .env enters a commit with no forced add.
+    leak_push_is_refused(repo, "intent_to_add")
+
+
+def test_e2e_stdin_feeding(repo):
+    # `printf ... | xargs git add`: the -f arrives on stdin, not in the command text.
+    leak_push_is_refused(repo, "stdin_feeding")
+
+
+def test_e2e_plumbing_commit_tree(repo):
+    # update-index, write-tree, commit-tree and update-ref: no `git add` at all.
+    leak_push_is_refused(repo, "plumbing")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t6-v4-evidence.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t6-v4-evidence.md
new file mode 100644
index 000000000..c9e384c2f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t6-v4-evidence.md
@@ -0,0 +1,37 @@
+# Task 6 evidence: version 4 hook publishes the ignored file
+
+## e2e run against the unchanged version 4 hook
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/hooks/test_launch_level_pre_push.py -q -p no:cacheprovider -k "e2e_"`
+
+Summary: `====================== 6 failed, 278 deselected in 6.63s =======================`
+
+Failure lines:
+
+```
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_quoted_separator
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_ansi_c_quoting
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_process_substitution
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_intent_to_add
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_stdin_feeding
+FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_plumbing_commit_tree
+```
+
+Observed failing assertion in every one of the six (after the failure message was strengthened, re-run `-k "e2e_" --tb=line`): `AssertionError: push exit 0; remote feature ref: <40-hex commit id>`. The push exited 0, not 1, and the remote branch `feature` holds a commit, so the ref moved.
+
+## One line per shape: the object was published
+
+- quoted separator (`git add 'a;b' -f .env`): published, push exit 0, remote feature ref d3bb1f299729ace5cff214a69cfa31e41a370d70.
+- ANSI-C quoting (`git add $'\x2df' .env`): published, push exit 0, remote feature ref 4ebdddf72cf701cd16f53ce94add1d3e74c3bbb5.
+- process substitution (`--pathspec-from-file=<(...) -f`): published, push exit 0, remote feature ref edfb7bf6a7389d5f3eace878fa02b9c95a49b35e.
+- intent-to-add (`git apply -N`, then `git commit -a`): published, push exit 0, remote feature ref cf7d696f5c2930f0c543e7a6da7b885ff900813b.
+- stdin feeding (`printf ... | xargs git add`): published, push exit 0, remote feature ref 5538b96437f10f7e0782343fdd6341af2c0093e4.
+- plumbing (`update-index`, `write-tree`, `commit-tree`, `update-ref`): published, push exit 0, remote feature ref bfd49717c62f55389324a5dc87ee1c02f8bf1afd.
+
+## Guard pin: forced-add grid, unedited
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k "test_git_grid_oracle and FORCEADD and not PUSHWORD"`
+
+Summary: `===================== 240 passed, 4182 deselected in 6.14s =====================`
+
+Exit status: 0 (passed count 240, non-zero).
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
