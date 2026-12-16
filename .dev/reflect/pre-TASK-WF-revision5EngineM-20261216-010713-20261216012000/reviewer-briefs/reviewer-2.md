# Reviewer brief 2 (qa, model class haiku)

You audit a PLAN (the tasklist) against its driving SPEC before any code is written (UC-1, pre-execution). Read-only: edit nothing, run no shell or git. Judge the plan, not the spec's wisdom. Look for concrete defects: a spec requirement the plan drops or contradicts, acceptance criteria that cannot be satisfied or checked, a task that cites repo facts (files, symbols, line numbers, test names, commands) that are wrong, forward or missing dependencies, and violations of the plan gate rules (no checkbox or numbered lines inside the plan). Verify every repo claim you cite by Reading the file; a citation you did not Read is an [INFERRED] claim and must say so. Grade each finding by consequence: blocking only when correcting it would change a required behaviour, an acceptance check or a named decision (or it is a safety/data-loss risk); a real but non-blocking weakness is MAJOR with blocking false; wording or form only is MINOR. A zero-finding result is valid only if you state what you checked. Return your complete card as your final message (the orchestrator saves it); do not write any file.

Persona: qa. Focus on whether each task's acceptance criteria are observable and checkable as written: a named test file that exists or is created by the task, a command that exists (`superclaude engine status --json`, `make verify-sync`, `uv run pytest ...`), a file path or symbol that exists in the repo (Glob and Grep to confirm), a test count or name that matches the real tests, and whether every spec requirement (source.md lines 20 to 60) lands in some task's acceptance. Also check that every documentation file and line range the tasks name (`docs/developer-guide/sweep-engine.md`, `docs/user-guide/orchestrator-mode.md`, `docs/user-guide/cli-groups.md`, `docs/developer-guide/orchestration-cli-internals.md`, `src/superclaude/core/WORKER-CONTRACT.md`) really contains the text the task says to change.

## T1 card excerpt

Verbatim from `t1-card.md`:

- F1. Task 5 and Task 6 acceptance pass only if Task 7's `LEGACY_NET_CREATE` constant in `tests/paid/harness.py` exists; neither lists Task 7 as a dependency.
- F2. Task 3 acceptance runs `engine tick --module asks` through a test; the test must stub `worker.run_tick`.
- F3. Task 8 rewrites a test that pins `net.PRECHECK` and `net.PROMPT`, which Task 1 removes.
- F4. Task 10 and Task 12 are the widest tasks.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-16T01:08:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1399 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1399

Files to Read first (paths are repo-relative; you have Read, Grep and Glob):

- Plan: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md` (whole file).
- Spec: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md` (whole file).
- The draft the plan builds on (a first draft is already in the working tree on purpose; judge the plan for that state): `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/asks/module.py`, `src/superclaude/cli/asks/policy.py`, `src/superclaude/cli/asks/commands.py`.
- Documents and tests the tasks name: `docs/developer-guide/sweep-engine.md`, `docs/developer-guide/orchestration-cli-internals.md`, `docs/user-guide/orchestrator-mode.md`, `docs/user-guide/cli-groups.md`, `docs/testing/release/G08-coordination.md`, `docs/testing/release/G11-code-quality-audit.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `tests/cli/test_coordinator_standing_interface_doc.py`, `tests/engine/test_registry_modules.py`.
