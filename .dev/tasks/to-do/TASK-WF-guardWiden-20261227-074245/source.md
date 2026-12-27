# Two additions to the coordinator project guard (issue 1968)

Coordinator message msg_e207c62995c2 (2026-12-27), from Decide run 20261227T074224Z-jev-guard-1790-1666:

- Do not use Jev. In the same pull request widen the fixed rules: re-read bash -c, sh -c, eval and ssh strings, add the missing spelled-out commands, and refuse unreadable wrapped commands that mention orca, GitHub writes, session logs or another project, each with a refuse test and an allow test.
- Do not set onFailure. Make every internal error and deadline in the script a refusal in coordinator sessions only, with a test, and write the remaining gap (crash before that code, outer timeout) in WC-19.

Missing commands, from section 2 of the research report (/home/coder/workspaces/worktrees/IronClaude/issue-1968-jev/.dev/research/jev-coordinator-guard-20261227/jev-in-the-coordinator-guard.md): worktree create --agent, terminal create, agent launch, dispatch, orchestration send, gh pr writes, gh api graphql mutations, and the text given to bash -c, sh -c, eval or ssh.
