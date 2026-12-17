# Codegraph grounding for the delta plan (issue 761, third baseline)

## Run state

- index_state: fresh (codegraph_status at 2026-12-01T07:26:50Z: 4427 files, 62924 nodes, 184562 edges, latest file indexed 2026-11-30T22:36:47Z, 0 added, 0 modified, 0 removed)
- access: mcp
- checked_at: 2026-12-01T07:26:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-761
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-761
- note: the index covers the checkout at 44e877319 (the branch HEAD today). The tasks of this plan edit one markdown draft and read code and docs at the pins through git; Task 1 fast-forwards the branch to pin 2, after which the index no longer covers HEAD. Graph rows are leads only and every read at a pin uses `git show`, `git grep`, `git diff` and `git blame`.

## Resolved symbols

The source names files, not symbols. The files it names are paths in the repository and in the old plan's package: the draft `.dev/issues/761/gap-coverage-761.draft.md`, the old plan's `artifacts/` files (`section-hashes.sh`, `draft-hashes.txt`, `change-feed.md`, `changed-cited-files.tsv`, `evidence-891.md`, `evidence-698.md`, `evidence-other.md`, `new-sources-screen.md`, `register-recompare.tsv`, `owner-addition-mc05.md`, `t15-stop-cited-paths-moved.md`) and the 23 moved cited paths listed in `t15-stop-cited-paths-moved.md` (all in `src/superclaude/`, `docs/` and `tests/`). No symbol of product code is changed by any task.

## Dependents

No product code is edited. The dependents of the old plan's artifacts are the tasks that copy them (Task 1) and the tasks that read the copies: Tasks 2 to 11 read `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`, `./artifacts/section-hashes.sh` and the evidence files; Tasks 8 to 11 carry out Tasks 16 to 19 of the old plan by reading the old plan file `TASK-WF-revisionRequest2-20261130-223045.md` lines 255 to 314.

## Pre-check

Read at 2026-12-01T07:36Z with Bash `test -f`, `grep -n` and `git cat-file -t` (no codegraph call needed: the tasks name files and line ranges of documents, not symbols).

- Files named by Task 1 exist in the old plan's `artifacts/` folder: `section-hashes.sh`, `draft-hashes.txt`, `change-feed.md`, `changed-cited-files.tsv`, `evidence-891.md`, `evidence-698.md`, `evidence-other.md`, `new-sources-screen.md`, `register-recompare.tsv`, `owner-addition-mc05.md`, `t15-stop-cited-paths-moved.md` (11 of 11).
- The old plan file `TASK-WF-revisionRequest2-20261130-223045.md` has 314 lines; `## Task 16:` is at line 255, `## Task 17:` at 269, `## Task 18:` at 283 and `## Task 19:` at 299, so the line ranges 255 to 267, 269 to 281, 283 to 297 and 299 to 314 that Tasks 8 to 11 name match their tasks.
- Pin 1 `02076ed80ce47ac078d15bfacec47827b6722953` and `a84c7af6f6fe8a329fb7b73c002e93ccd903abe4` (origin/integration when the plan was written) both resolve to commits.
- Dependents of the touched files that no task names: none found; the old plan's package is only read and copied from.
- Gate (quick): frontmatter keys present, slug equals the directory name, 11 tasks each with `Acceptance criteria:`, no checkbox or numbered lines, no template placeholders or comment left.
