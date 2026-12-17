# Worktree status: pilot-artifact-switch (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/pilot-artifact-switch
Branch: ironbelly/pilot-artifact-switch (no upstream configured)

## Session logs used
Directory: /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-artifact-switch/
Only two logs exist, not three.
1. e12b2c94-7e7c-4d97-86b8-e2ad3696a0ea.jsonl (last modified 12:11): the pilot worker session, the one that did the work.
2. f5ceba68-ec1c-4457-ac60-f1598aacd365.jsonl (last modified 13:48): this status-scout session. Its only content is the scout task itself, so it has nothing to report.

## What this worktree is for
A pilot for issue 769 ("Trim Startup token costs", IronbellyOrg/IronClaude). The pilot tests one saving: turning off the three Artifact tools (Artifact, ArtifactComments, ArtifactData) with the `enableArtifact` setting, or with a `disallowedTools` line in a subagent file. Instructions came from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/decisions.md and the startup-trim findings under issue 757.

## What was done (session e12b2c94)
Tests A to D were run, in interactive tmux sessions on Sonnet (served model claude-sonnet-5-5, no Opus). A passed only in an interactive session.
- B: `enableArtifact` false removed all three tools from the main session and from a general-purpose subagent. Saving 15,531 tokens (121,680 down to 106,149).
- C: `disallowedTools: Artifact, ArtifactComments, ArtifactData` in a custom subagent removed them from that subagent only. A general-purpose subagent in the same session kept them. Saving 15,766 tokens (84,148 down to 68,382). Adding `Skill` to the line removed the skills listing from the subagent (30,070 characters down to 0, about 11,000 tokens).
- D: a normal session afterwards had the three tools again.
- Both savings are close to the 16,219-token median in the breakdown.
- Result file: /home/coder/workspaces/worktrees/IronClaude/pilot-artifact-switch/.dev/issues/769/pilot-artifact-switch-result.md
- Scratch folder: /home/coder/workspaces/worktrees/IronClaude/pilot-artifact-switch/.dev/eval-workspaces/769-pilot-artifact-switch/ (raw, scripts, settings-noartifact.json)

## In progress
Nothing. The worker stopped as instructed.

## Open decisions
- Whether to ship both levers (the worker recommends yes). Nobody has recorded an answer.
- Who changes the plan's live test for `enableArtifact` to interactive-only. Headless `claude -p` sessions never carry the three tools, so a headless test gives a false pass.

## Open questions
- The setting inside ~/.claude/settings.json itself was not tested (the pilot rules forbade editing it). The installer's own test should check that location.
- Each result is one run only. The main session's tool count varied between runs without the setting (77, then 52).
- The 18,706-token skills difference is unreliable (the two sessions loaded different numbers of tools). The 30,070-character figure is the one to trust.
- `--settings` was passed as a file with the same JSON, not inline.

## Last recommendation per session
- e12b2c94: Ship both levers, and make the plan's live test for `enableArtifact` interactive only. The installer's own test should check ~/.claude/settings.json.
- f5ceba68: none (the scout task itself).

## Blockers
None found.

## Git state (checked 2026-11-25)
- Branch ironbelly/pilot-artifact-switch has no upstream, so there are no pushed or unpushed commit counts to compare. HEAD is 4e35750e7 ("fix: make integration the base branch everywhere master was assumed (#824)"), the same commit as the recent history, with no pilot commit on top.
- git status: no modified tracked files. Two untracked folders: .dev/eval-workspaces/769-pilot-artifact-switch/ and .dev/issues/769/.
- Per the user's rule, .dev/tasks/ is always staged; these two folders are under .dev/ but not .dev/tasks/, so staging is the owner's call. Nothing is staged or committed.
- The worker noted `uv run` created a .venv/ in the worktree (gitignored).
- This report file is also untracked.
