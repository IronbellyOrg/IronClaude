# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 6574 files, 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T18:57:00Z
- worktree_root: the checkout this package sits in (branch `ironbelly/issue-1793` at `e3eef690b`)
- projectPath: the same checkout root
- access: mcp (the lookup tools are listed in this session)
- cli_version: 1.6.2, pin 1.6.2, match
- tokens: none

## Resolved symbols

The source names Markdown and test files, which the index does not hold as symbols (Markdown is not indexed). They were resolved with Grep and Read:

- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` line 4: the `allowed-tools:` line; it holds four codegraph tools (`codegraph_status`, `codegraph_search`, `codegraph_node`, `codegraph_callers`).
- Same file, line 147: a local diff is taken with `git diff --merge-base <base>` and holds committed, staged and unstaged work.
- Same file, line 200: Wave 1 step 8, the single codegraph readiness check; its last sentence is "A non-`fresh` state only means Wave 3 uses the Read / Grep floor."
- Same file, lines 201 to 203: Wave 1 step 9, the impact call, the five fields read from its contract, the copy of `degraded` to the audit log, and "a dependent file never brings a finding into scope".
- Same file, line 207: the `checkout_is_reviewed` paragraph; it holds both conditions, says that for a local diff the value is `yes` unless the comparison of Wave 3 failed, and ignores the dependents when the value is `no`.
- Same file, lines 285 and 286: Wave 3, the diff-hunk rule and the grounding rule (codegraph only when `index_state: fresh` and `checkout_is_reviewed` is `yes`).
- Same file, line 376: the header line `**Code search**: not available (search:absent); cross-file checks used local text search only`.
- Same file, lines 379 and 380: the two `**Codegraph**` header forms.
- `src/superclaude/agents/auggie-reviewer.md` line 5: the `tools:` line with three codegraph tools; line 57: the codegraph reading rule with both conditions and "fall back to Grep and Read when codegraph is not usable or returns nothing".
- `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` line 5 (`## How to do a pass`) and line 10 (read the surrounding function).
- `src/superclaude/commands/auggie-review.md` lines 27 and 55: the `--diff <base-ref>...HEAD` form and the flag `--no-remediation-offer`.
- `src/superclaude/core/CODEGRAPH.md` lines 58 to 64: steps CS1 to CS5 of the call-site check; CS2 searches for the callee's own name.
- `tests/commands/test_auggie_review_engine.py`: `test_wave1_checkout_is_reviewed_and_impact_call` (line 425) and `HEADER_FORMS` (line 787).
- `tests/agents/test_agent_frontmatter_policy.py` line 255: the hash pin of the `auggie-reviewer` text.
- `tests/agents/test_codegraph_rosters.py` lines 39 to 43: the three codegraph tools of `auggie-reviewer`.
- `src/superclaude/pr_submit/fsm.py`: 1440 lines; `evaluate_push_decision` is defined at line 221.
- The phrase "no callers" does not occur in the review skill or the agent file (Grep, no match). The phrase "Read / Grep floor" is pinned by no test (`git grep` finds it only in `SKILL.md` line 200 and in `src/superclaude/commands/auggie-review.md` line 81).
- The installed impact skill equals the checkout's copy (`diff -rq`, no difference). The installed review skill is the old version (it names the `auggie` program at its line 37), which is why the model runs read the merged text from the checkout.

## Dependents

Markdown has no call edges. Text that tests pin: a change to `SKILL.md` is read by `tests/commands/test_auggie_review_engine.py`, `tests/skills/test_worker_contract.py` (only lines that hold a git or gh write verb) and `tests/pr_submit/test_static_grep.py`; a change to `refs/auggie-prompts.md` is read by `tests/commands/test_auggie_review_engine.py`. The agent file is not edited by this plan.

## Pre-check

Checked with Grep, Glob and Read (the files are Markdown and tests, so the floor applies; no new readiness check).

- Tasks 1 to 5: every product file they name exists (`src/superclaude/pr_submit/fsm.py`, `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, `refs/auggie-prompts.md`). The `./artifacts/` files they name do not exist yet, as intended. `.dev/issues/1793/` exists.
- Task 6: the cited lines of `SKILL.md` (4, 200, 207, 286, 379, 380) and of the agent file (5, 57) hold the text the task describes; the four test files it protects or runs exist.
- Task 7: `SKILL.md` lines 203 and 285, `refs/auggie-prompts.md` section `## How to do a pass`, `refs/severity-rubric.md` and the test `test_wave1_checkout_is_reviewed_and_impact_call` exist.
- Dependents no task names: none found. A change to `SKILL.md` is also copied to `.claude/` by `make sync-dev` (named in Tasks 6 and 7).
- Result: 7 tasks checked, 0 missing files, 0 unresolved names.
