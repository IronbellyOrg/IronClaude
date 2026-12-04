99ad7d030edfa3d3cdc74c902895e28b783b484c
Review one task for spec compliance.

Task brief: Task 3 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 57 to 68; read them there). Task 3: "Rewrite sections 0, 1.4 and 17 of the runbook so the automatic path comes first". Body, verbatim: In `docs/designs/issue-watcher-setup.md`, rewrite section 0 ("Purpose and status", line 3 onward) so it describes the watcher as it runs on a Coder-template host: `superclaude issue-watch run-all` creates the config and approvers file, runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to true when every step passes), and the hand steps are the fallback. Rewrite section 1.4 ("The watcher's own check", line 51; line 59 says `--help` lists five commands) so it lists all six commands including `run-all` (`src/superclaude/cli/issue_watch/cli.py` lines 118, 204, 229, 263, 344, 468). Move the content of section 17 (line 912) so the reader meets it before the hand steps of sections 2 to 5, keeping the heading number or leaving a one-line pointer at the old place so existing citations do not break; name the heading that holds the automatic path once. Replace the sentence that says `enabled` stays `false` until the live test has passed with the rule chosen in `./artifacts/decisions.md` for decision 2; under option (b) describe only what `./artifacts/option-b-rule.md` says the code does. Keep the "Amended 2026-12-01 (issue 949)" note of section 17. State how to switch a repository off (the `DISABLED` file of section 9, and `"enabled": false` in the generated config) next to how it is switched on. Qualify `"enabled": false`: `run-all` retries a disabled config that has a failed `first-run.txt` report (`src/superclaude/cli/issue_watch/dispatch.py` lines 430 to 443) and sets `enabled` to true again when the retry passes, so `"enabled": false` stays off only while no failed report exists. Before writing the sentence about `DISABLED`, read how the sweep treats it (`src/superclaude/cli/issue_watch/record.py` lines 497 to 498 and its callers) and state only what that code does.
AC ids, in source order (verbatim):
- T3.AC1: Section 0 and the automatic path appear before section 2, and sections 0, 1.4 and 17 hold no sentence saying `enabled` stays `false` until the live test has passed, unless that is the rule chosen for decision 2.
- T3.AC2: Section 1.4 lists six commands including `run-all`, checked against the output of `uv run superclaude issue-watch --help`.
- T3.AC3: Every command the rewritten text names (`run-all`, `run-all --dry-run`, `check-config`, `init-state`, `status`) is checked against that output and the behaviour in `first_run.py`; the exit code 75 of a second concurrent sweep is kept as written.
- T3.AC4: A reader following only sections 0 and 9 can switch a repository on and off without reading sections 2 to 5.
- T3.AC5: Sections 3, 9 and 10 are unchanged by this task.
Facts for the reviewer. (1) Decision 2 is option (a): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md` line 15 reads `decision-2-option: a`; the rule is: switching on is automatic after the first-run check, and the live-test record stays an owner check done once before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107). (2) The output of `uv run superclaude issue-watch --help` on this tree lists SEVEN commands, in this order: check-config, init-state, once, reset, run-all, slo, status (the AC text says six, which predates the `slo` command; `grep -n "issue_watch_group.command" src/superclaude/cli/issue_watch/cli.py` shows seven decorators: once, status, slo, check-config, init-state, reset, run-all). The implementer wrote "seven" because T3.AC2 says the count is checked against the `--help` output; judge T3.AC2 on that check and say plainly whether the AC's literal "six" or the checked "seven" governs, as a finding only if you think the outcome is wrong. (3) Platform checks, from `src/superclaude/cli/issue_watch/cli.py`: `_load_config(...)` with the default platform check is used by `once` (line 130), `check-config` (293), `init-state` (318) and `reset` (427), and `run-all` calls `cycle.check_platform()` at line 567; `status` (212) and `slo` (265) pass `platform=False`. `_EXIT_LOCK_HELD = 75` is at cli.py line 42 and is the exit of `run-all` when `dispatch.LoopLockHeld` is raised (line 599 to 601). (4) `first_run.py`: the six steps are in `STEPS` (line 47); `already_enabled` early return at lines 195 to 196; the report names (`first-run.txt`) at line 43; `_enable` at line 157; a passing check writes `first-run: passed` and a failing one `first-run: failed <step>: <reason>` (lines 213 to 217). (5) `dispatch.py` lines 427 to 474 (generate, first_run, enabled re-read, precheck, child start in the same sweep) and lines 430 to 443 (retry of a failed first run; `RETRY_AFTER_S = 3600.0` at line 58). (6) `DISABLED`: read only by `record.py` `disabled()` (line 497) and `disabled_present()` (line 982, called only from tests), and `cycle.py` lines 937 (`disabled`) and 1573 (`disabled_mid_cycle`); `dispatch.py` never mentions it; a generated config's `state_dir` is `<state-dir option>/issue-watch/<name>` (`generate.py` line 221). The old section 17 text (before the move) is in `git show HEAD:docs/designs/issue-watcher-setup.md` lines 938 to 952 (you have no shell: compare the moved text with the diff below, which shows the removed lines).
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named in the task brief (read them there, and the runbook-file rule of its scope bullet; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: 99ad7d030edfa3d3cdc74c902895e28b783b484c
Diff against the start snapshot: Touched file of this task: `docs/designs/issue-watcher-setup.md` (sections 0, 1.4 and 17; read the real file from disk, sections 0 and 0.1 start at line 3). The diff, verbatim from `git diff 99ad7d030edfa3d3cdc74c902895e28b783b484c -- docs/designs/issue-watcher-setup.md`:

diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index d296aeab7..f7527ac38 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -2,7 +2,34 @@
 
 ## 0. Purpose and status
 
-This runbook is for the owner of the issue watcher. It lists, in order, the steps you do by hand to set the watcher up, test it in shadow mode and, later, switch it on. Nothing in the implementation runs any of it, and the task that built the watcher performed none of these steps, so every step here is yours to run, except the live test (section 14), whose commands the agent that runs it executes on your go. The design is [issue-watcher.md](issue-watcher.md). No cron entry is enabled and `enabled` stays `false` until a live test (follow-up FU-1, section 14) has passed; the agent that runs the live test writes the live-test record `docs/designs/issue-watcher-live-test.md` during FU-1 from what it observed, you give your go in chat, and the implementation does not write it. Sections 0 to 7 cover setup and the shadow run; sections 8 to 16 cover the step before cron, the kill switch, exit codes, recovery, alerting, the rules while enabled, the deployment gate, the residual risks and the rollout checklist.
+This runbook is for the owner of the issue watcher. On a host built from the Coder template the watcher sets each repository up on its own: the cron entry runs `superclaude issue-watch run-all`, which creates the repository's configuration file and approvers file, runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to `true` when every step passes) and then starts one `once` child per enabled repository. Section 0.1 lists those steps and says how to switch a repository on and off. The hand steps of sections 2 to 7 are the fallback: use them on a host without the template, or to set up one repository yourself. The design is [issue-watcher.md](issue-watcher.md).
+
+Switching on is automatic after the first-run check. One check stays yours: the live-test record `docs/designs/issue-watcher-live-test.md` (section 8.5), which you read once before the first real cycle (owner decision of 2026-11-18, `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107, kept for issue 823 on 2026-12-04). The agent that runs the live test (follow-up FU-1, section 14) writes the record during FU-1 from what it observed, you give your go in chat, and the implementation does not write it. This is an owner check and not a gate that the code enforces: the first-run check does not read the record.
+
+Sections 0 and 9 are enough to switch a repository on and off. Sections 1 to 7 cover pre-flight, the hand setup and the shadow run; sections 8 to 16 cover the step before cron, the kill switch, exit codes, recovery, alerting, the rules while enabled, the deployment gate, the residual risks and the rollout checklist. Section 17 points back to section 0.1.
+
+### 0.1 The automatic path
+
+On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). For every repository Orca knows, the loop does this:
+
+1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` and its approvers file from the defaults file `~/.config/superclaude/issue-watch-defaults.json` (the Project is read from GitHub, and so is the account id of each fixed approver login of the defaults; the generator makes no read of the repository's roster). The generated config holds `"approver_roles": "on"` and `enabled: false`; the generated approvers file holds the fixed logins' ids without the launch account's id, or one comment line when none is left. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2).
+2. Runs the first-run check (config, trigger label, state, dry run, lock test, restart test). The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
+3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
+
+To approve an issue, a person who passes the rule of section 3.1 (in the approvers file, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
+
+Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. It lists each repository and what the sweep would do (`would_generate`, `would_run`, or `skipped` with a reason) and writes no configuration and no `first-run.txt`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
+
+**Switch a repository on.** Do nothing: when the first-run check passes, the config gets `enabled: true` and the same sweep goes on to start that repository's `once` child. That is why the owner check comes first: read the live-test record (section 8.5) before the cron entry is installed, because the first sweep that finds a passing first-run check starts a real cycle for that repository. Read `<state dir>/first-run.txt` for the result of the check. A generated config names its own state directory in its `state_dir` line; by default it is `~/.local/state/superclaude/issue-watch/<name>`.
+
+**Switch a repository off.** Two ways, and only the first one holds in every case:
+
+- Create a file named `DISABLED` in that repository's state directory (the `DISABLED` file of section 9; section 9 shows the default state directory of a hand-written config, and a generated config names its own). The `once` child checks for the file right after it takes its lock, so it ends with exit 0 and the reason `disabled` and starts nothing. `run-all` does not read the file itself: the sweep still runs and the other repositories are not affected. Remove the file to switch the repository on again.
+- Set `"enabled": false` in the repository's config. The sweep then skips that repository with the reason `not_enabled`. This holds only while no failed first-run report exists: `run-all` retries a disabled config whose `first-run.txt` starts with `first-run: failed` (a failure at the `config` step on every sweep, a failure at a later step once 3600 seconds have passed since the report was written), and a retry that passes sets `enabled` to `true` again. A report that starts with `first-run: passed` is not retried.
+
+The manual commands of sections 2 to 5 remain valid as a fallback: write the config and approvers file by hand, run `superclaude issue-watch check-config` and `init-state`, create the trigger label with `gh label create`, and approve with the `Approved` field (not a label). Leave `labels.approval` out of the config: the loader rejects it. A hand-written config is left alone by the generator.
+
+> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
 
 ## 1. Pre-flight
 
@@ -50,19 +77,19 @@ The output must name `IronbellyOrg/IronClaude` on github.com. `check-config` onl
 
 ### 1.4 The watcher's own check
 
-The watcher runs on Linux only: `once`, `check-config`, `init-state` and `reset` exit 2 on any other platform. (`status` does not check the platform.) Confirm the command is installed:
+The watcher runs on Linux only: `once`, `check-config`, `init-state`, `reset` and `run-all` exit 2 on any other platform. (`status` and `slo` do not check the platform.) Confirm the command is installed:
 
 ```bash
 superclaude issue-watch --help
 ```
 
-It lists five commands: `once`, `status`, `check-config`, `init-state` and `reset`. Then validate your setup:
+It lists seven commands: `check-config`, `init-state`, `once`, `reset`, `run-all`, `slo` and `status`. `run-all` is the one the cron entry runs on a Coder-template host (section 0.1); the others are the single-repository commands that the hand steps and the checks below use. Then validate your setup:
 
 ```bash
 superclaude issue-watch check-config
 ```
 
-It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is exit 2 and a one-line reason on stderr. The configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
+It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is exit 2 and a one-line reason on stderr. On a hand setup the configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
 
 ## 2. The configuration file
 
@@ -937,16 +964,4 @@ Every item below is run by the owner, except the live test and its record (secti
 
 ## 17. The automatic path (replaces the hand steps of sections 2 to 5)
 
-On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). For every repository Orca knows, the loop does this:
-
-1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` and its approvers file from the defaults file `~/.config/superclaude/issue-watch-defaults.json` (the Project is read from GitHub, and so is the account id of each fixed approver login of the defaults; the generator makes no read of the repository's roster). The generated config holds `"approver_roles": "on"` and `enabled: false`; the generated approvers file holds the fixed logins' ids without the launch account's id, or one comment line when none is left. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2).
-2. Runs the first-run check (config, trigger label, state, dry run, lock test, restart test). The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`.
-3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
-
-To approve an issue, a person who passes the rule of section 3.1 (in the approvers file, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
-
-Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
-
-The manual commands of sections 2 to 5 remain valid as a fallback: write the config and approvers file by hand, run `superclaude issue-watch check-config` and `init-state`, create the trigger label with `gh label create`, and approve with the `Approved` field (not a label). Leave `labels.approval` out of the config: the loader rejects it. A hand-written config is left alone by the generator.
-
-> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
+The text of this section moved to [section 0.1](#01-the-automatic-path), so that the reader meets it before the hand steps. This heading stays so that citations of section 17 still resolve. The 2026-12-01 amendment (issue 949) that this section carried is kept at the end of section 0.1.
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
