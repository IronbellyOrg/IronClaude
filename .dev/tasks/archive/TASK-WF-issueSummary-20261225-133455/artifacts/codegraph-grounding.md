# Codegraph grounding

## Run state

- index_state: not fresh (`codegraph_status` reports 16687 pending references from an interrupted index run)
- checked_at: 2026-12-25T13:34:55Z
- worktree_root: the checkout this package lives in (branch ironbelly/issue-1796)
- projectPath: the same checkout
- access mode: MCP status call only; every lookup used the floor (Grep, Glob, Read)
- token: graph:stale (floor used for all lookups; the changed files are a shell script, a Markdown agent file and a pytest file)

## Resolved symbols

- `src/superclaude/hooks/scripts/estimate-agent-guard.sh`: header comment lines 2-45; `in_allowlist` lines 309-325; Write branch lines 382-389; Read/Grep/Glob path lines 391-426; input and definitions exception lines 413-415; refusal `outside-allowlist` line 426.
- `src/superclaude/agents/issue-estimator.md`: hook declaration line 12 (`~/.claude/hooks/estimate-agent-guard.sh`); read rule line 28; write instruction line 30; rule "Writing only `output.md`" line 49.
- `tests/hooks/test_estimate_agent_guard.py`: fixture class `Box` lines 34-99 (`box.output` is the pointer's output path); `_allowed` lines 107-109; `_refused` lines 112-116; allowed output writes lines 254-261; refused `.dev/` reads lines 277-288.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: state under `$HOME/.claude/state` lines 8-12; read lookup lines 64-71; create allowed, existing file with no read blocked lines 77-88. Not changed.
- `src/superclaude/hooks/scripts/freshness-post-read.sh`: records a Read; registered for the Read tool in `src/superclaude/hooks/hooks.json` lines 166-177. Not changed.

## Dependents

- `tests/skills/test_issue_estimate_agent.py` lines 157-176: pins the agent body (file names are exactly `input.md` and `output.md`; the phrase "two input files"; every line with a writing word names only `output.md`, or `input.md`; `<D>/estimate/<run-id>/output.md` appears once; no `.json`, no "table").
- `tests/skills/test_issue_estimate_claim_wiring.py` line 38 and line 700: runs the source guard script.
- `tests/cli/test_install_hooks.py` lines 109 and 974-989: the installer copies the guard script; content is not pinned.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 90 and `docs/user-guide/freshness-hooks.md` lines 145-150: describe the guard as "two input files, the repository's code and one output file"; still true after the change, no edit needed.
- `in_allowlist` is also called by `check_tree_for_secrets` (line 364) for Grep link targets, so the new read exception must not go into `in_allowlist`.

## Pre-check

- Files named by the plan: all exist (checked with Read); the plan creates no new delivery file.
- Symbols and line ranges named by tasks: confirmed by Read on 2026-12-25.
- Dependents no task names: none found. `tests/skills/test_issue_estimate_claim_wiring.py` and `tests/cli/test_install_hooks.py` are named in Task 2; `tests/skills/test_issue_estimate_agent.py` is named in Task 3.
- Count: 5 files named, 5 resolved, 0 unnamed dependents.
