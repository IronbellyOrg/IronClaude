# Codegraph grounding: TASK-WF-designSpec-20261222-065747

## Run state

- index_state: fresh
- checked_at: 2026-12-22T06:59:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
- access: mcp (the lookup tools are listed; `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset; no init or index running)
- status answer: 5669 files, 0 added, 0 modified, 0 removed since the index
- degraded tokens: none

## Resolved symbols

Rows are leads; every file range a task names was Read in the design step of this issue.

- `preflight` (function) `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1823`, signature `(root: str, home: str | None = None, jq: str = "") -> dict`; inner helper `skip` at `:1850`.
- `cmd_preflight` (function) same file `:1944`; `build_parser` `:1958`; `declares_guard` `:1897`.
- `World` (class) `tests/skills/test_issue_estimate_preflight.py:34`; its `run` method `:70`; fixture `world` `:93`; `BAD_COPIES` `:150`; `test_preflight_writes_nothing` `:259`; the two guard-hook tests `:241` and `:253`.
- Wiring test helpers `_script` `tests/skills/test_issue_estimate_claim_wiring.py:327`, `_claim` `:342`, `_step_b` `:357`, `_step_d` `:375`, `_apply` `:401`, `_wave` `:45`; end-to-end test `:469`; failure-rule test `:599`.

## Dependents

- `preflight` has exactly one caller, `cmd_preflight` (`estimate_lookup.py:1944`, call at `:1945`, call site Read). Impact depth 2 reaches `cmd_preflight` and `build_parser` only.
- No test calls `preflight` in process (Grep over `tests/`: the matches are other modules); every test runs the script as a subprocess through `World.run`.
- The tests that read the changed reference files are `tests/skills/test_issue_estimate_claim_wiring.py` (pins on `refs/claim.md` Wave 4 and Wave 5 step 3), `tests/skills/test_issue_protocol.py` (pins on claim and create text, 7 files in `refs/`, hash pins of claim Wave 5 steps 1, 2, 4 and 5) and `tests/skills/test_issue_worker_agents.py` (agent job lines; not edited).

## Pre-check

Run after the gate passed (read-only; Grep, Read and shell tests, no new readiness check):

- Files named by the 7 tasks exist: `refs/claim.md`, `refs/create.md`, `scripts/estimate_lookup.py`, `scripts/estimate_filter.py`, `templates/description.md`, the guard script, and the five test files.
- Symbols resolve: `preflight` (`estimate_lookup.py:1823`) with inner `skip` (`:1850`), `cmd_preflight` (`:1944`), `build_parser` (`:1958`); `World` (`tests/skills/test_issue_estimate_preflight.py:34`) with `run(self)` (`:70`); `_script(name, *args)` (`tests/skills/test_issue_estimate_claim_wiring.py:327`); `run_hook(self, tool, tool_input, cwd=None, ...)` (`tests/hooks/test_estimate_agent_guard.py:85`).
- Anchors in the reference files match the plan: claim Wave 0 step 5 "Create `<D>`." (`refs/claim.md:21`), Wave 4 spawn paragraph (`:62`), "Acceptance criteria handoff" paragraph (`:92`), Final output (`:196` onward); create "### Required plan sections" (`refs/create.md:84`), steps 6b (`:123`) and 7 (`:124`).
- Dependents of the touched symbols that no task names: none found. `refs/claim.md:20` holds an unrelated `gh repo view <R>` call, which is why Task 4 scopes its negative pin to the new paragraph.
- Count: 7 tasks, 6 phases, 11 files named, 0 unresolved names.
