# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 6557 files, 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T18:16:10Z
- worktree_root: the checkout this package sits in (branch `ironbelly/issue-1793` at `e3eef690b`)
- projectPath: the same checkout root
- access: mcp (the lookup tools are listed in this session)
- cli_version: 1.6.2, pin 1.6.2, match
- tokens: none

## Resolved symbols

The source names Markdown and test files, which the index does not hold as symbols (Markdown is not indexed). They were resolved with Grep and Read:

- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` line 200: Wave 1 step 8, the single codegraph readiness check; "A non-`fresh` state only means Wave 3 uses the Read / Grep floor."
- Same file, line 203: Wave 1 step 9, the impact call; "a dependent file never brings a finding into scope".
- Same file, line 207: the `checkout_is_reviewed` paragraph; it holds both conditions ("codegraph also needs `index_state: fresh`") and the sentence that ignores the dependents when the value is `no`.
- Same file, line 245: the agent brief passes the codegraph run state.
- Same file, lines 285 and 286: Wave 3, the diff-hunk rule and the grounding rule (codegraph only when `index_state: fresh` and `checkout_is_reviewed` is `yes`).
- Same file, lines 379 and 380: the two `**Codegraph**` header forms.
- `src/superclaude/agents/auggie-reviewer.md` line 57: the agent's codegraph reading rule with both conditions and the Grep and Read fallback.
- `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` lines 9, 10 and 65: read the whole chunk, read the surrounding function, and the rule for a finding outside the diff.
- `tests/commands/test_auggie_review_engine.py`: `test_wave1_checkout_is_reviewed_and_impact_call` (line 425) and `HEADER_FORMS` (line 787) already pin part of this text.
- `tests/agents/test_codegraph_rosters.py` lines 39 to 43: the three codegraph tools of `auggie-reviewer`.
- `src/superclaude/pr_submit/fsm.py`: 1440 lines, a real file over 800 lines; `evaluate_push_decision` is defined at line 221.
- The phrase "no callers" does not occur in the review skill or the agent file (Grep, no match), so the rule that an empty answer is never written as "no callers" is not stated there yet.

## Dependents

Markdown has no call edges. Text that tests pin: a change to `SKILL.md` is read by `tests/commands/test_auggie_review_engine.py`, `tests/skills/test_worker_contract.py` (only lines that hold a git or gh write verb) and `tests/pr_submit/test_static_grep.py`; a change to the agent body is read by the body pin in `tests/agents/test_agent_frontmatter_policy.py`; a change to `refs/auggie-prompts.md` is read by `tests/commands/test_auggie_review_engine.py`.

## Pre-check

Checked with Grep, Glob and Read (the files are Markdown and tests, so the floor applies; no new readiness check).

- Tasks 1 to 5: every product file they name exists (`src/superclaude/pr_submit/fsm.py`, 1440 lines, `evaluate_push_decision` at line 221; `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`; `refs/auggie-prompts.md` line 10). The `./artifacts/` files they name do not exist yet, as intended.
- Task 6: the cited lines of `SKILL.md` (200, 207, 286, 379, 380) and of the agent file (57) hold the text the task describes; "no callers" is absent from both files; `tests/commands/test_impact_command.py`, `tests/skills/test_worker_contract.py`, `tests/pr_submit/test_static_grep.py` and `tests/agents/test_agent_frontmatter_policy.py` exist.
- Task 7: `SKILL.md` lines 203 and 285, `refs/auggie-prompts.md` section `## How to do a pass`, `refs/severity-rubric.md` and the test `test_wave1_checkout_is_reviewed_and_impact_call` exist.
- Dependents no task names: none found. A change to `SKILL.md` is also copied to `.claude/` by `make sync-dev` (named in Tasks 6 and 7).
- Result: 7 tasks checked, 0 missing files, 0 unresolved names.
