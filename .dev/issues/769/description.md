# Description given to /sc:issue --create

Command given by the owner: `/sc:issue --create "Trim Startup token costs" --mode feature`, with the instruction "put all of your findings and recommendations into the body of the issue". Quick depth (default). `--type` not given.

## Full context

Every Claude Code session in this fleet (12,753 transcripts measured on 2026-11-24, 299,350 real turns) pays for a start-up context before the first user word: a median of about 75,000 tokens, which is 26.3 percent of the whole bill. Cutting 10,000 tokens from it saves about 3.6 percent of the bill. The owner asked for the start-up context to be broken down and ranked, for the five largest parts to be brainstormed one by one (preference: more tokens if it means less risk), and for all findings to go into this issue.

Ranked parts (fleet mean tokens per session, share of the whole bill if removed entirely):

1. Artifact tools (harness-added: Artifact, ArtifactComments, ArtifactData): 7,912 tokens, 3.15 percent.
2. Project `CLAUDE.md` (27,339 characters): 6,521 tokens, 2.15 percent.
3. Our skills listing entries: 4,952 tokens, 1.85 percent.
4. User `~/.claude/CLAUDE.md` (and the Bash policy sent twice to subagents): 4,805 tokens, 1.61 percent.
5. Custom agent prompt bodies (subagents only): 4,478 tokens, 1.83 percent.

Combined result of the five proposals, without double counting: SAFE set 2.38 percent of the bill (1.99 percent if the next install of the core `CLAUDE.md` is untrimmed), GATED set a further 3.61 percent, total 5.99 percent. The full findings, per-part proposals, risks, tests, rollback and the owner decisions are in the issue body and in `evidence.md` of this folder. Source reports live in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/` and `.../token-research/`.
