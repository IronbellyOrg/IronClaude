# Wake commands for test issue 1230 (by hand, in the coordinator's own session)

Real values read 2026-12-08 16:55 to 16:58Z: stage `research`, level `none` (kept line in launch-prompts.json: `/sc:issue --claim 1230 --pipeline none --stage research`; `pending-list` row: `level_source kept-line`, `ready` true, `claimed_at` 2026-12-08T16:49:08Z). `claim-status`: approval accepted, assignee own, labels ok, edited_since_approval no, state open, Status Research.

APPROVALS=/home/coder/.local/state/superclaude/issue-pipeline/IronClaude-approvals
CLAIM=/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1230   (the claim session's output; do not edit)

## Before the three commands (already run by me, read-only; re-run if you want a fresh read)
- `superclaude issue-pipeline claim-status --repo IronbellyOrg/IronClaude 1230` -> approval accepted, status Research.
- `superclaude issue-pipeline steps-check --next-steps $CLAIM/next-steps.md --stage research --level none` -> `refused:next-steps-chain-mismatch`. Contract line 430: report the refusal to the owner; it does not stop the start, because the brief comes from the Status table and the chain in the file is not run. Likely cause (UNVERIFIED): the file's step 1 is `/sc:research "..." --depth quick`, not the table's `/sc:research` row with `--unattended --report-dir`. Another finding for the record.
- Run: my shell has no bound Run (`run-current` null; 26+ Runs exist). Use the one your own session is bound to (`orca orchestration run-current`; `run-use` if needed, per contract line 102). I do not choose it.

## 1. adopt-create
`superclaude issue-pipeline adopt-create $APPROVALS --issue 1230 --stage research`
Go on only when the result is `created`.

## 2a. Worktree, then 2b. worker-start (contract line 433)
2a. `uv run python ~/.claude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number 1230 --base origin/integration --source $CLAIM`
    It prints the worktree path. (The contract says copy the claim folder in first; the script's `--source` does that.)
2b. `orca orchestration worker-start --worktree path:<the path 2a printed> --agent claude --spec "$(cat /home/coder/workspaces/worktrees/IronClaude/issue-770/.dev/issues/770/live-run/brief-1230-research.txt)"`
    The brief file was built by `superclaude.cli.issue_pipeline.brief.build(1230, 'research')` (level none, no route, no nonce). In it, replace the line `Worktree: path:<existing worktree>` with `Worktree: path:<the path 2a printed>` before passing it. Its only Command line is:
    `/sc:research "issue 1230 @.dev/issues/1230/issue-summary.md" --unattended --report-dir .dev/issues/1230/worker-research`
    Add `--setup skip` only if 2a made a new worktree and the command asks for a setup policy (contract line 295). Never `--retry-of`.

## 3. adopt-mark
When `worker-start` returns ready: read the Dispatch id and Run id from Orca (`orca orchestration worker-list`), never from a file:
`superclaude issue-pipeline adopt-mark $APPROVALS --issue 1230 --stage research --state started --dispatch-id <Dispatch id>`
If the start is not ready: `--state uncertain` (no `--dispatch-id`) and never start again.

## After the worker (not yet)
When `.dev/issues/1230/result.md` appears in the worker's worktree, `pending-list` lists it in `files`. Then, under the grant row:
`superclaude issue-pipeline complete --repo IronbellyOrg/IronClaude --issue 1230 --project-id PVT_kwDODPJUp84Bo16j --run 1796748106 --outcome succeeded --stage research`
(`--run` is the approval event id from the dispatch.json entry: 1796748106.) Then rename `result.md` to `result.done`.
