b69d3c57ad3aeefeadc1976d80c44e92cccb101e
Review one task for spec compliance.

Task brief: Task 4 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 70 to 80; read them there). Task 4: "Rewrite the section 8 lead-in and the section 16 rollout checklist to a run-all-first order". Body, verbatim: In `docs/designs/issue-watcher-setup.md`, rewrite the lead-in of section 8 ("Before cron", line 340: "Do not set `enabled` to `true` until every item below is done") and the section 16 checklist (line 896) so the owner's list starts with the automatic path in this order: the live-test record owner check (line 903) first, because the cron line of the handoff runs a real `run-all` every minute and a passing first run enables a new configuration and starts its real child in the same sweep (`src/superclaude/cli/issue_watch/dispatch.py` lines 427 to 474); then `run-all --dry-run`, which writes no configuration and no `first-run.txt`; then keep the kill switch at hand; then install the cron entry for `run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line); then read `first-run.txt` once the first real sweep has written it; and only then the hand-path fallback items (configuration, approvers, labels, `init-state`, shadow run, lock test, restart test, staleness alert). Under option (b) the live-test record item says what `./artifacts/option-b-rule.md` says the code checks. Use plain bullets. (The line numbers in that text are from before the runbook grew; the real section 8 lead-in is at `docs/designs/issue-watcher-setup.md` line 367 and section 16 starts at line 949 of the pre-edit file.)
AC ids, in source order (verbatim):
- T4.AC1: Section 16 names `run-all`, the first-run check and `<state dir>/first-run.txt`, and its hand-path items still point to the anchors `#1-pre-flight`, `#3-the-approvers-file`, `#4-label-setup`, `#5-create-the-state-and-re-approve-earlier-issues`, `#7-shadow-rollout`, `#82-two-process-lock-test`, `#83-the-state-directory-survives-a-restart` and `#84-the-staleness-alert`, each of which still exists in the file.
- T4.AC2: The section 8 lead-in no longer says `enabled` waits for every hand item when the automatic path is used.
- T4.AC3: In section 16 the items run in this order: the live-test record item, then the `run-all --dry-run` item, then the cron-install item, then the item that reads `first-run.txt`.
- T4.AC4: `docs/designs/issue-watcher-zero-setup-coder-handoff.md` is read for the cron line and not edited by this task.
Facts for the reviewer. (1) Decision 2 is option (a): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md` line 15 reads `decision-2-option: a`, so the option (b) sentence of the task body does not apply. (2) The cron line of the handoff is at `docs/designs/issue-watcher-zero-setup-coder-handoff.md` line 24 (`* * * * * /usr/bin/flock -n ... superclaude issue-watch run-all --orca ...`), with no `--dry-run`. (3) `src/superclaude/cli/issue_watch/dispatch.py` lines 417 to 423 show a dry run only records `would_generate` and writes nothing; lines 427 to 474 show a generated config goes through `first_run`, is re-read, passes `_precheck` and starts its child in the same sweep. (4) The first line of a first-run report is `first-run: passed` or `first-run: failed <step>: <reason>` (`src/superclaude/cli/issue_watch/first_run.py` lines 213 to 217). (5) An in-file anchor check was run: `uv run python -I /tmp/impl823/anchors.py docs/designs/issue-watcher-setup.md` printed "22 in-file anchor links, 17 distinct, 0 unresolved" and "required anchors missing: []". `git status` shows `docs/designs/issue-watcher-zero-setup-coder-handoff.md` unchanged. (6) T3 (earlier, already reviewed) added section 0.1 and the on/off text; judge only the T4 diff below.
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named in the task brief (read them there, and the runbook-file rule of its scope bullet; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: b69d3c57ad3aeefeadc1976d80c44e92cccb101e
Diff against the start snapshot: Touched file of this task: `docs/designs/issue-watcher-setup.md` (the section 8 lead-in at line 367 and section 16 from line 949; read the real file from disk). The diff, verbatim from `git diff b69d3c57ad3aeefeadc1976d80c44e92cccb101e -- docs/designs/issue-watcher-setup.md`:

diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index f7527ac38..22f7d72bc 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -364,7 +364,7 @@ When the 24 hours are up and the lines match your expectation, you may remove `-
 
 ## 8. Before cron
 
-Section 7 ends with a shadow run that decides the way you expect. Do not set `enabled` to `true` until every item below is done, in this order. The commands in sections 8 to 13 use the default state directory `~/.local/state/superclaude/issue-watch`. If you set `state_dir` in the configuration file, use that path instead (`check-config` prints it). If your configuration file is not at the default path, add `--config <path>` to every `superclaude issue-watch` command.
+Section 7 ends with a shadow run that decides the way you expect. This section is the hand path. On a Coder-template host `run-all` sets `enabled` to `true` itself after the first-run check ([section 0.1](#01-the-automatic-path)), so the items below are not a gate for it; the one owner check that stays is the live-test record (section 8.5), which you read once before the cron entry is installed. When you set a repository up by hand, do not set `enabled` to `true` until every item below is done, in this order. The commands in sections 8 to 13 use the default state directory `~/.local/state/superclaude/issue-watch`. If you set `state_dir` in the configuration file, use that path instead (`check-config` prints it). If your configuration file is not at the default path, add `--config <path>` to every `superclaude issue-watch` command.
 
 ### 8.1 Review the shadow run
 
@@ -948,19 +948,25 @@ None of these is built by this work.
 
 ## 16. Rollout checklist
 
-Every item below is run by the owner, except the live test and its record (sections 14.1 and 8.5), which an agent runs on your go; nothing in the implementation runs any of it.
+On a Coder-template host the first five items below are the whole list: the cron entry runs `superclaude issue-watch run-all`, which sets each repository up and switches it on after its first-run check ([section 0.1](#01-the-automatic-path)). The items after them are the hand-path fallback, for a host without the template or for one repository you set up yourself. You run these items; the live test and its record (sections 14.1 and 8.5) are run by an agent on your go, and nothing in the implementation runs any of it.
+
+- Owner check, once, before anything runs on a timer: read the live-test record ([section 8.5](#85-the-live-test-record)). The agent that runs the [live test (section 14.1)](#141-the-live-test-follow-up-fu-1) with the [capture sheet (section 14.1.1)](#1411-capture-sheet) writes the record, which is then committed; the agent also replaces the fixtures with the [captured replies (section 14.1.1)](#1411-capture-sheet), and `uv run pytest tests/issue_watch/` must pass, as the [live-test gate (section 14.1)](#141-the-live-test-follow-up-fu-1) requires. The first-run check does not read the record, so this check is yours.
+- Check the host with `superclaude issue-watch run-all --dry-run`. It lists what the sweep would do and writes no configuration and no `first-run.txt`.
+- Keep the [kill switch (section 9)](#9-the-kill-switch) at hand: create `DISABLED` in the repository's state directory to stop it from starting anything.
+- Install the cron entry for `superclaude issue-watch run-all` (the line is in `docs/designs/issue-watcher-zero-setup-coder-handoff.md`). A passing first-run check switches a repository on and the same sweep starts its first real cycle, which is why the items above come first.
+- Read `<state dir>/first-run.txt` once the first real sweep has written it. A first line of `first-run: passed` means the repository is enabled; `first-run: failed <step>: <reason>` leaves it off and names the step ([section 0.1](#01-the-automatic-path)).
+
+Hand-path fallback, in this order:
 
 - Complete the [pre-flight checks (section 1)](#1-pre-flight).
 - Create the [configuration (section 2)](#2-the-configuration-file) with `enabled: false`.
 - Prepare the [approvers file (section 3)](#3-the-approvers-file), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
-- Perform the [live test (section 14.1)](#141-the-live-test-follow-up-fu-1) using the [capture sheet (section 14.1.1)](#1411-capture-sheet), then have the agent that ran the test write the [live-test record (section 8.5)](#85-the-live-test-record), and commit it.
-- Replace the fixtures with the [captured replies (section 14.1.1)](#1411-capture-sheet) and confirm `uv run pytest tests/issue_watch/` passes, as required by the [live-test gate (section 14.1)](#141-the-live-test-follow-up-fu-1).
 - Complete the [24-hour shadow run (section 7)](#7-shadow-rollout) and [review it (section 8.1)](#81-review-the-shadow-run).
 - Pass the [two-process lock test (section 8.2)](#82-two-process-lock-test).
 - Pass the [state-directory restart test (section 8.3)](#83-the-state-directory-survives-a-restart).
 - Verify the [staleness alert (section 8.4)](#84-the-staleness-alert).
 - Only then [set `enabled` to `true` (section 8.6)](#86-set-enabled).
-- Install the [cron entry (section 8.7)](#87-install-the-cron-entry-fu-2).
+- Install the [cron entry for `once` (section 8.7)](#87-install-the-cron-entry-fu-2).
 
 ## 17. The automatic path (replaces the hand steps of sections 2 to 5)
 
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
