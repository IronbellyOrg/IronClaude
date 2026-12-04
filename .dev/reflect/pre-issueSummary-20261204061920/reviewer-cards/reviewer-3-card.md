# Reviewer 3 card (run 2; persona refactorer, class opus alias; saved by the orchestrator from the reviewer's reply, text condensed)

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md (PLAN)
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/source.md

## Findings

| id | grade (reviewer) | claim | citation |
|---|---|---|---|
| R3-1 | Blocking (Decision) | Task 6 changes the label on accepted rows and adds a refusal, but no task says to update the tests and acceptance criteria Task 5 already wrote. Task 5 follows the existing `_read` helper style, which builds Orca rows with no dispatch times. After Task 6 such a row is labelled `read (kept copy; window check skipped: dispatch_ended absent)`, while Task 5's acceptance requires exactly `read (kept copy)`. Task 6's own check (`uv run pytest tests/sweep/test_probes_allowlist.py -q` passes) fails unless Task 5's tests are edited. | PLAN:98, 101, 112, 119; tests/sweep/test_probes_allowlist.py:2540-2548 |
| R3-2 | Blocking (Decision) | Task 10 requires "a Run created after Tasks 1 to 9". The repository rule is one Run per project; a second Run is made only on the owner's decision in chat, never while the old Run has open workers, and `run-create` runs only when the person's live instruction names it. The plan never mentions this rule, so Task 10 either forces a rollover the coordinator may not make or always stops blocked. | PLAN:171; src/superclaude/core/WORKER-CONTRACT.md:95-99 |
| R3-3 | Medium | Fallback only for `WORKTREE_GONE_REASON`, which needs a known `obs.worktree_path`; relative paths give no candidates without it. Whether Orca keeps the path after removal is not shown [INFERRED]. Task 10's stop-blocked branch would catch it. | PLAN:94; probes.py:2004-2012, 2030-2031; models.py:83-84 |
| R3-4 | Medium | Task 6 takes the slack only from a recorded coordinator admit time or the owner; the only task that records an admit time is Task 10, which depends on Task 6. In practice only the owner's answer unblocks Task 6; Tasks 8 and 10 wait on it. | PLAN:110, 138, 169, 171 |
| R3-5 | Medium | The writer stamps `kept_at` with the real clock and offers no way to set it. Two tests use the real writer and pass through the window check (Task 5's round trip, Task 8's accepted-copy run). Sweep tests never read the real clock (fixed time 2026-11-08). If those rows carry a `dispatch_ended`, a real-clock `kept_at` falls outside the window and is refused. | PLAN:52, 98, 142; tests/sweep/conftest.py:170-172 |
| R3-6 | Medium | Task 5's acceptance says every refusal has its own distinct reason, but the reason table gives one reason to several listed tests (wrong dispatch id and a prior dispatch's copy; invalid YAML, a list and a missing status; a symlinked folder and a folder outside the root). | PLAN:96, 98, 102 |
| R3-7 | Medium | Task 9 tells the coordinator to pass `--from <contract path exactly as the brief names it>`; Task 2 refuses a non-absolute `--from` and any file not named `return-contract.yaml`. A brief names a report folder, or a relative path. Followed literally, keep refuses. | PLAN:52, 155; WORKER-CONTRACT.md:291; models.py:75-91 |
| R3-8 | Note | The Constraints list where edits are allowed and omit the package's `./artifacts/` folder, which Tasks 6 and 10 write; another constraint line already calls them plan artifacts. | PLAN:23, 26, 117, 174 |
| R3-9 | Note | Task 9's list of tests that read `WORKER-CONTRACT.md` is incomplete (tests/skills/test_run_use_procedure.py also reads it); nothing the new bullets would break was found. | PLAN:159; tests/skills/test_run_use_procedure.py:18 |

## Checked and found sound

B1 to B6 each fixed in the plan text (B1 PLAN:110,117; B2 PLAN:112,114; B3 PLAN:127,129, matches classify.py:663-690 and 359-379; B4 PLAN:35,52,96; B5 PLAN:155, new phrases absent today, pinned phrases at test_worker_contract.py:494-495; B6 PLAN:94,98 matches classify.py:930-934 and probes.py:2039-2052). M1 to M14, N1 to N6 and the advisory item each have plan text. Every `Depends on:` line matches use. Reuse of `_check_root`, `RUN_ID_RE`, `DISPATCH_ID_RE`, `CONTRACT_LIMIT`, `parse_time`, `_stable`, `_inside`. `models.py` stays standard-library only. New constants avoid `FORBIDDEN_VERBS`. `_read_contracts` keeps its positional signature. Group registered next to `sweep` (main.py:585-587). `ContractRecord` field last with a default. Issue acceptance criteria each delivered by some task. Beyond the source the plan adds only `--task` (flagged) and the `run-use` reminder.

## Self-confidence

0.78 (no tests run; Orca behaviour after `orca worktree rm` unverified)
