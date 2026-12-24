ac7b21fcb5961eb69eeb391b3e36cf5781fbbb53
Review one task for spec compliance.

Task brief: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1734)
## Task 5: Correct the setup guide

Depends on: Task 1

In `docs/designs/issue-watcher-setup.md`, section 3.3 (the bullet that starts `When readable:`): say that, for a config with roles off (R1:F4), the loss lines compare who can approve today with who could with role approval on; that for a config naming the retired IronClaude list with roles off, the after side has no list, so the loss lines name the listed people who would stop approving; and that with a local `approvers_file` the list is kept. Say too that without `owner_account_id` the report does not know the signed-in account, which the watcher counts as a launch account, so a gain or loss line for that account can be wrong (R1:F3). Remove the sentence saying these lines do not show the loss for the retired list. Say there that once roles are on, the report cannot show this loss, because the list is no longer read, so a person reads the `approvers_file_id_without_role` lines with the installed version before upgrading (section 3.8). In section 12, the bullet that starts "Under `run-all`, the sweep writes no `cycle` line": remove the `dispatch.py` line numbers and the sentence about line numbers moving, and name the code instead (`run_sweep` in `dispatch.py`, with the skip reason or condition already written beside each case).

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- Section 3.3 matches what the report from Task 1 prints, and contains the sentence about reading the `approvers_file_id_without_role` lines before upgrading, with a pointer to section 3.8.
- No `dispatch.py` line number remains anywhere in the guide, and every function, Python file and reason code the changed bullet names exists in `src/superclaude/cli/issue_watch/` (F1).
- The diff of the guide touches only those two bullets.
- `uv run pytest tests/issue_watch -q` passes.

AC ids:
T5.AC1: Section 3.3 matches what the report from Task 1 prints, and contains the sentence about reading the `approvers_file_id_without_role` lines before upgrading, with a pointer to section 3.8.
T5.AC2: No `dispatch.py` line number remains anywhere in the guide, and every function, Python file and reason code the changed bullet names exists in `src/superclaude/cli/issue_watch/` (F1).
T5.AC3: The diff of the guide touches only those two bullets.
T5.AC4: `uv run pytest tests/issue_watch -q` passes.
Global constraints: ## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."
Start sha: ac7b21fcb5961eb69eeb391b3e36cf5781fbbb53
Diff against the start snapshot: 
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index e3a6452e2..e09ee0011 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -229,7 +229,7 @@ After `configuration is valid`, `state_dir` and, in file mode, `approvers_file m
 - `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
 - With a role read: `approver_roles_read: readable (<n> holders)`, or `approver_roles_read: token cannot list`, or `approver_roles_read: unreadable (<kind>)`.
 - With no list, the two kinds of `..._without_role` line below are not printed.
-- When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the list who hold no role), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. The gain lines are the ids that gain when the rule goes from `off` to `on`. **For a config that names the retired IronClaude list, the gain and loss lines do not show who stops approving: every id on an `approvers_file_id_without_role` line that can approve now loses approval when role approval goes on**, because the list is then no longer read. Read those lines before you switch roles on; afterwards the config has no list and they are not printed. With a local `approvers_file`, the ids on those lines keep approving, unless excluded.
+- When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the list who hold no role), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. The gain lines are the ids that gain when the rule goes from `off` to `on`, and the loss lines are the ids that lose. For a config with roles off, this compares who can approve today with who could with role approval on. For a config that names the retired IronClaude list with roles off, the `on` side has no list, because role approval drops it, so the loss lines name the listed people who would stop approving. With a local `approvers_file` the list is kept, so the ids on the `approvers_file_id_without_role` lines keep approving, unless excluded. Without `owner_account_id` the report does not know the signed-in account, which the watcher counts as a launch account, so a gain or loss line for that account can be wrong. **Once roles are on, the report cannot show the loss of the retired list, because the list is no longer read: read the `approvers_file_id_without_role` lines with the installed version before upgrading (section 3.8).**
 - When not readable: `approvers_file_ids_without_role: unknown (<kind>)` and `transition: incomplete (<kind>)`.
 - `warning: no_approver_evidence`: under the config's own `approver_roles` setting, none of the listed ids and role holders can be shown to be an approver (for example all are excluded, the role list is unreadable, or there are none).
 - `warning: approver_is_launch_account (role)`: a config with no list, where the account named by `owner_account_id` can approve through its own role.
@@ -872,7 +872,7 @@ out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $o
 - Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
 - The discovery warning (`last_discovery.warning`, true at 80 or more) and the skip counts (`skip_counts`) are information only. They never change the exit code of `status`, never raise either alert rule and never remove the trigger label from an issue.
 - Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
-- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
+- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit, a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check, `loop_cap` when a sweep runs out of time, and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. The sweep cases above are in `run_sweep` in `dispatch.py`.
 - Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):
 
   ```bash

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
