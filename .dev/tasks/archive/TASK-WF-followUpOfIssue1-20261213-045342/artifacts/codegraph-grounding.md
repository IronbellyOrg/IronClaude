# Codegraph grounding: TASK-WF-followUpOfIssue1-20261213-045342

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed"; one note: 16792 references pending resolution from an interrupted index run, so caller edges can be missing)
- checked_at: 2026-12-13T04:53:42Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078-fu
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078-fu
- access: mcp (lookup tools listed)
- tokens: graph:stale is not set; most of the change is Markdown, which codegraph does not index (Grep and Read are the floor for it)

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md`: Markdown, read directly. WC-3 lines 55-66 (Scope bullet with "Relay limit" at line 61, Recording bullet at line 64), "Governed work agent" definition at line 23, freeze section "### After an `/sc:implement` stop" at lines 341-365, section 4 issue-pipeline duties at lines 431-474.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: Markdown template, 14 blocks (`common` at line 13 is rendered in every launch prompt).
- `render_prompt` (function) in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:866`: assembles the prompt from the blocks; one caller `cmd_prompt` at `orca_worktree.py:937`. Not changed.
- `build` in `src/superclaude/cli/issue_pipeline/brief.py`: builds the governed brief from `templates/worker-brief.txt`; not changed by this plan.
- Tests: `tests/skills/test_confirmation_channels.py` (pins the contract, qa.md, ledger.md), `tests/skills/test_issue_protocol.py` (`LAUNCH_BLOCKS` fixes the 14 block names; `test_r23_*` forbids `issue-pipeline`, `gh issue`, `gh label`, `gh project`, `gh api` and `--fix` in a rendered prompt; `test_st8_pr_tokens_*` fixes which blocks may hold `/sc:pr-submit`, `git push`, `git commit`, `--monitor`), `tests/skills/test_launch_prompt_handoff.py` (Marker rule sentence exactly once), `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py` (section-5 and launch-prompt equality pins).

## Dependents

- WORKER-CONTRACT.md line 61 text "Relay limit" is quoted by: `tests/skills/test_confirmation_channels.py` (RELAY_LIMIT pins, lines 71-83), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:748`, and `src/superclaude/skills/sc-implement-protocol/refs/{qa,ledger}.md` (line 256 and line 68), which both have byte-equal mirrors under `plugins/superclaude/skills/sc-implement-protocol/refs/`.
- The launch-prompt `common` block is rendered into every governed prompt; its Marker rule paragraph is pinned by `tests/skills/test_launch_prompt_handoff.py` (exactly one paragraph starting `Marker rule:`).
- No plugin mirror exists for WORKER-CONTRACT.md or launch-prompt.md (`find plugins` returned nothing).

## Pre-check

Checked 2026-12-13 with Bash `test -f` and `grep -c` (codegraph does not index Markdown): all 13 files the tasks name exist (WORKER-CONTRACT.md, launch-prompt.md, qa.md and ledger.md with their two plugin mirrors, the reference doc, and the five test files and `orca_worktree.py`). Every anchor a task names occurs exactly once: the `block:common` marker, the `Claimed-session asks:` paragraph, the `Route B adds no exception` bullet, the `**Recording:**` line, the `**Governed work agent**` definition, `Table E:`, the `8. **Ruling rule end to end` paragraph, the `WORKER-CONTRACT.md:60-65` gate row, the `| Ruling |` glossary row and the freeze heading.
Dependents no task names: `docs/designs/sc-issue-launch-level-hook.md` and `docs/designs/issue-watcher*.md` describe the governed agent but state no Ruling rule (their only "relay" is the unrelated GitHub label relay option D; no change needed); `tests/skills/test_worker_contract.py` holds equality pins for other launch-prompt sentences (WC-20) and is run in Task 7's acceptance criteria.
