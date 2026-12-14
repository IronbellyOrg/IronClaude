# Codegraph grounding for TASK-WF-designSpec-20261212-224813

## Run state

- index_state: fresh (`codegraph_status`: 5295 files, 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-12T22:50:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-777
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-777
- access: mcp (lookup tools listed; none called, because the plan changes one Markdown file and no symbol)
- tokens: none

## Resolved symbols

The plan changes no code symbol. It creates `docs/designs/issue-watcher-chain-map.md` (absent at `origin/integration` 258b94143431ae099a97ab6131aa32bd3b0b9f8f; `git ls-tree` found no `chain-map` or `lifecycle` name in `docs/designs/`, which holds 28 entries there; no open pull request mentions `chain-map`). The symbols the map cites are resolved by the writer at the stamp with `git show` (the source snapshot lists the ones re-read for the design).

## Dependents

Files that read or scan `docs/` and must stay green (read with `git cat-file` at 258b941, all present):

- `tests/docs/test_retired_docs_absent.py`: scans every `docs/**/*.md`, so the new file is scanned for links to retired files.
- `tests/docs/test_tavily_doc_alignment.py`: scans `docs/` for stale Tavily tokens.
- `tests/docs/test_watcher_docs_wording.py` and `tests/docs/test_watcher_runbook_unified.py`: pin other design files; the new file must leave them untouched.
- `tests/skills/test_issue_protocol.py` (reads `docs/designs/issue-watcher-status-pipelines.md` at line 3042 and `docs/designs/sc-issue-claim-pipeline-flag.md` at line 3073) and `tests/skills/test_worker_contract.py` (reads `docs/designs/issue-closeout-coordinator-route.md` at lines 4728 and 6173, and `issue-watcher-status-pipelines.md` at line 4913): those design files stay byte-identical.
- `.markdownlint.json`: the repository markdownlint configuration the new file must satisfy.

The worktree HEAD is 8ba750f631da73649eb2a96c7ad57ed77edd7308, behind `origin/integration` 258b94143431ae099a97ab6131aa32bd3b0b9f8f; the branch is rebased before the checks (design VR-0).

## Pre-check

Read-only, run after the gate passed (Grep, `git cat-file` and Read; no codegraph lookup was needed):

- All 22 repository files the tasks name exist at `origin/integration` 258b94143431ae099a97ab6131aa32bd3b0b9f8f (the three `refs/` files of `sc-issue-protocol`, the five `issue_watch` modules, `issue_pipeline/cli.py`, eight files under `docs/designs/`, `docs/user-guide/commands.md`, `HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `requirements.md` and `gap-coverage-761.md`); zero missing.
- `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md` exists in the worktree (untracked), which the tasks read for rule ids.
- `docs/designs/issue-watcher-chain-map.md` is absent at the stamp and no open pull request mentions `chain-map`.
- Dependents the tasks do not name but that the final check task runs: the four docs tests and two skills tests of the Dependents section above. None is edited by any task.
- Limit: the cited line numbers inside the design (for example `cli.py:1109`) were not re-read here; Task 2 and Task 3 read each one at the stamp before citing it.
