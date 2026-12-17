# Draft notes

## New material

- Verified all six rule locations and four test pins: `src/superclaude/core/WORKER-CONTRACT.md:391,395`, `src/superclaude/core/HOW-WE-WORK.md:387,391`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387,391`, `tests/skills/test_worker_contract.py:729,788`, `tests/core/test_how_we_work_routing_table.py:1005,1018`.
- The #1091 research distinguishes discovery (a route stated before its inconclusive check) from reasonable wait (an open/example mention, not a fixed duration); no reply-wait duration was found: #1091 worktree `docs/designs/peer-coordinator-checks.md:84-87`, `docs/designs/peer-coordinator-reply-wakeup-check.md:95-102`.
- Discovery, wake-up, permission modes and hook feasibility checks are inconclusive; inconclusive records cannot support an asserted rule behaviour: #1091 worktree `docs/designs/peer-coordinator-checks.md:7-12,212-214`.
- The parent link is explicitly requested despite no related-issue judge ruling; OPEN is from `scout.md:44`.
- Severity and priority assess the mandatory discovery wording as degraded behaviour; consulting research limitations is a proposed workaround: #1091 worktree `docs/designs/peer-coordinator-checks.md:9,84-87`.
- Assumption: integration is the intended base branch, as described in the checkout's `CLAUDE.md` Git Workflow.
- Assumption: the five allowed files will need fewer than 100 changed lines; stop if the work exceeds the allowed file scope.
- Assumption: exact revised test expectations must be chosen after the evidence files merge; a focused assertion is written first to demonstrate the old wording fails.
- Added preservation of other peer-question safeguards, regression commands, reviewer checks, drawback and rollback based on `src/superclaude/core/WORKER-CONTRACT.md:392-396` and `Makefile:12-15,47-50`.
- Codegraph MCP tools were unavailable; a guarded CLI status said the index is fresh, but the pass used Grep, Glob and Read. No tests were run for this draft.

## Contradictions

- None
