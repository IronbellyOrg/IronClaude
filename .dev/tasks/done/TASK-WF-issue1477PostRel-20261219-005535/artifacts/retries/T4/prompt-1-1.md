845a3a156ea3569adf81844d183f6636b19b300f
Review one task for spec compliance.

Task brief: ## Task 4: Pass a .dev/ exclude pathspec to the drift diff

In `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`, in `_name_status` (the only place `cmd_drift` gets its changed paths, so the list, the group counts and the `changed`, `renamed` and `deleted` counts all follow), add the pathspec `-- ':(top,exclude).dev'` to the `git diff --name-status -M -z <docs> <head>` call, with a one-line comment saying why. Update the `_name_status` docstring to match. Change nothing else in the script.

Acceptance criteria (ids T4.AC1, T4.AC2, ... in bullet order):
- `scripts/resolve.py drift` prints no `RESOLVE drift PATH` line for a path under `.dev/` and does not count it in `changed` or any group count.
- A path outside `.dev/` is listed and counted exactly as before.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:924
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: 845a3a156ea3569adf81844d183f6636b19b300f
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index c8ad5c558..c6f4ac57f 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -908,8 +908,11 @@ def _repo_relative(value, root):
 
 
 def _name_status(docs, head):
-    """[(kind, [paths])] of `git diff --name-status -M <docs> <head>`, or None when git fails."""
-    code, out, _ = git("diff", "--name-status", "-M", "-z", docs, head)
+    """[(kind, [paths])] of `git diff --name-status -M <docs> <head>` without `.dev/`, or None when git fails."""
+    # `.dev/` holds working records, not release changes, so it stays out of the list and the counts.
+    code, out, _ = git(
+        "diff", "--name-status", "-M", "-z", docs, head, "--", ":(top,exclude).dev"
+    )
     if code != 0:
         return None
     tokens, entries, i = out.split("\0"), [], 0


Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
