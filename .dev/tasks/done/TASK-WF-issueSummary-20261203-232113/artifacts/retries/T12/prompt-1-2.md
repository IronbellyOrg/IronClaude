HEAD
Review one task for spec compliance.

Task brief: ## Task 12: Update the watcher docs and write the migration runbook

Depends on: Task 7, Task 8, Task 9, Task 10, Task 11

In `docs/designs/issue-watcher-setup.md`: add the `approvers_source` row to the config key table (next to the `approvers_file` row, line 97) and state that exactly one of the two is given; rewrite section 3 (the approvers file, from line 110) to describe source mode, the stale limit and the cached copy; update section 3.3 (the `check-config` lines, line 163) with the three new lines; add rows for `approvers_unreadable` and the `approvers_stale` warning to the reason tables (the `approvers_invalid` row is at line 514) and note the `approvers_commit` audit field; update the generator text (section 17, lines 900-924) for `approvers_source` and the two new skip reasons. Update the sentences that the new source makes false in `docs/designs/issue-watcher.md` (17 lines name the approvers file), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (2 lines), `docs/user-guide/cli-groups.md` (1 line), and review `docs/designs/issue-pipeline-fu1.md` (7 lines) and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (2 lines), editing only a sentence the change makes false. Add a section "Move a project to approvers_source" to `docs/designs/issue-watcher-setup.md` as the migration runbook with exact commands, in this order: the list files and CODEOWNERS are merged on the trusted branch; the owner runs the PUT or POST commands in `./artifacts/t11-owner-commands.md` (MF-1, N1); each project's config swaps `approvers_file` for `approvers_source`; `superclaude issue-watch check-config --config <file>` is run; one live cycle shows an approval from a listed account accepted and one from an unlisted account refused; a test pull request that changes a list file is shown to be refused without the code owner's review; the old `~/.config/superclaude/issue-watch.d/<Project>-approvers.txt` files are renamed with a dated `.retired` suffix, backups kept, never deleted; the rollback (put `approvers_file` back) is written out.

Acceptance criteria:
- T12.AC1: Every edit above is present, and the runbook section names the live checks of issue 900's "Done when" with the exact command for each.
- T12.AC2: `grep -n "approvers_source" docs/designs/issue-watcher-setup.md` shows the config row, section 3, section 3.3, the reason tables, the generator text and the runbook.
- T12.AC3: No doc still says the generator writes `<name>-approvers.txt` or skips with `approvers_file_exists`.
Global constraints: ## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.
Start sha: HEAD
Diff against the start snapshot: the full diff (git diff against the start snapshot, then new files in full, then the Codegraph context block) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/review-input/T12-diff-1-2.md; read all of it
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T12.AC1 at=docs/designs/issue-watcher-setup.md:255-259 anchor=src/superclaude/cli/issue_watch/cli.py:160 chk=n,y,n,n family=runbook-step5-status fix=replace the status command with a read of the newest decision and cycle lines of audit.jsonl first=A1 origin=new: step 5 said status shows the cycle line with approvers_commit; it does not.
F1.2 sev=blocking trigger=B1 ac=T12.AC1 at=docs/designs/issue-watcher-setup.md:261-266 anchor="exact command for each" chk=y,n,n,n family=runbook-missing-commands fix=add the commands that create the test pull request first=A1 origin=new: step 6 had no command to create the test pull request.
F1.3 sev=blocking trigger=B1 ac=T12.AC2 at=docs/designs/issue-watcher-setup.md:581 anchor="the reason tables" chk=y,n,n,n family=ac2-reason-table-key fix=name approvers_source in the reason-table rows first=A1 origin=new: no reason-table line named the key.
F1.4 sev=blocking trigger=B2 ac=scope at=docs/designs/issue-watcher-setup.md:221 anchor=src/superclaude/cli/issue_watch/first_run.py:287 chk=n,y,n,n family=first-run-read-count fix=say the first-run check reads the list three times first=A1 origin=new: it said the first-run check reads once per run.
Saved-probe re-check hit locations (may be empty): (empty)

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
