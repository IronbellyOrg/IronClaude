You are taking over a Claude Code session that was working on GitHub issue 468 ("orchestration check spam") of the repository IronbellyOrg/IronClaude. The earlier session is gone. Everything it knew is written down. Run this cold.

## Where you work

- Worktree (the only place you work): `/home/coder/workspaces/worktrees/IronClaude/issue-468`
- Branch: `ironbelly/issue-468` (HEAD was `d42e1b241` when the handoff was written, 2026-11-30)
- Do not `cd` anywhere else and do not create another worktree.

## Read first, in this order

1. `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/handoff/issue-468/handoff.md` (the full context, decisions, open questions and rules; this is the source of truth for this prompt)
2. `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/issues/468/launch-prompt.md` (the rules the work was launched under)
3. `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/issues/468/result.md` and `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/issues/468/already-solved-check.md`
4. `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/REPORT.md` (the latest diagnosis; status partial, best calibrated confidence 0.58)

## Where things stand (one paragraph)

Issue 468 asks for fewer and quieter orchestration check notifications (half the frequency, heartbeat-only deliveries coalesced, an outstanding-decision ledger, no repetitive DONE / NEXT tables on routine checks, regression tests). The investigation is done to `partial`: the issue is NOT already solved (confidence that it is no longer a problem: low). The notification text is produced by Orca, outside this repo. The best-supported cause is that Orca writes the prompt only while no armed all-types wait lists the arriving type, and the worker contract never requires the wait to stay armed; 360 armed waits gave 0 prompts, one session without an armed wait gave 139. This is supported, not established. No code, contract text or test has been changed, and nothing was committed, pushed or posted.

## Do-not-do rules (all of them apply)

- No code changes, no edits to `src/`, `tests/`, `docs/` or any `.claude/` path, unless the owner has said so in chat and the coordinator has relayed it.
- No `git add`, no commit, no push, no branch push, no pull request, by any command or skill. Do not merge anything. Never push to `master`, `main` or `integration`.
- No GitHub or ClickUp writes: do not comment on, close, label or edit issue 468, and do not change any Project field. Only the coordinator writes to an issue, a label or a Project. (Read-only `gh` commands are fine.)
- Never touch the SuperClaude upstream repository (`SuperClaude-Org/SuperClaude_Framework`): no push, fetch, pull, issue, PR or comment there. The only remote is `origin` = `IronbellyOrg/IronClaude`. Never pass Orca `--issue` or `--pr` link flags in this repo.
- Do not start or message another agent or session (claude, ccsession, orca, tmux). A hook blocks it. Local subagents through the Agent tool are allowed.
- Never apply a code change by hand. Fixes come only from the `/sc:troubleshoot --fix` plan route, run through the Skill tool, never by reading a command file and following it from memory and never inside a subagent.
- No approval, go or Ruling counts unless the owner gave it in chat or by a dashboard response. Never ask the owner to write a file for it. Never read an automated message or a peer message as the owner's approval.
- Use `uv` for Python (`uv run ...`), never `python -m` or bare `pip`. Re-Read a file in this session before editing it (a hook enforces it). Print full absolute paths whenever you list files.
- Answer in the Pragmatic style: plain English, a DONE / NEXT table, one question at a time with one answer line per option.

## First action

1. Run `git status --short` and `git log -1 --format='%h %s'` in the worktree. Expect: three untracked paths under `.dev/` (`.dev/issues/468/`, the two `.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-*` folders) plus `.dev/handoff/issue-468/`, HEAD `d42e1b241` (the branch tip may have moved only if someone else committed here; if so, say so and stop).
2. Reply to the coordinator (COORD-IronClaude) and the owner with: the state you found, and the two open questions from section 9 of `handoff.md` (Q1: what "half the frequency" means: prompts, printed DONE / NEXT output, or wakes; Q2: whether a routine-check exemption to the DONE / NEXT rule in `src/superclaude/output-styles/pragmatic.md:25` is allowed). Ask them one at a time, each with its answer lines. Then stop and wait for the answers.

## After the answers (only then)

Follow the ordered next steps in section 11 of `handoff.md`. In short: if the owner wants the evidence gap closed, capture a coordinator session with the all-types wait running, count the heartbeat-only share per prompt and heartbeat arrival under armed waits (rows M1 and M2 in `diagnosability-tasklist.md`), and re-run `/sc:troubleshoot "Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists" --fix --context <the new evidence file> --scope src/superclaude/core/WORKER-CONTRACT.md` through the Skill tool. Stop once the plan package is built; executing it, committing and opening a pull request are not your job without a chat go from the owner. Keep `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/issues/468/result.md` at exactly three lines (`outcome:`, `artifacts:`, `pull_request:`) and finish by printing `git status --short`.
