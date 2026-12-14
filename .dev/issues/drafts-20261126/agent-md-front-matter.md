## What was tried

`src/superclaude/commands/agent.md` starts with `name: sc:agent` on line 1 and has no opening `---` line, so its front matter is malformed. The closing `---` is present. Other command files, for example `sweep.md`, start with `---`. This was found by a worktree audit that was deleted, and rechecked on 2026-11-26 on `origin/integration` and `origin/master`: both are the same. Nothing has been changed. No issue existed for it.

## Relevant files and links

- `src/superclaude/commands/agent.md` (line 1).
- Last changed by commits `89df2c110` and `c6e72825b`.
- Reference command with correct front matter: `src/superclaude/commands/sweep.md`.

## Done when

`agent.md` has a valid opening `---`, the `/sc:agent` command still loads under the same name in Claude Code, and a test or check fails if a command file in `src/superclaude/commands/` lacks its opening `---`.

## Pick-up note

Adding the opening line may change how Claude Code names the command, because without front matter Claude Code takes the name from the file name. Test in a throwaway session before changing the file: run `/sc:agent` before and after and compare. Edit `src/superclaude/commands/`, then run `make sync-dev`; never stage the `.claude/` copy.
