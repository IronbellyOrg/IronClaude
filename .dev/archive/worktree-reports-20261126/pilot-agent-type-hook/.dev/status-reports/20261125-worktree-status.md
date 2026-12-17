# Worktree status: pilot-agent-type-hook (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook
Branch: `ironbelly/pilot-agent-type-hook`

Session logs used (all in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-agent-type-hook/):
- `a5348f0b-b1c5-40af-8338-8e7194fc772e.jsonl` (13:48, this status-scout session; only the pasted task, no work yet)
- `3118d920-2f38-45e7-865e-75294328a0d1.jsonl` (12:11, the pilot worker session; the real work)
- `589ab41c-f46e-46fe-a531-7cbc63e71960.jsonl` (04:45, a short live test run started by the pilot worker)

## What this worktree is for

A pilot for issue 769 (IronbellyOrg/IronClaude, "Trim Startup token costs"). The pilot tests one idea: the SubagentStart hook (`src/superclaude/hooks/scripts/freshness-subagent-start.sh`) prints a ~5,008-byte policy copy that many subagents already get through their `~/.claude/CLAUDE.md` import. Can the hook skip that duplicate safely? The brief came from the Coordinator worktree files `.dev/issues/769/decisions.md` and `.dev/issues/757/worker-brainstorm/startup-trim/`. Hard rule in the brief: no Opus anywhere, no edits to real config or real files under `src/`.

## What was done

- Session 589ab41c: one live `claude -p --model sonnet` run launched five subagents (general-purpose, Explore, Plan, confidence-calibrator, rf-qa). All five replied "ok". Their SubagentStart payloads were logged.
- Session 3118d920 (from its final message and the result file):
  - Live payloads show `agent_type` arrives as written (`general-purpose` included), with `session_id`, `transcript_path`, `cwd`, `prompt_id`, `agent_id`, `hook_event_name`.
  - The real script printed the full policy copy for all five types.
  - Wrote a proposed script and patch that skip the copy only when the subagent certainly loads the `~/.claude/CLAUDE.md` import. Any doubt prints the copy.
  - Wrote 35 tests; all pass on the proposed script. Against today's script exactly the 5 "skip" cases fail, so the tests tell the two scripts apart.
  - Every request was served by `claude-sonnet-5-5`; no Opus.
  - The real script was not changed.
- Result write-up: /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/issues/769/pilot-agent-type-hook-result.md
- Scratch folder: /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/ (patch, new/orig script, test file, raw outputs).

## In progress

Nothing running. The pilot worker stopped as instructed. The patch and tests exist only as scratch files; none is in `src/` or `tests/`.

## Open decisions (owner's)

1. Adopt the patch as the design in the hook pull request? The worker recommends yes.
2. Raise the hook's 1-second timeout? The worker would raise it. If not, Explore and Plan can lose the policy copy under load.

## Open questions

- Absent, empty or odd `agent_type` values were only tested with fixtures, never seen live.
- Not tested: project-level agents (`<cwd>/.claude/agents/`), plugin agents, and `--agent` agents. They get the full copy under the proposed rule, so they lose nothing and save nothing.
- The Claude Code docs page was read only to character 100,000 of 293,608; the payload fields are confirmed by the live run, not the docs.

## Last recommendation per session

- 3118d920: Use the patch in the hook pull request; move the test file into `tests/hooks/` keeping the existing two tests, and add a pgrep-warning test; decide the timeout separately (the result file adds the pgrep-warning test, the final chat message does not).
- 589ab41c: none (a test run; its last reply was "NEXT: None").
- a5348f0b: none (this scout task).

## Blockers

None found. One risk: under heavy load (load average 272 during the live run) the real hook was cancelled for Explore and Plan (`hook_cancelled` in their transcripts), so those two got no policy at all. The proposed rule cannot fix that.

## Git state

- `git status -sb`: branch `ironbelly/pilot-agent-type-hook`, no upstream configured; no modified or staged files.
- Untracked: `.dev/eval-workspaces/769-pilot-agent-type-hook/` and `.dev/issues/769/` (per repo rule these belong staged with `git add .dev/tasks`-style tracking only if under `.dev/tasks/`; they were not staged here).
- Unpushed commits: cannot be counted, because the branch has no upstream. HEAD is `4e35750e7` (fix: make integration the base branch everywhere master was assumed, #824), the same commit as the base; no commits of its own were seen in the last five log lines.
- This report adds one more untracked file under `.dev/status-reports/`.
