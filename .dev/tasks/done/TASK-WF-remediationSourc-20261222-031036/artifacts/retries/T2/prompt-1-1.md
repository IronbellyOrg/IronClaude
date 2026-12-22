dc7426f5ca5c8ba34bf0517ff0234d5b64ddffc3
Review one task for spec compliance.

Task brief: Task id T2 (plan /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/TASK-WF-remediationSourc-20261222-031036.md, "## Task 2"). Title: Read every push address in the gate's identity function. Depends on Task 1 (done).

Task text: In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, change `_origin_repository` (lines 1888-1900) so it runs `_git(root, "remote", "get-url", "--push", "--all", "origin")` instead of `get-url origin`. Split the output into lines, strip each line and skip blank lines. Reduce each line with the four existing patterns (`^ssh://[^/]+/`, `^git@[^:]+:`, `^https?://[^/]+/`, `\.git$`), never the joined text. Return the repository only when there is at least one line, every reduced line matches `_PUBLISH_REPOSITORY`, and all reduced lines are the same string; return None in every other case, including empty output and a `RemediateError`. Update the docstring to say the identity is the push destination. In `_gate_record` (lines 1903-1944) keep the substring "origin cannot be read" in the unreadable reason and extend it to say the push addresses are unreadable or name different repositories; change the mismatch reason to say this checkout pushes to the identity it found; neither reason may contain a raw URL. Update the `_gate_record` docstring where it says "origin" so it says push destination.

Acceptance criteria (ids in source order):
- T2.AC1: `_origin_repository` calls `_git` with the arguments remote, get-url, --push, --all, origin and returns None for empty output, for one unreadable line, and for lines that reduce to different repositories.
- T2.AC2: With no pushurl configured the gate behaves as before: the existing tests in `tests/skills/test_plan_gate.py` (lines 604-675) and `tests/skills/test_plan_gate_head.py` pass unchanged.
- T2.AC3: The new tests of Task 1 for the gate (`tests/skills/test_plan_gate.py` and `tests/skills/test_plan_gate_record_schema.py`) pass; the passing output is saved to ./artifacts/t2-green.log. This is the positive witness that pairs with ./artifacts/t1-red.log. (./artifacts is /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts; the red log is ./artifacts/t1-red.log. The existing tests are lines 604-675 of the file before Task 1 added tests after them.)
- T2.AC4: The reason strings contain no URL, and "origin cannot be read" is still a substring of the unreadable reason (the assertion at `tests/skills/test_plan_gate.py` line 649 passes).
- T2.AC5: The new and changed text in `remediate.py` contains none of the words git push, git add, git commit or gh pr, and `tests/skills/test_worker_contract.py` write-verb classification tests still pass.
- T2.AC6: Callers: `_gate_record` is the only caller of `_origin_repository` and `gate` the only caller of `_gate_record`; neither signature changes.
- T2.AC7: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54

Global constraints: Plan "## Constraints":
- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The git configuration of every new test is isolated: `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are set to `os.devnull`, so a developer's own insteadOf settings cannot change the result.
- The final independent review that `/sc:implement` runs is the off-path review of the pipeline hardening closure: it must consume the whole diff of the branch against origin/integration, including uncommitted work, and check the fail-closed cases (empty output, one unreadable address, addresses naming different repositories). The hardening verdict stays blocked until that review and the red and green logs of Tasks 1 and 2 exist; no step re-greens it.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.
Note for the reviewer: the plugin copy `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is deliberately not touched by this task; Task 3 copies the edited gate to it, and the wording changes (cli.py, approval_record.py, WORKER-CONTRACT.md) belong to Task 4.

Start sha: dc7426f5ca5c8ba34bf0517ff0234d5b64ddffc3
Diff against the start snapshot: Working directory /home/coder/workspaces/worktrees/IronClaude/issue-1215. First the tracked changes since the start snapshot (`git diff <start tree> -- src`), then the untracked file of the touched set, ./artifacts/t2-green.log (as a new-file diff). Read the real files too.

diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 5b777e477..3105409c3 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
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
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t2-green.log
new file mode 100644
index 000000000..843ea96e8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t2-green.log
@@ -0,0 +1,16 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1215
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 141 items
+
+tests/skills/test_plan_gate.py ......................................... [ 29%]
+...........................................                              [ 59%]
+tests/skills/test_plan_gate_record_schema.py ........................... [ 78%]
+.......................                                                  [ 95%]
+tests/skills/test_plan_gate_head.py .......                              [100%]
+
+============================= 141 passed in 15.20s =============================
+rc=0

Codegraph context: index_state: fresh; checked_at: 2026-12-22T03:16:41Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1215; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1215. Standing line: call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff (Q2b): `_origin_repository` has one caller, `_gate_record` (remediate.py:1946, in the diff); `_gate_record` has one caller, `gate` (remediate.py:2003, unchanged call); the tests tests/skills/test_plan_gate_record_schema.py:217-252 call `_origin_repository` and monkeypatch `_git`; the plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py holds the old copy until Task 3.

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
