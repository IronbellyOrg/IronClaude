afd96378fb07ff41e5ea9a5d6c7c02f3e57c294f
Review one task for spec compliance.

Task brief: ## Task 3: Pass --attempt on the retry diff capture

Depends on: Task 2

The `--attempt` option stays. The one capture a skill repeats on the same input is the retry diff: in `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (and its `plugins/superclaude/` copy), procedure step 2, `attempt-<k>.md` is rebuilt on resume from the recorded tree. Add `--task-start "$start" --attempt "<k>"` to that `superclaude evidence capture --kind diff` command, after `--owner "<owner>"` and before `--` (`tests/skills/test_task_workspace_lifecycle.py` pins the start of the command). Say that they make the rebuild reuse the copy already saved.

A named capture that was interrupted, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` (`src/superclaude/cli/evidence/spool.py`, `publish` and `_recover`). State in the same step that such a failure is retried at once, once, without the two options, and only a second failure means the diff is absent. State also that reuse does not come back after that: a later named run fails the same way and takes the same retry.

The other captures a skill runs are not given `--attempt`: a test or review run again prints different output, which would fail as a conflict, and a `--from` move cannot be repeated.

Acceptance criteria:
- T3.AC1: `test_retry_step_2_cites_the_summary_of_a_big_diff` in `tests/skills/test_implement_evidence.py` runs the worded diff command twice; both runs exit 0 and the spool holds one copy of the diff.
- T3.AC2: `retry.md` names the retry without the two options; both copies are byte-identical.
- T3.AC3: `tests/skills/test_implement_evidence.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/evidence/test_capture.py` pass.
- T3.AC4: Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243
Global constraints: ## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator direction in the Source (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.
- While building, run only the affected test files. The full suite runs once, right before the commit.
Start sha: afd96378fb07ff41e5ea9a5d6c7c02f3e57c294f
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/retry.md b/src/superclaude/skills/sc-implement-protocol/refs/retry.md
index fe1a8600c..9fe1905ab 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/retry.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/retry.md
@@ -75,10 +75,10 @@ Procedure step 0 runs after every failed attempt from A2 to A5 (for A5, see Esca
 2. **Procedure step 2, the diff.** Write `attempt-<k>.md` through capture, so the adviser, which has no Bash, can read the failed change:
 
    ```
-   superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
+   superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" --task-start "$start" --attempt "<k>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
    ```
 
-   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha. If the capture fails (`refs/evidence.md`), save none of its output and tell the advisers the diff is absent; the checkpoint tree still holds the change.
+   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted after its raw copy was saved and before its summary was written, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
 
    Then check the files of procedure steps 0 and 2 that exist, before any adviser runs, and repair a refusal by the Repair rule in `refs/evidence.md`:
 
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md b/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
index fe1a8600c..9fe1905ab 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
@@ -75,10 +75,10 @@ Procedure step 0 runs after every failed attempt from A2 to A5 (for A5, see Esca
 2. **Procedure step 2, the diff.** Write `attempt-<k>.md` through capture, so the adviser, which has no Bash, can read the failed change:
 
    ```
-   superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
+   superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" --task-start "$start" --attempt "<k>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
    ```
 
-   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha. If the capture fails (`refs/evidence.md`), save none of its output and tell the advisers the diff is absent; the checkpoint tree still holds the change.
+   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted after its raw copy was saved and before its summary was written, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
 
    Then check the files of procedure steps 0 and 2 that exist, before any adviser runs, and repair a refusal by the Repair rule in `refs/evidence.md`:
 
diff --git a/tests/skills/test_implement_evidence.py b/tests/skills/test_implement_evidence.py
index d9d19d6ca..7cdff748b 100644
--- a/tests/skills/test_implement_evidence.py
+++ b/tests/skills/test_implement_evidence.py
@@ -279,13 +279,18 @@ def test_retry_step_2_cites_the_summary_of_a_big_diff(repo):  # noqa: F811
         **slots,
         **{"<kind>": "command", "<command>": "bash -c 'echo one'"},
     )
-    _retry(
-        repo,
-        "attempt-<k>.md",
-        env,
-        **slots,
-        **{"<checkpoint tree>": checkpoint, "<paths>": "':(literal)src/a.py'"},
-    )
+    rebuilt = []
+    for _ in range(2):  # a resume rebuilds the file from the same trees
+        _retry(
+            repo,
+            "attempt-<k>.md",
+            env,
+            **slots,
+            **{"<checkpoint tree>": checkpoint, "<paths>": "':(literal)src/a.py'"},
+        )
+        rebuilt.append(repo.path.joinpath(attempt).read_bytes())
+    assert rebuilt[0] == rebuilt[1]
+    assert sum(p.name.startswith("attempt-2-") for p in repo.spooled()) == 1
     _retry(repo, "check --files", **{"<path>...": f"{extras} {attempt}"})
 
     lines = repo.path.joinpath(attempt).read_text().splitlines()
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-tests-2.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-tests-2.md
new file mode 100644
index 000000000..6139cf708
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-tests-2.md
@@ -0,0 +1,8 @@
+argv: uv run pytest tests/skills/test_implement_evidence.py tests/skills/test_task_workspace_lifecycle.py tests/evidence/test_capture.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t3-tests-2-20261224T200358Z-2ade45f3.log sha256=2ade45f30bd68e5e55b50e03692fba8d1c6689f0573c8a4113dcdc53adf07e0c bytes=773 lines=9 redactions=0
+@@ raw 9-9 sha256=9de37553bbc4641d8b2c505e4fe6088172b57fed175255c01cfef65d7ac50830
+133 passed, 1 warning in 8.59s
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-copies-2.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-copies-2.md
new file mode 100644
index 000000000..86879645c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t3-copies-2.md
@@ -0,0 +1,6 @@
+argv: cmp -s src/superclaude/skills/sc-implement-protocol/refs/retry.md plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=0 of=0 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t3-copies-2-20261224T200359Z-e3b0c442.log sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 bytes=0 lines=0 redactions=0

Codegraph context
index_state: fresh
checked_at: 2026-12-24T19:34:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1701
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols whose file is not in the diff:
- tests/skills/test_task_workspace_lifecycle.py:573 pins the start of the changed command
- src/superclaude/cli/evidence/cli.py (_capture) and spool.py (publish, _recover) implement --task-start and --attempt; unchanged

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md b/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
index bd522d69e..9fe1905ab 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
@@ -78,7 +78,7 @@ Procedure step 0 runs after every failed attempt from A2 to A5 (for A5, see Esca
    superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" --task-start "$start" --attempt "<k>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
    ```
 
-   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
+   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted after its raw copy was saved and before its summary was written, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
 
    Then check the files of procedure steps 0 and 2 that exist, before any adviser runs, and repair a refusal by the Repair rule in `refs/evidence.md`:
 
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/retry.md b/src/superclaude/skills/sc-implement-protocol/refs/retry.md
index bd522d69e..9fe1905ab 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/retry.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/retry.md
@@ -78,7 +78,7 @@ Procedure step 0 runs after every failed attempt from A2 to A5 (for A5, see Esca
    superclaude evidence capture --kind diff --out "<retries>/T<id>/attempt-<k>.md" --owner "<owner>" --task-start "$start" --attempt "<k>" -- git -C "$top" diff --no-renames --patch-with-stat "$start" <checkpoint tree> -- <paths>
    ```
 
-   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
+   `<paths>` is every path of the checkpoint tree's revert domain, each as `':(literal)<p>'` (the domain of The revert, computed with the checkpoint tree in place of `now`). Nothing is cut off: a diff within the summary's limits is copied whole into the `.md`, a larger one keeps the stat block and hunk headers, and the whole diff (secrets redacted) is the spool copy that the `raw:` line names. That copy stays readable: give each adviser its absolute path beside the `.md` path, to Read and never to cite. On resume the file is rebuilt from the recorded sha, and `--task-start` with `--attempt` make that rebuild reuse the copy already saved. If the capture fails (`refs/evidence.md`), save none of its output and run the command again at once, one time, without `--task-start` and `--attempt`: a capture that was interrupted after its raw copy was saved and before its summary was written, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` under those two options. Only a second failure means the diff is absent: tell the advisers so; the checkpoint tree still holds the change. Reuse does not come back after such a failure: a later run with the two options fails the same way and takes the same one retry.
 
    Then check the files of procedure steps 0 and 2 that exist, before any adviser runs, and repair a refusal by the Repair rule in `refs/evidence.md`:
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-implement-protocol/refs/retry.md:81 anchor=src/superclaude/cli/evidence/spool.py:335 chk=n,y,n,n family=interrupted-capture-overclaim fix=in both copies, narrow "a capture that was interrupted" to "a capture that was interrupted after its raw copy was saved and before its summary was written" first=A1 origin=new: The text says reuse does not come back after an interrupted capture and that a later run with the two options fails the same way. That is false if the capture is stopped while the diff command is still running: no saved record exists (`spool.py:174-184`, `spool.py:267`), so the later run works normally. The task brief words this the same way. I found this by reading the code; the launch guard blocked my attempt to reproduce it in a throwaway repository.

Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-implement-protocol/refs/retry.md:81
plugins/superclaude/skills/sc-implement-protocol/refs/retry.md:81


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
