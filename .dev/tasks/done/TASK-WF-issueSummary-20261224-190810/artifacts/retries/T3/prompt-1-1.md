af6a07c0946939d73f74d58058b0f81c426aa468
Review one task for spec compliance.

Task brief: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1734)
## Task 3: Reword the skip message for an owner this computer leaves out

In `src/superclaude/cli/issue_watch/dispatch.py`, the `foreign_owner` entry of `SKIP_REASONS` opens by saying the owner is not `IronbellyOrg` or `IronbellyGroup`, which is false when this computer's `allowed_owners` leaves one of the two out. Replace the text with: "this computer does not serve the repo's owner: only IronbellyOrg or IronbellyGroup can be served, and this computer's allowed_owners setting may leave one of the two out; a personal repository, another organization or a fork held outside them is refused (the owner comes from the repo list or from the repo named in the config)". The only reader of the text is the `run-all` report in `src/superclaude/cli/issue_watch/cli.py`.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- `test_run_all_says_why_an_owner_is_refused` in `tests/issue_watch/test_cli.py` keeps its five pinned phrases and also asserts that the reason text starts with `this computer does not serve the repo's owner`.
- The reason code `foreign_owner` is unchanged and `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_repos.py` pass unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:596
- `uv run pytest tests/issue_watch -q` passes.

AC ids:
T3.AC1: `test_run_all_says_why_an_owner_is_refused` in `tests/issue_watch/test_cli.py` keeps its five pinned phrases and also asserts that the reason text starts with `this computer does not serve the repo's owner`.
T3.AC2: The reason code `foreign_owner` is unchanged and `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_repos.py` pass unchanged.
T3.AC3: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:596
T3.AC4: `uv run pytest tests/issue_watch -q` passes.
Global constraints: ## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."
Start sha: af6a07c0946939d73f74d58058b0f81c426aa468
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index 6ebbb4ed4..0d18d145a 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -90,7 +90,7 @@ SKIP_REASONS: dict[str, str] = {
     "path_in_tmp": "the Orca repo path is under /tmp (from the repo list)",
     "origin_unreadable": "git could not read the repo's origin (from the repo list)",
     "origin_not_github": "the repo's origin is not on github.com (from the repo list)",
-    "foreign_owner": "the repo's owner is not IronbellyOrg or IronbellyGroup: a personal repository, another organization or a fork held outside them is refused, and this computer's allowed_owners setting may leave one of the two out (the owner comes from the repo list or from the repo named in the config)",
+    "foreign_owner": "this computer does not serve the repo's owner: only IronbellyOrg or IronbellyGroup can be served, and this computer's allowed_owners setting may leave one of the two out; a personal repository, another organization or a fork held outside them is refused (the owner comes from the repo list or from the repo named in the config)",
 }
 
 _LAUNCHED = re.compile(r"^launched: ([1-9][0-9]{0,8})$", re.M)
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 4d2b42a13..765045077 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -3251,6 +3251,9 @@ def test_run_all_says_why_an_owner_is_refused(run_all) -> None:
     assert res.exit_code == 0, res.output
     (line,) = [x for x in res.output.splitlines() if x.startswith("fork: ")]
     assert line.startswith("fork: skipped foreign_owner: ")
+    assert dispatch.SKIP_REASONS["foreign_owner"].startswith(
+        "this computer does not serve the repo's owner"
+    )
     for words in (
         "IronbellyOrg or IronbellyGroup",
         "personal repository",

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
