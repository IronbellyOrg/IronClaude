# Codebase context for issue 949 (enrichment, quality_tier: primary)

Sources: `mcp__litellm__augment_code-augment_code_search` on branch integration (one scan), the existing static analysis `.dev/issues/949/analysis/analyze-issue_pipeline.md`, the claim waves read in `src/superclaude/skills/sc-issue-protocol/refs/claim.md:95`-`143`.

- `orca_worktree.py` `cmd_launch` (about line 1739): preflight, publish nonce/pending record, then `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it."` (about line 1825). On failure it unlinks the pending record; on success it records the launch in `worktree.json` and writes `launch-result.json`. `already_launched` returns without calling Orca (idempotence guard).
- `launch.py:145`-`166` `launch_argv`: the watcher's own 12-element `orca agent launch` into the Coordinator worktree; the prompt must match `PROMPT_PATTERN` (built by `build_claim_prompt`).
- `WORKER-CONTRACT.md` "Issue pipeline duties": the none path is `adopt-create` then the script's `worktree` step then `worker-start --worktree path:<printed path> --agent claude --spec <brief>`; "Claims at the other levels launch their own agent ... the coordinator starts no worker for them and no brief has a level slot".
- Prior design records: claim levels `worktree` (plan and wait), `full` (also implements, no commit or push), `full --submit`, `none`; `none` was amended on 2026-11-17 to allow a coordinator handoff (`docs/designs/sc-issue-claim-pipeline-flag.md`).
- An earlier review (`.dev/reviews/orchestrator-tui-alignment-20261113/02-issue-450-watcher.md`, finding W-01) already notes the claim's second agent is not Run-bound, so nothing sweeps or supervises it as a worker.
- Ship gate: governed levels allowed, many hook observations still pending (claim.md:143).

Limits: one scan on pushed code (integration); the worktree has an unpushed copy of the issue folder only. No live reproduction.
