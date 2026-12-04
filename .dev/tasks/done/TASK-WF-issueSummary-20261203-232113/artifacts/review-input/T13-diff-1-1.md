diff --git a/tmp/tmpjpg02uew b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/coder-rollout-issue.md
index 0f97fe7b6..28c8ea284 100644
--- a/tmp/tmpjpg02uew
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/coder-rollout-issue.md
@@ -1,11 +1,27 @@
+> DRAFT, NOT FILED. This is the text of an issue for the Coder repository (IronbellyOrg/Coder). Only the coordinator files issues; nothing has been written to GitHub. Title when filed: "Roll out the IronClaude watcher that reads its approvers list from the repo (issue 900)".
+
 ## What was tried
-<what has been tried so far, and what happened>
+
+IronClaude issue 900 changes the issue watcher (the poller that starts agent sessions for approved issues). Until now each project's list of accounts that may approve work was a local file on the workspace that anyone running as the same user could edit. The watcher now reads that list from a file in the IronClaude repository on the `integration` branch (`.github/issue-watch-approvers/<project>.txt`), once per cycle, records the branch commit in its audit log, and approves nobody when the list cannot be read (it may use a saved copy no older than 3600 seconds). The config generator no longer writes a local approvers file; it writes the config key `approvers_source` instead and skips a project whose list file is absent (`no_approvers_in_repo`).
+
+Done in IronClaude so far (the pull request of issue 900, link below once it is open): the code, the two list files (`IronClaude.txt`, `Coder.txt`), `.github/CODEOWNERS`, the tests and the docs. The ruleset change on the live IronClaude branches is run by the repository owner, not by Coder. A test of the ruleset forms on a scratch repository found that with one required review every pull request needs a review, not only list changes, and that an admin can still merge without one (details in the issue 900 plan package, `artifacts/t1-ruleset-test.md`).
+
+What cannot be done from IronClaude: workspaces get IronClaude only through a Coder template release, so the new watcher reaches them only when Coder rolls it out. A host that still has the old code stops with `config_invalid` (fails closed) on a config that holds `approvers_source`, so the order below matters.
 
 ## Relevant files and links
-<paths, links, branches, pull requests>
+
+- IronClaude pull request of issue 900: (add the number when the pull request is open). Branch `ironbelly/issue-900`.
+- Migration runbook, section "3.8 Move a project to approvers_source (migration runbook)" in `docs/designs/issue-watcher-setup.md` of IronClaude: the exact commands to run on each host after the roll-out (swap `approvers_file` for `approvers_source` in the project's config, run `superclaude issue-watch check-config`, show one accepted and one refused approval, show that a list change is refused without a review, rename the old local file with a dated `.retired` suffix, and the rollback).
+- Where the setting lives: the generated configs in `~/.config/superclaude/issue-watch.d/<Project>.json` on each workspace; the old local lists are `~/.config/superclaude/issue-watch.d/<Project>-approvers.txt`.
+- Order that must hold, and why: (1) the pull request of issue 900 is merged into `integration`, so `.github/issue-watch-approvers/IronClaude.txt`, `Coder.txt` and `.github/CODEOWNERS` exist on the branch the watcher reads; (2) the owner runs the ruleset update commands (in the plan package, `artifacts/t11-owner-commands.md`); (3) Coder rolls out the new IronClaude version through a template release; (4) only then does each project's config switch to `approvers_source` (runbook above). Switching a config before step 1 would make every cycle stop with `approvers_unreadable`.
+- Not part of this issue: the shared owner GitHub login (IronClaude issues 722 and 928) and the limit for private repositories on the Free plan (issue 839).
 
 ## Done when
-<the condition that means this work is finished>
+
+- A Coder template release carries the IronClaude version that holds the issue 900 merge, and a fresh workspace has the `approvers_source` support (`superclaude issue-watch check-config` accepts a config with that key).
+- On the workspace of each project (IronClaude and Coder), the runbook has been followed and `superclaude issue-watch check-config` prints `approvers_source`, a 40-character `approvers_commit` and `approvers_origin: fresh`.
+- The old local list files are renamed with a dated `.retired` suffix (not deleted), and the config backups are kept.
 
 ## Who it is for
-<the person or agent this is handed to>
+
+The maintainer of the Coder repository (the template release), with the repository owner (`@ironbelly`) for the ruleset commands and for the host configs. This is a draft handed to the coordinator, who decides whether and when to file it.


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Draft only; no code or doc depends on it. It cites the runbook heading "3.8 Move a project to approvers_source (migration runbook)" in docs/designs/issue-watcher-setup.md (Task 12) and ./artifacts/t11-owner-commands.md and ./artifacts/t1-ruleset-test.md. The template is ~/.claude/ISSUE-HANDOFF.md (4 sections, not edited).
