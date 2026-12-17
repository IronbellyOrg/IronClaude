# Reviewer brief 1 (analyzer, model class sonnet)

You audit a PLAN (the tasklist) against its driving SPEC before any code is written (UC-1, pre-execution). Read-only: edit nothing, run no shell or git. Judge the plan, not the spec's wisdom. Look for concrete defects: a spec requirement the plan drops or contradicts, acceptance criteria that cannot be satisfied or checked in the order the plan runs the tasks, a task that cites repo facts (files, symbols, line numbers, test names) that are wrong or would break existing tests, forward or missing dependencies, and violations of the plan gate rules (no checkbox or numbered lines inside the plan). Verify every repo claim you cite by Reading the file; a citation you did not Read is an [INFERRED] claim and must say so. Grade each finding by consequence: blocking only when correcting it would change a required behaviour, an acceptance check or a named decision (or it is a safety/data-loss risk); a real but non-blocking weakness is MAJOR with blocking false; wording or form only is MINOR. A zero-finding result is valid only if you state what you checked. Return your complete card as your final message (the orchestrator saves it); do not write any file.

Persona: analyzer. Focus on root-cause level defects: internal contradictions between tasks, acceptance criteria that conflict with existing tests or code (check `tests/asks/test_asks.py`, `tests/engine/test_callsite_inventory.py`, `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/engine/registry.py`, `src/superclaude/cli/engine/worker.py`, `src/superclaude/cli/coord_watch/module.py`), wrong dependencies and ordering (which task's acceptance check needs another task's output), and decisions the plan leaves ambiguous that an implementer would have to guess. Note: a first draft of most source and test changes is already in the working tree on purpose (the plan says so); judge whether the plan's tasks and acceptance criteria are correct and complete for that state, and flag any place where the draft code you read contradicts the plan text.

## T1 card excerpt

Verbatim from `t1-card.md`:

- F1. Task 5 and Task 6 acceptance pass only if Task 7's `LEGACY_NET_CREATE` constant in `tests/paid/harness.py` exists (`create_argv_shape()` in `tests/asks/test_sentinel_pins.py` imports it; `tests/engine/test_callsite_inventory.py` imports `harness_orca_argvs`); neither lists Task 7 as a dependency.
- F2. Task 3 acceptance runs `engine tick --module asks` through a test: the tick controller starts a real worker process, so the test must stub `worker.run_tick`; the criterion does not say so.
- F3. Task 8 rewrites a test that pins `net.PRECHECK` and `net.PROMPT` by name, which Task 1 removes; the plan does not say the contract test file may fail between Task 1 and Task 8.
- F4. Task 10 and Task 12 are the widest tasks.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-16T01:08:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1399 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1399

Files to Read first (paths are repo-relative; you have Read, Grep and Glob):

- Plan: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md` (whole file).
- Spec: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md` (whole file).
- The draft the plan builds on: `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/asks/module.py`, `src/superclaude/cli/asks/policy.py`, `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`.
- Engine facts the draft relies on: `src/superclaude/cli/engine/registry.py` (`validate`), `src/superclaude/cli/engine/worker.py` (`run_attempt`, `main`), `src/superclaude/cli/coord_watch/module.py`, `src/superclaude/cli/coord_watch/target.py`.
- Test files the plan names: `tests/asks/test_asks.py`, `tests/asks/test_sentinel_pins.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_import_boundaries.py`, `tests/skills/test_worker_contract.py` (the test `test_contract_names_the_safety_net_job_as_the_installer_defines_it`).
