1ab92afc8d49221f60e0e438173f5722ead18a5e
Review one task for spec compliance.

Task brief: ## Task 2: Check the live listing fields (read-only live run)

Depends on: Task 1

Run these read-only Orca commands from the issue's worktree and record only field names and counts, never message bodies and never terminal screens or transcripts: `orca orchestration run-current`, `orca orchestration inbox --json` with a small limit, `orca worktree ps --json`, `orca terminal list --json`, and `orca orchestration worker-list --run <the bound Run>`. This is a live run that is part of the plan and is approved by the owner; it reads metadata of other projects' rows only to count them and never opens their content.

For each listing, write into `./artifacts/live-listing-fields.md` which field identifies the project (expected: `run_id` on inbox messages; worktree path and repo id on worktree and terminal rows), how many rows are own and how many are foreign, and whether the field is reliable. Record the known caveat from the repository's CLAUDE.md: 25 older worktrees still carry the stale project id `github:superclaude-org/superclaude_framework`, so the worktree folder path is the primary filter and the repo id is only a second check. If a command is not available in the executing session, write `not run` for that listing with the reason, and mark the resulting wording as unverified in the file.

Acceptance criteria:
- `./artifacts/live-listing-fields.md` lists, per listing (inbox, worktree ps, terminal list, worker-list), the field used to decide "own project", its reliability, and the own and foreign row counts, or `not run` with a reason.
- The file holds no message body text, no terminal screen text and no transcript text, and the commands run passed no `--issue` or `--pr` flag.
- The file states which filter Task 3 puts in the contract for terminals and worktrees (worktree folder path, repo id, or both) and the fallback for a row without that field (treated as foreign).

AC ids, in the order of the Acceptance criteria bullets: T2.AC1, T2.AC2, T2.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: 1ab92afc8d49221f60e0e438173f5722ead18a5e
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/live-listing-fields.md b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/live-listing-fields.md
new file mode 100644
index 000000000..04c9df377
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/live-listing-fields.md
@@ -0,0 +1,31 @@
+# Live listing fields (Task 2)
+
+Status: **not run**. Every row below says `not run` for the live count, with the reason. Nothing in this file is a live measurement.
+
+## Why it was not run
+
+The session that executes this plan was started by `/sc:issue --claim` at level `full --submit`. Its launch-level guard blocked the first command that named the `orca` CLI ("starting or messaging another agent or session (claude, ccsession, orca, ...)"), before any listing ran. The guard does not tell a read-only listing from a launch. Going around it (a script or another wrapper that calls the CLI) would defeat the launch level, so the five commands were not run and no `--issue` or `--pr` flag was passed anywhere.
+
+## What each listing is expected to carry (from the accuracy check, not re-measured)
+
+Source: `.dev/issues/1094/accuracy-check.md` (rows 2 to 6) and the issue body. These are claims, marked unverified here.
+
+| Listing | Command to run later (read-only) | Field to decide "own project" | Reliability | Own rows | Foreign rows |
+|---|---|---|---|---|---|
+| inbox | `orca orchestration inbox --json` with a small limit | `run_id` on each message (issue claims it is present; not re-inspected) | unverified | not run | not run |
+| worktree ps | `orca worktree ps --json` | canonical worktree path under the project's own worktree folder; repo id only as a second check | path: unverified; repo id: known to be stale for the 25 worktrees created before 2026-11-26 (they still carry `github:superclaude-org/superclaude_framework`, per the repository CLAUDE.md) | not run | not run |
+| terminal list | `orca terminal list --json` | the terminal's worktree path, same filter as worktree ps; the CLI offers `--worktree` to select one worktree | unverified | not run | not run |
+| worker-list | `orca orchestration worker-list --run <the bound Run>` | the `--run` selector itself (live help confirmed `--run` in the accuracy check) | the help text was read live by the accuracy check; no rows listed here | not run | not run |
+| run-current | `orca orchestration run-current` | the bound Run id the inbox filter compares against | not run | not run | not run |
+
+## Filter that Task 3 puts in the contract
+
+- Inbox: keep a message only when its `run_id` equals the bound Run (`run-current`).
+- Terminals, worktrees and prompt-wait rows: keep a row only when its worktree path is under the project's own worktree folder; the repo id may be used only as a second check and never alone, because of the stale ids above.
+- Fallback when a row has no such field or the field cannot be read: the row is treated as foreign and is not read or relayed.
+
+The wording therefore does not depend on the unverified field names: it names the filter by meaning (the bound Run, the project's own worktree folder) and not by a JSON key, so it stays correct if a listing names the field differently.
+
+## To close this gap
+
+A person or the coordinator can run the five commands above from an ordinary session and add the counts here (field names and counts only, no message bodies, no terminal screens). Until then the field names stay unverified.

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
