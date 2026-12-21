# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-19T20:19:54Z)
- checked_at: 2026-12-19T20:21Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/approval-case
- access mode: MCP tool `codegraph_status`
- note: the index reports 41463 unresolved references from an interrupted run, so caller edges can be missing; every dependent below was confirmed with Grep and Read (graph:partial-edges).

## Resolved symbols

- `src/superclaude/cli/issue_pipeline/approval_line.py`: `SHORT` (line 18), `_LONG` (19-21), `parse` (33-40), `check` (43-62, calls `parse`), module docstring (1-9).
- `src/superclaude/cli/issue_pipeline/reads.py`: `_RECORD_ID` (44), `_LONG_LINE` (45), `COMMENTS_JQ` (48-59), `_comment_fact` (86+, re-validates `approval_form` and `matches_approval_line`).

## Dependents

- `approval_line.check`: called by `src/superclaude/cli/issue_pipeline/cli.py:99` (the `check-approval` verb); `approval_line.record_id` is imported by `approval_record.py:35` and is not changed.
- `COMMENTS_JQ`: consumed by `argv_comments_projected` (reads.py:69-75) and `_comment_fact` (reads.py:86-106) which feed `stage_predicates.CommentFact.approval_form` (stage_predicates.py:76, 229, 274); that logic is not changed.
- Tests that pin the old strict behaviour and must change: `tests/issue_pipeline/test_approval_line.py` (`test_every_variant_is_rejected`, lines 27-52), `tests/issue_pipeline/test_reads.py` (`test_matches_approval_line_only_for_the_two_exact_forms`, lines 126-145).
- Text that describes the old rule: `approval_line.py` docstring lines 3-8; `stage_predicates.py` docstring line 23 ("the whole comment is ``approved``").
- Checked and left alone: `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:58` (a different approval line, given in chat, not the comment channel); `docs/designs/*.md` and `docs/testing/**` mentions are recorded history or test steps for the bare word on the worker channel; `plugins/superclaude` holds no copy of `src/superclaude/cli`.

## Pre-check

Pending (Wave 4).
