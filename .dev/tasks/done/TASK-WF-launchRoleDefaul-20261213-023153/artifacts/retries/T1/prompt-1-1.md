a77faf29fa51f1cfc26a8d5c51747952f194baf2
Review one task for spec compliance.

Task brief: ## Task 1: Flip the three defaults and drop the role_opt_in warning

Edit `src/superclaude/cli/issue_watch/cycle.py`: in the `Config` dataclass change `approval_launch_account_allowed: bool = False` (about line 133) to `True` and rewrite its docstring to say the launch account approves through its maintain or admin role unless the key is `false`; in `load_config` change `raw.get("approval_launch_account_allowed", False)` (about line 326) to default `True`, keeping the `type(launch_allowed) is not bool` refusal and its message `approval_launch_account_allowed must be true or false`. In `roster_report` (about lines 711-712) delete the `if config.approval_launch_account_allowed:` branch that appends `warning: approver_is_launch_account (role_opt_in)`; keep the `static_list` and `static_list_ignored` warning. Update the `approver_policy` docstring (about line 665) that says the role route needs the key to be true. Edit `src/superclaude/cli/issue_watch/predicates.py`: change `launch_by_role: bool = False` in `ApproverPolicy` (about line 230) to `True`.

Every place that builds an `ApproverPolicy` in `src/` is covered by these edits: `cycle.approver_policy` (passes `config.approval_launch_account_allowed` explicitly) and `ApproverSnapshot.static` in predicates.py (about line 269, which uses the field default and so follows the new default). `claim_status.py` (about line 111) and `issue_pipeline/cli.py` (about line 800) only print `launch_account: known|unknown` and say nothing about a refusal, so they stay unchanged. Do not touch the `excluded` branch of `verdict` (about line 287), the `approval_before_trigger` check in `approval_of` (about line 395), or the rule that `role_rule` must be `on` for any role approval.

Acceptance criteria:
T1.AC1: With the key absent, `cycle.load_config(...).approval_launch_account_allowed` is `True`; with an explicit `false` it is `False`; with a non-boolean value (`"true"`, `1`, `0`, `None`, `"on"`) `load_config` still raises `config_invalid` naming `approval_launch_account_allowed`.
T1.AC2: `predicates.ApproverPolicy("", frozenset(), frozenset(), frozenset()).launch_by_role` is `True`, and `predicates.verdict` for a launch-account id that holds a role with `role_rule="on"` and `role_state="ok"` returns allowed with source `role`; an id in `excluded_ids` still returns `excluded`; with `role_rule="off"` the launch account is not allowed (its reason is now `not_member`, because the `launch_account` refusal only fires when `launch_by_role` is false).
T1.AC3: `cycle.roster_report` never emits `role_opt_in`; the `static_list` and `static_list_ignored` warnings and `launch_account: unknown` still appear under the same conditions as before.
T1.AC4: `grep -rn role_opt_in src/` prints nothing.
Global constraints: ## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.
Start sha: a77faf29fa51f1cfc26a8d5c51747952f194baf2
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 6ac5feb65..66f9eb70d 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -130,8 +130,9 @@ class Config:
     """The ``owner/name`` the watcher serves; the fork when the key is absent."""
     approver_roles: bool = False
     """True when ``approver_roles`` is ``"on"``: maintain and admin holders approve."""
-    approval_launch_account_allowed: bool = False
-    """True lets the launch account approve through its role (owner decision 1)."""
+    approval_launch_account_allowed: bool = True
+    """True (the default) lets the launch account approve through its maintain or admin role
+    (``approver_roles`` must be on); an explicit ``false`` in the config opts out."""
     approvers_source: ApproversSource | None = None
     """The approvers list on a repo branch (issue 900); None in file mode."""
 
@@ -323,7 +324,7 @@ def load_config(path: str | os.PathLike[str]) -> Config:
     roles = raw.get("approver_roles", "off")
     if roles not in ("off", "on") or type(roles) is not str:
         raise _invalid('approver_roles must be the string "off" or "on"')
-    launch_allowed = raw.get("approval_launch_account_allowed", False)
+    launch_allowed = raw.get("approval_launch_account_allowed", True)
     if type(launch_allowed) is not bool:
         raise _invalid("approval_launch_account_allowed must be true or false")
 
@@ -662,7 +663,7 @@ def approver_policy(
     leave out each host's own login the way a generated local file did. The launch
     accounts are therefore dropped from the list ids here: a host signed in as a
     listed approver does not approve its own launches (it still can by role, when
-    ``approval_launch_account_allowed`` is true). File mode keeps its hand-listing rule.
+    ``approval_launch_account_allowed`` is not set to false). File mode keeps its hand-listing rule.
     """
     if config.approvers_source is not None:
         static_ids = static_ids - launch_ids
@@ -708,8 +709,6 @@ def roster_report(
         if owner in static_ids:
             kind = "static_list_ignored" if config.approvers_source else "static_list"
             lines.append(f"warning: approver_is_launch_account ({kind})")
-        if config.approval_launch_account_allowed:
-            lines.append("warning: approver_is_launch_account (role_opt_in)")
     warnings: list[str] = []
     if roles_on and owner is None:
         warnings.append("warning: owner_account_id_unset")
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 2a5d8a47a..ee83ab536 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -227,7 +227,7 @@ class ApproverPolicy:
     excluded_ids: frozenset[int]
     launch_ids: frozenset[int]
     role_rule: str = "off"
-    launch_by_role: bool = False
+    launch_by_role: bool = True
     drop_launch_from_static: bool = False
     """True with ``approvers_source`` (issue 900): the launch accounts never count as
     static approvers, because the list is shared by every host."""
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
