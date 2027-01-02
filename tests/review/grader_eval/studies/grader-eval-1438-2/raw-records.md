# Generated records kept out of git

Owner rule of 2026-12-23: generated logs and evidence files over 1000 lines stay out of git.

| File | Lines | sha256 | Where it is |
|---|---|---|---|
| `scores.json` | 4532 | `ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1` | `.dev/evidence/issue-1438/scores.json` inside `.dev/archive/worktree-backups-20261225/issue-1438-untracked.tgz` in the Coordinator worktree (a local file, not committed) |

It is computed from the `results.jsonl` in this folder (sha256 `98c6080e6e683b542a60d1b8d144e0a779759cde5a36be965fc04d847674972e`) and can be made again with `uv run superclaude review grader-eval score`, which gave the same bytes when run twice.

The raw call files are under `.dev/evals/grader-eval-1438/grader-eval-1438-2/` inside the same archive, `.dev/archive/worktree-backups-20261225/issue-1438-untracked.tgz` in the Coordinator worktree (a local file, not committed).
