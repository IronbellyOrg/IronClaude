35c5d2722256e76578449c311599d17605c1c006
Review one task for spec compliance.

Task brief: ## Task 17: Update the governed synthetic-object tests to the new stage

Depends on: Task 12

Using the inventory of `./artifacts/t1-baseline.md`, edit `tests/hooks/test_launch_level_pre_push_records.py` (class `Hook`, line 53, runs the hook with `cwd=self.tmp`, not a repository, and the synthetic id `A = "a" * 40`; lines 149-161 and 208-248) and any inventory row in `tests/hooks/test_launch_level_pre_push.py` (lines 846-879, 1109-1200, 1228-1293) whose governed push of a non-protected ref used to exit 0 and now meets the path stage. For each such test either build real commits (a real repository for the `Hook` class) or assert the explicit new outcome `L2-PATHS-UNKNOWN` with its why, and add a code comment stating the reason for the changed expectation. Do not relax any earlier refusal: `L2-MALFORMED`, `L2-PROTECTED`, `L2-OFF-BRANCH` and `L2-UNKNOWN` expectations stay as they are. `test_td5_hook_writes_no_file` (line 230) and the unknown-actor tests keep passing unchanged.

Acceptance criteria:
- T17.AC1: `uv run pytest tests/hooks/test_launch_level_pre_push_records.py tests/hooks/test_launch_level_pre_push.py -q` is green; every edited expectation has a comment giving its reason and the inventory row it came from.
- T17.AC2: A diff of the two test files shows no weakened assertion on `L2-MALFORMED`, `L2-PROTECTED`, `L2-OFF-BRANCH` or `L2-UNKNOWN`.
- T17.AC3: The `OTHER` governed case at line 248 of the records file now asserts a defined outcome (a refusal with the git-failed why, or an allow with real commits) and is no longer an unexplained exit 0.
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
Start sha: 35c5d2722256e76578449c311599d17605c1c006
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push_records.py b/tests/hooks/test_launch_level_pre_push_records.py
index 8f57b394e..2b2394de3 100644
--- a/tests/hooks/test_launch_level_pre_push_records.py
+++ b/tests/hooks/test_launch_level_pre_push_records.py
@@ -83,15 +83,63 @@ class Hook:
     def actor(self, line):
         self.out.write_bytes(line.encode())
 
-    def run(self, records, args=("origin", "https://example.invalid/r.git")):
+    def run(self, records, args=("origin", "https://example.invalid/r.git"), cwd=None):
         return subprocess.run(
             [str(self.path), *args],
             input=records.encode(),
             capture_output=True,
-            cwd=self.tmp,
+            cwd=cwd or self.tmp,
             timeout=20,
         )
 
+    def real_other(self):
+        """Issue 1169: a real repository with one commit of a plain file, built once.
+
+        Returns (records, repo): a push record that creates refs/heads/feature at that
+        commit, and the directory to run the hook from. A governed push now runs the
+        path stage, which lists the pushed paths with git, so the synthetic id A (and a
+        directory that is not a repository) is refused L2-PATHS-UNKNOWN.
+        """
+        repo = self.tmp / "repo"
+        if not repo.exists():
+            env = {
+                "HOME": str(self.tmp / "build-home"),
+                "PATH": os.environ["PATH"],
+                "GIT_CONFIG_GLOBAL": "/dev/null",
+                "GIT_CONFIG_SYSTEM": "/dev/null",
+                "GIT_CONFIG_NOSYSTEM": "1",
+                "GIT_AUTHOR_NAME": "t",
+                "GIT_AUTHOR_EMAIL": "t@example.invalid",
+                "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z",
+                "GIT_COMMITTER_NAME": "t",
+                "GIT_COMMITTER_EMAIL": "t@example.invalid",
+                "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z",
+            }
+            (self.tmp / "build-home").mkdir()
+            repo.mkdir()
+            (repo / "a.txt").write_text("a\n")
+            for cmd in (
+                ["init", "-q", "--template="],
+                ["add", "a.txt"],
+                ["commit", "-q", "-m", "x"],
+            ):
+                subprocess.run(
+                    ["/usr/bin/git", *cmd],
+                    cwd=repo,
+                    env=env,
+                    check=True,
+                    capture_output=True,
+                )
+        oid = subprocess.run(
+            ["/usr/bin/git", "rev-parse", "HEAD"],
+            cwd=repo,
+            env={"PATH": os.environ["PATH"], "GIT_CONFIG_GLOBAL": "/dev/null"},
+            check=True,
+            capture_output=True,
+            text=True,
+        ).stdout.strip()
+        return f"refs/heads/feature {oid} refs/heads/feature {Z}\n", repo
+
 
 @pytest.fixture
 def hook(tmp_path):
@@ -149,7 +197,11 @@ def test_td1_real_identify_bytes_are_ordinary(tmp_path):
 def test_td1_actor_mapping(hook, line, expected):
     hook.actor(line)
     assert outcome(hook.run(PROTECTED)) == expected
-    assert outcome(hook.run(OTHER)) == (0, "", "")
+    # Issue 1169 (t1-baseline.md, test_td1_actor_mapping row GOVERNED): a governed push now
+    # runs the path stage, which refuses the synthetic id A with L2-PATHS-UNKNOWN. The push of
+    # a real commit to a non-protected ref is still allowed for every actor.
+    records, repo = hook.real_other()
+    assert outcome(hook.run(records, cwd=repo)) == (0, "", "")
 
 
 @pytest.mark.parametrize("line", [UNKNOWN, '{"status":"ordinary"}\n', ORDINARY * 2, ""])
@@ -212,12 +264,32 @@ def test_td4_final_line_without_newline(hook):
         "",
         refused_governed("refs/heads/main"),
     )
-    assert outcome(hook.run(OTHER.rstrip("\n"))) == (0, "", "")
+    # Issue 1169 (t1-baseline.md, test_td4_final_line_without_newline row): the governed push
+    # of the synthetic id A now meets the path stage and is refused L2-PATHS-UNKNOWN, so the
+    # unterminated final line is parsed here from a real commit, which is allowed.
+    records, repo = hook.real_other()
+    assert outcome(hook.run(records.rstrip("\n"), cwd=repo)) == (0, "", "")
     last = THREE.rstrip("\n")
     expected = (2, "", malformed(2, "fewer than three spaces"))
     assert outcome(hook.run(OTHER + last)) == expected
 
 
+# Issue 1169 (t1-baseline.md inventory, the governed OTHER rows): the path stage cannot judge a
+# synthetic object id from a folder that is not a repository, so a governed push is refused and
+# an ordinary or unknown actor is not (they never reach the stage).
+def test_governed_synthetic_object_is_refused_by_the_path_stage(hook):
+    hook.actor(GOVERNED)
+    assert outcome(hook.run(OTHER)) == (
+        1,
+        "",
+        f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push "
+        "was refused. A person reviews and pushes.\n",
+    )
+    for actor in (ORDINARY, UNKNOWN):
+        hook.actor(actor)
+        assert outcome(hook.run(OTHER)) == (0, "", "")
+
+
 # --- T-D5: the hook writes no file --------------------------------------------
 def listing(root):
     rows = []
@@ -242,11 +314,15 @@ def test_td5_hook_writes_no_file(hook):
     [("--force", "-x"), ("-o", "--no-verify"), ("--", "--delete"), ()],
 )
 def test_option_named_remote_and_args_are_ignored(hook, args):
-    for actor, records, expected in [
-        (ORDINARY, PROTECTED, (0, "", "")),
-        (GOVERNED, PROTECTED, (1, "", refused_governed("refs/heads/main"))),
-        (GOVERNED, OTHER, (0, "", "")),
-        (UNKNOWN, THREE, (2, "", malformed(1, "fewer than three spaces"))),
+    # Issue 1169 (t1-baseline.md, row (GOVERNED, OTHER)): a governed push now runs the path
+    # stage, which refuses the synthetic id A with L2-PATHS-UNKNOWN; the row uses a real
+    # commit, so it still shows that the arguments do not change an allowed push.
+    other, repo = hook.real_other()
+    for actor, records, expected, cwd in [
+        (ORDINARY, PROTECTED, (0, "", ""), None),
+        (GOVERNED, PROTECTED, (1, "", refused_governed("refs/heads/main")), None),
+        (GOVERNED, other, (0, "", ""), repo),
+        (UNKNOWN, THREE, (2, "", malformed(1, "fewer than three spaces")), None),
     ]:
         hook.actor(actor)
-        assert outcome(hook.run(records, args)) == expected
+        assert outcome(hook.run(records, args, cwd=cwd)) == expected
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
