1d2e17c019156623e95f232e47a482219c23a6e7
Review one task for spec compliance.

Task brief:
## Task 13: Qualify the Coder handoff document

Edit `docs/designs/issue-watcher-zero-setup-coder-handoff.md` at line 13 (qualify "Nothing manual": the owner creates the organization field once, and the coordinator's asks to the person are by design) and line 23 (replace the old five-minute example with the minute schedule read as `* * * * *` on this host, stating that this was read on one host and that no schedule was edited).

Acceptance criteria:
T13.AC1: Line 13 no longer claims that nothing is manual without the qualification.
T13.AC2: Line 23 does not give five minutes as the current cadence, and the host scope of the observation is stated.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 1d2e17c019156623e95f232e47a482219c23a6e7
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/issue-watcher-zero-setup-coder-handoff.md b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
index 70a1969cf..76f3741ad 100644
--- a/docs/designs/issue-watcher-zero-setup-coder-handoff.md
+++ b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
@@ -10,7 +10,7 @@
 | R6 | 515 (https://github.com/IronbellyOrg/Coder/issues/515) | Install `cron`, start the daemon from `startup.sh` at every boot, and make the crontab of section 2 exist exactly once at every boot. |
 | R9 | 516 (https://github.com/IronbellyOrg/Coder/issues/516) | For every project: a `Coordinator` branch, a `Coordinator` worktree and a running coordinator session, checked at boot and on every watcher run (section 4). |
 | R10 | 516 | The watcher's worktree is the `Coordinator` worktree, path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, created by Orca with an agent; its `origin` must equal the repository it serves. |
-| R17 | 516 | Nothing manual. The session is named `COORD-<RepoName>` and starts from the standing prompt of section 5. |
+| R17 | 516 | Nothing manual in the watcher's own setup, with two by-design exceptions: the owner creates the organization issue field `Approved` once, and the coordinator's asks to the person (a go, an approval) are part of the design. The session is named `COORD-<RepoName>` and starts from the standing prompt of section 5. |
 | R20 | none | Open, not verified here: `orca worktree create --branch` suffixes a taken branch name (`Coordinator-2`), so using an existing remote `Coordinator` branch needs a verified method. Reproduction: in a repository that has a remote branch named `Coordinator`, run `orca worktree create --name Coordinator --branch Coordinator --agent claude --prompt "<task>"` and read the branch name with `git -C <path> branch --show-current`; a result other than `Coordinator` reproduces it. IronClaude has no remote `Coordinator` branch (checked with `git ls-remote`), so it takes the create path and is not affected today. |
 | R21 | 515 | Cron's environment is only `PATH=/usr/bin:/bin` and no `~/.aienv`, so the entry sets `PATH` and uses full paths (section 2). |
 
@@ -20,7 +20,8 @@ Tool locations checked on 2026-11-18 and found again on 2026-11-20: `/home/coder
 
 ```cron
 PATH=/home/coder/.local/bin:/usr/local/bin:/usr/bin:/bin
-*/5 * * * * /usr/bin/flock -n /home/coder/.aidev/issue-watch.lock /usr/local/bin/superclaude issue-watch run-all --orca /home/coder/.config/orca/linux-orca-cli-shim/orca >> /home/coder/.aidev/logs/issue-watch.log 2>&1
+# Read 2026-12-03 with `crontab -l` on one host (the schedule below, `* * * * *`, is that host's entry); no schedule was edited.
+* * * * * /usr/bin/flock -n /home/coder/.aidev/issue-watch.lock /usr/local/bin/superclaude issue-watch run-all --orca /home/coder/.config/orca/linux-orca-cli-shim/orca >> /home/coder/.aidev/logs/issue-watch.log 2>&1
 ```
 
 Notes: `flock -n` makes a second entry exit at once while a sweep runs (the loop has its own lock too and exits 75). `--orca` is explicit because the Orca shim is not on cron's `PATH`; `gh` is found through the `PATH` line. `superclaude issue-watch run-all` exists only in a build that contains the zero-setup work: the `/usr/local/bin/superclaude` on this machine on 2026-11-20 does not list `run-all` yet, so the template must install a build that has it.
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
