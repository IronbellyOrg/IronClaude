9e50c264bbaf5cf22863c59a4897baf7256f1026
Review one task for spec compliance.

Task brief: Task id T3 (plan /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/TASK-WF-remediationSourc-20261222-031036.md, "## Task 3"). Title: Copy the edited gate to the plugin twin. Depends on Task 2 (done).

Task text: Make `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` a byte copy of the edited `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (a plain `cp` after the last edit of the source copy, preserving the file mode of the source). Do this after any later change to the source copy.

Acceptance criteria (ids in source order):
- T3.AC1: `cmp` of the two files reports no difference and the file mode of the twin equals the source mode.
- T3.AC2: `tests/skills/test_workflow_remediation.py::test_remediate_script_plugin_twin_is_byte_equal` (lines 2974-2978) passes.
- T3.AC3: No other file under `plugins/` changes.

Global constraints: Plan "## Constraints":
- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The git configuration of every new test is isolated: `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are set to `os.devnull`, so a developer's own insteadOf settings cannot change the result.
- The final independent review that `/sc:implement` runs is the off-path review of the pipeline hardening closure: it must consume the whole diff of the branch against origin/integration, including uncommitted work, and check the fail-closed cases (empty output, one unreadable address, addresses naming different repositories). The hardening verdict stays blocked until that review and the red and green logs of Tasks 1 and 2 exist; no step re-greens it.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.

Start sha: 9e50c264bbaf5cf22863c59a4897baf7256f1026
Diff against the start snapshot: Working directory /home/coder/workspaces/worktrees/IronClaude/issue-1215. The tracked changes since the start snapshot (`git diff <start tree> -- plugins src`). Read the real files too; use `cmp` or read-only commands only if you have a shell.

diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 5b777e477..3105409c3 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -1886,26 +1886,44 @@ def _valid_publish_row(row, issue):
 
 
 def _origin_repository(root):
-    """The canonical ``owner/repo`` of the checkout's origin, or ``None`` when it cannot be read.
-
-    The same reduction as the ``REPO`` line of ``/sc:pr-submit`` Wave 0: strip ``ssh://host/``,
-    ``git@host:``, ``http(s)://host/`` and a trailing ``.git``.
+    """The canonical ``owner/repo`` the checkout's origin sends a push to, or ``None``.
+
+    Reads every push address (``remote get-url --push --all origin``: the push addresses when
+    any is set, else the fetch addresses, with ``insteadOf`` and ``pushInsteadOf`` already
+    applied) and reduces each line by itself, as the ``REPO`` line of ``/sc:pr-submit`` Wave 0
+    does: strip ``ssh://host/``, ``git@host:``, ``http(s)://host/`` and a trailing ``.git``.
+    Fails closed: no address, one unreadable address, or addresses that name different
+    repositories give ``None``.
     """
     try:
-        url = _git(root, "remote", "get-url", "origin").strip()
+        output = _git(root, "remote", "get-url", "--push", "--all", "origin")
     except RemediateError:
         return None
-    for pattern in (r"^ssh://[^/]+/", r"^git@[^:]+:", r"^https?://[^/]+/", r"\.git$"):
-        url = re.sub(pattern, "", url)
-    return url if _publish_match(_PUBLISH_REPOSITORY, url) else None
+    identities = set()
+    for line in output.splitlines():
+        url = line.strip()
+        if not url:
+            continue
+        for pattern in (
+            r"^ssh://[^/]+/",
+            r"^git@[^:]+:",
+            r"^https?://[^/]+/",
+            r"\.git$",
+        ):
+            url = re.sub(pattern, "", url)
+        if not _publish_match(_PUBLISH_REPOSITORY, url):
+            return None
+        identities.add(url)
+    return identities.pop() if len(identities) == 1 else None
 
 
 def _gate_record(root, store, issue, refusals):
     """(row, reason): the owner's publish-ok row when it may lift ``refusals``, else why not.
 
     Read with the standard library only. The row lifts a refusal only while it is
-    ``recorded``, names this issue, names the repository of this checkout's origin (the store
-    is global to the machine), its head equals the checkout's HEAD, it lists every refused
+    ``recorded``, names this issue, names the repository this checkout pushes to (every push
+    address of origin, not its fetch address; the store is global to the machine), its head
+    equals the checkout's HEAD, it lists every refused
     package id, and every refusal is a failed review (E-PLAN-REVIEW-FAIL): a contract-shape
     refusal (E-PLAN-CONTRACT) is never lifted by a record. A row with no repository field is
     malformed and lifts nothing.
@@ -1929,12 +1947,13 @@ def _gate_record(root, store, issue, refusals):
     if origin is None:
         return (
             None,
-            "the repository of origin cannot be read, so the record is not bound",
+            "the push addresses of origin cannot be read or name different "
+            "repositories, so the record is not bound",
         )
     if origin != row["repository"]:
         return None, (
             f"the publish-ok record is for repository {row['repository']}, "
-            f"this checkout's origin is {origin}"
+            f"this checkout pushes to {origin}"
         )
     if _git(root, "rev-parse", "HEAD").strip() != row["head"]:
         return None, "the publish-ok record head does not match HEAD (the head moved)"

Codegraph context: index_state: fresh; checked_at: 2026-12-22T03:16:41Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1215; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1215. Standing line: call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (a byte copy of a script; the only dependent is the byte-equality test at tests/skills/test_workflow_remediation.py:2974-2978).

Delta diff from the previous reviewed tree (empty on the first review): (empty, first review)
Earlier blocking findings of this start (empty on the first review): (empty, first review)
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
