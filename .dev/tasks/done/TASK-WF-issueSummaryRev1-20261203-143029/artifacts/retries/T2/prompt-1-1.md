896499353aedc179a42e6f14c3c74f6ce8e9a3a3
Review one task for spec compliance.

Task brief: 
## Task 2: Let the identity script accept the two-line record

Depends on: Task 1

In `src/superclaude/hooks/scripts/launch-job-identity.sh` change `governed` (lines 177-186, with `LEVELS` at line 74) so a record is valid when its first line is a level word and, only for `full-submit`, an optional second line is any single printable line of at most 255 characters (the two guards judge the branch value, not the selector; F1); any other extra text stays `invalid level`. `worktree` and `full` records still match only the bare word or the word with one trailing newline. Copy the edited script over `plugins/superclaude/hooks/scripts/launch-job-identity.sh`.

Acceptance criteria:
- `tests/hooks/test_launch_job_identity.py` shows `full-submit\nx/issue-1\n` and bare `full-submit` governed, and `full-submit\nbad branch\n` governed (F1); `full\nx\n` and `worktree\nx\n` are refused as `invalid level`.
- The bound-session adapter (`launch-job-identity.sh` line 451 onward) and the pre-push hook call at `src/superclaude/hooks/scripts/launch-level-pre-push.sh:65` still get one of their expected output lines for each record; `tests/hooks/test_launch_level_guard_with_identity.py` passes.
- `tests/cli/test_install_hooks.py` (the mirror byte-equality check near line 977) passes with the copied plugin mirror.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: 896499353aedc179a42e6f14c3c74f6ce8e9a3a3
Diff against the start snapshot: 
diff --git a/plugins/superclaude/hooks/scripts/launch-job-identity.sh b/plugins/superclaude/hooks/scripts/launch-job-identity.sh
index d939d55e1..752930a31 100755
--- a/plugins/superclaude/hooks/scripts/launch-job-identity.sh
+++ b/plugins/superclaude/hooks/scripts/launch-job-identity.sh
@@ -72,6 +72,7 @@ LIMIT = 65536
 ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,127}\Z')
 TOKEN = re.compile(r'[0-9a-f]{32}\Z')
 LEVELS = {b'worktree', b'full', b'full-submit'}
+BRANCH_LINE = re.compile(rb'[\x20-\x7e]{1,255}\n?')
 
 
 def valid_id(value):
@@ -180,8 +181,15 @@ def governed(root, sid):
     fd = subdir(root, 'sessions')
     try:
         data = read_file(fd, sid)
-        if data not in LEVELS and not (data.endswith(b'\n') and data[:-1] in LEVELS):
-            raise ValueError('invalid level')
+        if data in LEVELS or (data.endswith(b'\n') and data[:-1] in LEVELS):
+            return
+        # A full-submit record may carry the branch on a second line. Whether that
+        # line is a usable branch is judged by the two guards, not here, so a bad
+        # line leaves the session governed (the guards then refuse every push).
+        word, sep, rest = data.partition(b'\n')
+        if word == b'full-submit' and sep and BRANCH_LINE.fullmatch(rest):
+            return
+        raise ValueError('invalid level')
     finally:
         os.close(fd)
 
diff --git a/src/superclaude/hooks/scripts/launch-job-identity.sh b/src/superclaude/hooks/scripts/launch-job-identity.sh
index d939d55e1..752930a31 100755
--- a/src/superclaude/hooks/scripts/launch-job-identity.sh
+++ b/src/superclaude/hooks/scripts/launch-job-identity.sh
@@ -72,6 +72,7 @@ LIMIT = 65536
 ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,127}\Z')
 TOKEN = re.compile(r'[0-9a-f]{32}\Z')
 LEVELS = {b'worktree', b'full', b'full-submit'}
+BRANCH_LINE = re.compile(rb'[\x20-\x7e]{1,255}\n?')
 
 
 def valid_id(value):
@@ -180,8 +181,15 @@ def governed(root, sid):
     fd = subdir(root, 'sessions')
     try:
         data = read_file(fd, sid)
-        if data not in LEVELS and not (data.endswith(b'\n') and data[:-1] in LEVELS):
-            raise ValueError('invalid level')
+        if data in LEVELS or (data.endswith(b'\n') and data[:-1] in LEVELS):
+            return
+        # A full-submit record may carry the branch on a second line. Whether that
+        # line is a usable branch is judged by the two guards, not here, so a bad
+        # line leaves the session governed (the guards then refuse every push).
+        word, sep, rest = data.partition(b'\n')
+        if word == b'full-submit' and sep and BRANCH_LINE.fullmatch(rest):
+            return
+        raise ValueError('invalid level')
     finally:
         os.close(fd)
 
diff --git a/tests/hooks/test_launch_job_identity.py b/tests/hooks/test_launch_job_identity.py
index 64e9a7ddf..5f34bc1a7 100644
--- a/tests/hooks/test_launch_job_identity.py
+++ b/tests/hooks/test_launch_job_identity.py
@@ -198,6 +198,12 @@ def test_hook_unicode_command_survives_request_serialization(job, char):
         ("old", ""),
         ("old", "full\nextra"),
         ("old", "degraded"),
+        ("old", "full\nx\n"),
+        ("old", "worktree\nx\n"),
+        ("old", "full-submit\n\n"),
+        ("old", "full-submit\n" + "b" * 256),
+        ("old", "full-submit\nbad\x01branch\n"),
+        ("old", "full-submit\nx\ny\n"),
         ("../bad", None),
     ],
 )
@@ -210,7 +216,21 @@ def test_prepare_requires_exact_existing_governed_session(job, sid, content):
     assert not (job.root / "requests").exists()
 
 
-@pytest.mark.parametrize("level", ["worktree", "full", "full-submit", "full-submit\n"])
+@pytest.mark.parametrize(
+    "level",
+    [
+        "worktree",
+        "full",
+        "full-submit",
+        "full-submit\n",
+        "full-submit\nx/issue-1\n",
+        "full-submit\nx/issue-1",
+        # a second line the guards will not accept as a branch still leaves the
+        # session governed, so the guards (not the selector) refuse its pushes
+        "full-submit\nbad branch\n",
+        "full-submit\n" + "b" * 255,
+    ],
+)
 def test_allowed_levels_and_tool_id(job, level):
     job.bind("old", level)
     result = job.call("prepare", "old", "true", "tool_1")
@@ -445,6 +465,27 @@ def test_release_live_job_and_invalid_bound_state(job, tmp_path):
     assert not job.records()
 
 
+@pytest.mark.parametrize(
+    "record",
+    ["full-submit\nx/issue-1\n", "full-submit\nbad branch\n", "full-submit"],
+)
+def test_identify_keeps_a_full_submit_record_governed_whatever_its_branch_line(
+    job, tmp_path, record
+):
+    # The selector does not judge the branch: the pre-push hook must see a governed
+    # session for a bad second line so it can refuse the push itself.
+    go, output, ready = (tmp_path / name for name in ("go", "output", "ready"))
+    process = job.start(
+        f"touch {ready}; while [ ! -e {go} ]; do sleep .03; done; {job.selector(output)}"
+    )
+    wait_for(ready.exists)
+    pid = json.loads(job.live_record().read_text())["pid"]
+    job.bind("old", record)
+    assert job.identify(pid) == {"status": "governed", "session_id": "old"}
+    go.touch()
+    process.communicate(timeout=10)
+
+
 @pytest.mark.parametrize("signum", [signal.SIGTERM, signal.SIGINT, signal.SIGHUP])
 def test_signal_cancellation_cleans_ordinary_descendants_only(job, tmp_path, signum):
     ready = tmp_path / "ready"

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
