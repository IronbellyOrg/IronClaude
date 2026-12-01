b1eea57cd5bc798212f0c74dbbfb28682102c0b8

Review one task for spec compliance.

Task brief: ## Task 4: Align the technical reference's repeated lock sentence

Depends on: Task 1

In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, the `Local-commit grant` bullet (line 713, one long line) contains the sentence `A worker that finds `index.lock` in its worktree reports `blocked` with the path (`:45`).` Replace it with a sentence that gives the same four facts as the new WC-9 sub-bullet: the 1, 2, 3, 4 second waits (about 10 seconds), the continue-when-gone rule, the actual path plus age from modification time on `blocked`, and the rule that the worker never deletes, moves or edits the lock. Leave the rest of that line and the other mentions of `WC-9` in the document (lines 190, 320, 712 and 1361) as they are unless they repeat the old immediate-block rule; a search of the file shows `index.lock` appears only on line 713.

Acceptance criteria:
- `grep -n "index.lock" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` shows one hit, on the edited line, and it no longer says `reports `blocked` with the path`.
- The edited sentence names the same wait schedule, bound, path-and-age report and no-mutation rule as `src/superclaude/core/WORKER-CONTRACT.md`.
- No other line of the document changes in this task.

AC ids, in the order of the Acceptance criteria bullets: T4.AC1, T4.AC2, T4.AC3
Global constraints: 
- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.
Start sha: b1eea57cd5bc798212f0c74dbbfb28682102c0b8
Diff against the start snapshot: diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index ed3cd9d70..82665dc82 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -710,7 +710,7 @@ Rows marked "via" in Sections 4.1 to 4.3 rest on a research file and were not re
 1. **Roles.** The contract defines a *worker run* as "a session that received an Orca preamble carrying a Task ID and a Dispatch ID. Only such a session may send lifecycle messages" (`WORKER-CONTRACT.md:11`); every other session is ordinary. The coordinator is "an Orca coordinator session the person opened" that "plans, creates Tasks, starts workers, reads their reports and performs every outward action" (`:69`). Subagents have no identity in the contract: a command's own Agent-tool fan-out "stays as it is" and may not send lifecycle messages (`:60`). NORMATIVE.
 2. **No code identifies a role.** No command, hook or script in the checkout reads a preamble, a Task ID or a Dispatch ID (grep over `src/superclaude/commands` and `hooks/scripts`: no hit, `research/01` B.1). "Person-opened" is a procedural fact, not a runtime property. [CODE-VERIFIED by absence]
 3. **Command-side limits.** Under `--unattended` a command asks no person (WC-2, `:31`), writes one report contract (WC-4, `:32-39`), never calls `worker-start`, `dispatch` or `task-create` (WC-8, `:40`), takes no outward action and no brief can turn one on (WC-9, `:41-45`, decision D4; the one git write a brief may authorize is the worker's end-of-Task local commit, described next), and keeps heartbeats alive (WC-10, `:46`). The mode is selected only by a standalone `--unattended` token (decision D1, `:12-13`); 25 command files carry an `## Unattended mode` section (13 in P1 plus 12 in P2; set pinned by `tests/skills/test_worker_contract.py` `test_p1_command_set_is_complete` `:1457` and `test_p2_command_set_is_complete` `:1569`).
-   - **Local-commit grant (the only git write a brief may authorize; `:42-45`).** Three conditions must hold: (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task; (2) the worker runs alone in its own child worktree created by Orca (WC-11); (3) the command has exited with `worker_status: succeeded`. Procedure (`:43`): the worker reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>`, never uses `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body. A refused or failed commit gives `--outcome failed` with a body whose first sentence reads `worker_status: succeeded; commit not made` and the reason (WC-5, `:59`). A worker that finds `index.lock` in its worktree reports `blocked` with the path (`:45`). Outside the grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote; the coordinator stages `.dev/tasks` (`:44`). The brief slot `Local commit:` is `not authorized` (the template default) or `authorized` followed by the quoted instruction (`:291`, `:302`). Per-task commits inside `/sc:implement` wait for issue #326 (K3) (`:42`). NORMATIVE; no hook enforces any of it (re-read 2026-11-12).
+   - **Local-commit grant (the only git write a brief may authorize; `:42-45`).** Three conditions must hold: (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task; (2) the worker runs alone in its own child worktree created by Orca (WC-11); (3) the command has exited with `worker_status: succeeded`. Procedure (`:43`): the worker reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>`, never uses `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body. A refused or failed commit gives `--outcome failed` with a body whose first sentence reads `worker_status: succeeded; commit not made` and the reason (WC-5, `:59`). A worker that finds `index.lock` in its worktree does not report `blocked` at once: it waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone; if the lock is still there after the fourth wait it reports `blocked` with the lock's actual path and its age from its modification time, and it never deletes, moves or edits the lock (`:46`). Outside the grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote; the coordinator stages `.dev/tasks` (`:44`). The brief slot `Local commit:` is `not authorized` (the template default) or `authorized` followed by the quoted instruction (`:291`, `:302`). Per-task commits inside `/sc:implement` wait for issue #326 (K3) (`:42`). NORMATIVE; no hook enforces any of it (re-read 2026-11-12).
    - **Parallel-safe writes (WC-11, `:47`).** Two workers in one worktree must never write the same file. Default output paths carry a timestamp or the slug the coordinator passes, the coordinator gives every Task its own report directory, and single-owner shared files (for example memory keys overwritten whole) are not written in unattended mode. Workers share the feature worktree only when they write nothing but their own report directory, which goes under `.dev/`. A worker gets its own child worktree (brief slot `Worktree:`, `worker-start --worktree new-child --base-branch <feature branch>`, `:91`, `:293`) when (1) its brief grants local commits, (2) it runs `/sc:implement` and any other writer (another worker, the coordinator, the person, a taken-over terminal or a hook) may write outside `.dev/` in the same worktree during the run, (3) it is a parallel experiment to compare or discard, or (4) its command writes the user index. The coordinator's liveness `stat` reads only the worker's own contract path and report directory. NORMATIVE; pinned only as the phrase "Two workers in one worktree must never write the same file" (`RULE_PHRASES` entry `WC-11`, `tests/skills/test_worker_contract.py:129`); a grep of `*.sh`, `*.py`, `*.json` and `*.js` under `src/superclaude` for `parallel experiment`, `child worktree` and `WC-11` found no file, so no code applies the placement rule (CHECKOUT, [CODE-VERIFIED by absence], 2026-11-12).
 4. **Worker-session limits.** Questions go to the coordinator via the preamble's `ask`, at most once per Task (WC-3, `:53-58`); `worker_done` is sent exactly once from the top-level session (WC-5, `:59`); the worker runs each chained `Command:` by invoking its Skill (WC-7, `:60`); and "never calls `worker-start`, `dispatch` or `task-create`, Orca's low-level dispatch, or `orca-cli` `worktree create --agent` or `agent launch`, at any depth setting" (WC-13, `:62`). The brief guard (`:16-22`) is a worker-session duty with four `guard refused:` cases; no executable implements it, tests pin its wording only (`research/01` B.2, G7). Rule IDs present are WC-2 to WC-15; there is no WC-1.
 5. **Never-as-worker list** (`:23`): `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:swarm-wizard`, plus `/sc:pr-submit` while decision D3 keeps it off workers. Seven entries, pinned by `NEVER_AS_WORKER` (`tests/skills/test_worker_contract.py:382`); advisory, nothing stops a coordinator dispatching one.
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t4-grep.log ---
$ grep -n "index.lock" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md | cut -c1-12
713:   - **L
hits: 1
old sentence still present: 0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t4-diff.log ---
$ git diff --numstat <start> -- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
1	1	docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
changed hunks: 1

Codegraph context
index_state=fresh checked_at=2026-12-01T08:56:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-446 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-446
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. The task edits prose in a Markdown document; no code symbol changed, and Markdown is not indexed, so there are no code dependents.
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
