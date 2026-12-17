# Tier 1 reflection card (UC-1, mode pre)

Spec: .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md
Orchestrator model: claude-gw-tier1b (executor class unknown)

## Coverage (Step 1B.0 two-pass)

Pass 1 (ID_REGEX R-/REQ-/SPEC-/T-): 0 parsed ids. Pass 2: 13 inferred rows (INF-001 to INF-013), each quote-pinned to source.md lines. inferred (13) > parsed (0), so `coverage_degraded: parsed-sparse` (Step 1B.2b). `coverage_pct` = null (parsed total 0). `coverage_pct_union` = 12/13 = 0.9231 by orchestrator assessment of which task carries each row (the containment rule was not run mechanically; this is an orchestrator judgement, not the deterministic matcher).

| id | source lines | quote (verbatim, shortened to the clause) | matched tasks | method |
|---|---|---|---|---|
| INF-001 | source.md:1, :17 | "both channels (push where a Dispatch is bound, polling as the safety net, one id per ask)" | Task 2, Task 6, Task 9 | assessed |
| INF-002 | source.md:1, :18 | "the marker line DECISION NEEDED: ... (worker contract, launch prompt and a test that pins it)" | Task 2, Task 3, Task 4 | assessed |
| INF-003 | source.md:1, :19 | "asks from sessions started by /sc:issue --claim bound to the Run with a stated delivery time" | Task 9, Task 10 | assessed |
| INF-004 | source.md:1, :20 | "a safety net that does not depend on one session's memory" | Task 11 | assessed |
| INF-005 | source.md:1, :22 | "Start the plan with the brainstorm step of the issue's Fix approach (how to build the four decisions only)" | Task 1 | assessed |
| INF-006 | source.md:1, :34 | "include the real paid end-to-end suite of the Test plan as plan tasks" | Task 12, Task 13, Task 14 | assessed |
| INF-007 | source.md:1 | "stop at the tasklist package" | none (process boundary of the /sc:workflow run, not a task) | none |
| INF-008 | source.md:13 | "never treats a grey suggestion as an ask or answer" | Task 5, Task 6, Task 8 | assessed |
| INF-009 | source.md:34 | "Regression gate: uv run pytest, make lint, and make verify-sync must pass" | Task 15 | assessed |
| INF-010 | source.md:30 | "the brainstorm selects and documents a measurable delivery time limit before implementation" | Task 1 | assessed |
| INF-011 | source.md:34 | "include the selected mechanism's focused regression tests" | Task 4, Task 8, Task 10 | assessed |
| INF-012 | source.md:13 | "every real ask reaches the coordinator ... including interactive selections" | Task 5, Task 7, Task 8 | assessed |
| INF-013 | source.md:44 | "Contract edits need the owner's go" | Task 1, Constraints | assessed |

unmapped_requirements (parsed) = []; unmapped_requirements_union = [INF-007]. S_dev_density = 1/13 = 0.0769.

## Structural signals

S_scope = 15 tasks. S_domains = 4 (code, tests, docs/contract text, config in pyproject.toml). Rule 4 (S_domains >= 3) fires regardless of confidence, and the parse-density guard also forbids a Tier-1 stop.

## Deviation candidates and risk register (UC-1, plan-level)

- R1. Task 1 makes the build choice, but Tasks 5 to 11 name a transcript-marker design. If Task 1 selects another mechanism (relay file, hook), Tasks 5 to 8 and 11 name the wrong files. The plan says tasks 5 onward follow the Task 1 record only for Task 5 (it says "Depends on: Task 1") and Task 2 and 9; the others inherit by chain.
- R2. The owner's go for contract edits (Task 1) gates Tasks 2, 9 and 11, but only Task 2 and Task 9 chain from Task 1 by Depends on; Task 11 depends on Task 7 only and edits the contract too.
- R3. Task 5 specifies a transcript record shape (pending interactive selection as a tool use without a tool result) that the prior brainstorm marks UNVERIFIED; Task 1 is asked to settle it, but Task 5's acceptance criteria assume a shape.
- R4. Task 14 runs live paid sessions; its failure path edits product files named by the failure, which can widen scope past the files in Tasks 5 to 11.
- R5. Task 15 runs `make sync-dev`, which writes `.claude/`; the task also forbids staging `.claude/`. Consistent, but `git status` will show ignored files only.
- R6. No task covers HOW-WE-WORK.md or the coordinator playbook text (issue 793) that tell a coordinator to relay an ask; the contract rule is Task 2 only.
- R7. Marker detection on the Dispatch-bound channel: the plan dedups by ask id (Task 2, Task 6) but no task defines how a worker on the Dispatch channel gets the id (the preamble's `ask` command carries no id field in the contract today).

## Recommendations

- Add `Depends on: Task 1` (or Task 2) to Task 11 and Task 12, so no contract edit or paid-suite design runs before the owner's go (Task 11, Task 12 in the tasklist).
- State in Task 5 that its record-shape assumption is replaced by the shape Task 1 records.
- Name where the ask id is minted for the Dispatch channel (Task 2 or Task 9, file `src/superclaude/core/WORKER-CONTRACT.md`).
