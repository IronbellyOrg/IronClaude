# Codegraph grounding: TASK-WF-foldDiffgate-20261201-215521

## Run state

- index_state: fresh
- checked_at: 2026-12-01T22:02:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
- access: mcp (`codegraph_status` answered: 4719 files, 67907 nodes, 201156 edges, 0 added, 0 modified, 0 removed since the last index)
- graph tokens: none

## Resolved symbols

The two files this change edits are Markdown command files. Codegraph indexes Python and YAML symbols, not Markdown prose, so the bullets and their line numbers were located with Read and Grep (the permanent floor), not from graph rows.

- `src/superclaude/commands/spec-panel.md`: `## Review Loop` at line 256; bullets 1 to 7 are lines 258 to 264 (bullet 5 is line 262, bullet 6 is line 263); `## Review-loop prompts (hard gate)` follows at line 266; `## Unattended mode` is in this copy only.
- `plugins/superclaude/commands/spec-panel.md`: same seven bullets, text identical to the source copy for bullets 5 and 6 (lines 260 and 261); no `## Unattended mode` section (`--unattended` appears on 1 line there against 4 in the source copy).
- Archive reference (read only, nothing copied): `.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md` lines 260 and 261.

## Dependents

Tests that read the bullets of the two command files (found by Grep; confirmed by Read of each assertion):

- `tests/skills/test_spec_panel_review_loop.py` (both copies): seven single-line bullets in order; the section holds no `src/superclaude` string; pins `resolved|open|regressed`, `origin=changed|unchanged`, `verdict: PASS`, `byte size before and after`, `Reviser brief`, the cap texts and the precedence sentence. No pinned phrase is inside the text this change rewrites.
- `tests/skills/test_review_loop_extension.py` (both copies): bullet 5 must keep `each keeps its id from the prior report`, `deferred or withdrew`, `cannot match to a prior id with certainty, counts as open`, `` `scoped PASS: changed lines + prior blockers` `` (with both backticks), `whole-document assurance needs a separate, labelled first review` and `never start a fourth review`; bullet 6 must keep `prefers deleting or narrowing to adding`, `byte size before and after` and `bytes added and deleted per finding id`, and must hold no `<number> bytes|words` budget; the whole section must not contain the words parser, script, state machine, transcript or asynchronous.
- `tests/skills/test_review_severity_mapping.py` (both copies): bullet 6 must contain `listing only blocking finding ids`.
- `tests/review/test_review_ledger.py` line 462: pins a restatement inside `src/superclaude/rules/prompts/document_review_loop_prompts.md`, which this change does not touch.
- `tests/skills/test_review_severity_rule.py`: pins `pragmatic.md` bullets, not the command bullets; unaffected.
- `fixmap-v1` format (`src/superclaude/rules/prompts/document_review_loop_prompts.md` line 66, parsed by tests under `tests/review/`): one JSON line per blocking id with action `applied` or `rejected`. This change does not edit it.

Unnamed dependents: none found. The `plugins/superclaude/commands/spec-panel.md` copy is edited by hand in the same task as the source (the full mirror is not synced, per R-006).

## Pre-check

Filled after the plan is written (Wave 4).
