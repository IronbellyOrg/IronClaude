# Worktree status: pilot-listing-cap (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/pilot-listing-cap
Branch: ironbelly/pilot-listing-cap (HEAD 4e35750e716ae01fc657b44362629a95e7f8061f, same commit as the base it was cut from)

## Sources
Only two session logs exist for this worktree (not three), in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-listing-cap/:
- e637172a-aabf-46e0-87d5-d1a396de86fc.jsonl (387 lines, last modified 12:11): the pilot worker session that did the work.
- 61569583-f6a2-4075-8c2f-62b6f45a2084.jsonl (58 lines, modified 13:49): this status-scout session itself; it did no project work.
I also read the pilot's result file (see below) to confirm the log's claims.

## What this worktree is for
A throwaway pilot for issue 769 (IronbellyOrg/IronClaude, "Trim Startup token costs"). Pilot name: pilot-listing-cap. It tests three questions about Claude Code's skills listing, on Sonnet only (no Opus): (1) does `skillListingBudgetFraction: 0.006` shrink the listing; (2) does `skillOverrides` "name-only" work for the 46 `bmad-*` skills; (3) does `skillOverrides` "user-invocable-only" still let the model call a skill by exact name.

## What was done (session e637172a)
Result file written: /home/coder/workspaces/worktrees/IronClaude/pilot-listing-cap/.dev/issues/769/pilot-listing-cap-result.md. Scripts, settings files and raw output: /home/coder/workspaces/worktrees/IronClaude/pilot-listing-cap/.dev/eval-workspaces/769-pilot-listing-cap/. Served model on every run: claude-sonnet-5-5. Claude Code 2.1.332.
- Cap 0.006: listing 30,153 -> 18,155 characters (60.2 percent). No names lost (200 of 200), all 20 most-called entries kept descriptions. First-request input down 3,713 tokens (same in two pairs). `/sc:brainstorm` still loaded its protocol.
- BMad name-only: 46 exact names accepted, but the listing stays 30,152 characters (the freed room went to 7 other entries). Globs (`bmad-*`) have no effect. Cap plus name-only equals cap alone.
- Lazy loading: `user-invocable-only` and `off` both make the exact-name Skill call fail ("Skill confidence-check is disabled for model invocation in skillOverrides settings"), and also block a command loading its own protocol. Only `name-only` keeps it callable, and it does not shrink the listing.

## In progress
Nothing. The pilot worker finished and stopped.

## Open decisions (owner's)
- Whether to ship the 0.006 cap through the installer (the pilot recommends yes).
- Whether to drop the BMad name-only step (the pilot recommends yes: it saves nothing).

## Open questions
- Not tested: one command calling another command with the Skill tool under the cap (only command -> protocol skill was tested).
- NOT RUN: the corrected-fraction repeat and `SLASH_COMMAND_TOOL_CHAR_BUDGET` (not needed, first try was in range).
- Unexplained: absolute start-up tokens drifted (100,471 early vs about 93,300 later). The pilot suspects the codegraph server disconnected mid-pilot; UNVERIFIED. The 3,713 saving held in both adjacent pairs.

## Last recommendation in each session
- e637172a: Ship the 0.006 cap through the installer and drop the BMad name-only step; before shipping, test one command-calls-command Skill call under the cap.
- 61569583: none (this scout session; no recommendation made before this report).

## Blockers
None found. The pilot's rules forbade commit, push, PR, Orca link flags and edits outside its scratch folder, and it kept to them per its own report.

## Git state
- `git status -sb`: on ironbelly/pilot-listing-cap, no upstream configured. Untracked: .dev/eval-workspaces/769-pilot-listing-cap/ and .dev/issues/769/. No modified or staged files. This report adds .dev/status-reports/ as a further untracked folder.
- Ignored but present: .codegraph/, .venv/ (created by `uv run` during the pilot), uv.lock.
- Unpushed commits: none of its own (HEAD equals the commit the branch was cut from, 4e35750e7). The branch has no upstream and `git ls-remote --heads origin ironbelly/pilot-listing-cap` returned nothing, so the branch itself is not on the remote.
- Per repo rule, `.dev/tasks/` must be staged; the untracked .dev/issues/769/ and eval-workspaces folders are not under it and nothing has been staged or committed.
