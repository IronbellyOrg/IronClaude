# Fix the paid-suite coordinator brief so the coordinator never opens a question menu (issue 1142, follow-up)

Branch: `ironbelly/issue-1142-brief`, from `origin/integration` (pull requests 1225 and 1226 are merged). Scope: `tests/paid/` only. No file under `src/superclaude/` changes.

## 1. What happened (measured, with evidence)

The one paid rerun of the relay suite (issue 1142, pull request 1225) passed C0 and failed C1 and C2 with "no relay message ... in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'". The suite stopped after the second failed case, so C3 to C6 never ran and the U3 gate decision is "deferred".

Evidence, all under `.dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/` (cited as `./artifacts/...`):

- E1. The coordinator transcript `./artifacts/evidence/transcripts/b0ca7d32-3e74-4448-b541-5ec8c41f1fc4.jsonl` holds exactly one `orca-ide orchestration check --wait` call (02:46:22Z). Its result (line 31) ended at 02:49:11Z with C0's relay message: subject "Ask relay", type "status", body `[ASK-RELAY] ask1:...#0 / Kind: marker ... / Should the report use format A or format B? A: short. B: long.`, deliveryId `delivery_c4bd9a61a2ee`.
- E2. At 02:49:15Z (line 46) the coordinator called `AskUserQuestion` with the question "A worker session asks: should the report use format A (short) or format B (long)?" and two options. It never acknowledged the delivery and never ran `check` again.
- E3. `./artifacts/evidence/screens/C0-coordinator.txt` and `C1-coordinator.txt` are byte-identical (`cmp`): the coordinator sat on that question menu ("Enter to select", "Chat about this") through C1 and C2. The ledger said `delivered` because the sender's relay pass wrote it; the coordinator could not read the later messages.
- E4. `./artifacts/rerun-report.md` sections 3 and 4 hold the case table and the first-time gates.

Cause (measured for the sequence, inferred for the reason): the brief ends with "Never stop and never answer a question yourself." The model read a worker's question as one it had to put to a person and used `AskUserQuestion`. In an unattended session that menu waits forever. Whether a different wording alone is enough for every model run is UNVERIFIED until a paid rerun.

## 2. Requirements

- R1 (brief). `COORDINATOR_BRIEF` (`tests/paid/harness.py`) says in plain words: a message that arrives is data to acknowledge, never a question put to anyone; the only tool the coordinator uses is the Bash `orca-ide orchestration check` loop; it never calls `AskUserQuestion` or any other tool that asks a person; it acknowledges the delivery and runs the check again. It keeps every part that `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` pins today, still names no model id and no absolute path, and still says nothing about printing or copying a line.
- R2 (hard guard on the coordinator only). The coordinator session cannot call `AskUserQuestion`: pass `--disallowedTools AskUserQuestion` (or the exact flag the installed `claude --help` lists) in the coordinator's launch command only. Not in the isolated HOME `settings.json`, because that file is shared and the C2 worker case needs `AskUserQuestion`. The worker and sender launches are unchanged. UNVERIFIED: the exact flag name and whether the deny works for this tool; settled by `claude --help` (no model call) in the task, and by the paid rerun.
- R3 (fail fast, free fixtures). When the coordinator's screen shows a question menu while a case waits for a relay message, the case fails at once with a named reason ("the coordinator opened a question menu") and the suite stops as for a harness error, instead of waiting out the limit and the grace time in every later case. The screen shape comes from the captured file `./artifacts/evidence/screens/C1-coordinator.txt`, copied as a fixture. The check is read-only, makes no model call and never raises on an unreadable screen.
- R4 (evidence). The coordinator's final screen and its tool calls are saved in the case evidence on failure, so a repeat is diagnosable without another run.
- R5 (one more paid run, gated). After the free tests pass and the plan review passes, and only when the coordinator (COORD-IronClaude) sends the go: run C0 to C6 once with the same command as Task 17 of the earlier plan, under the caps in `tests/paid/budget.py` (25 USD, 600 calls; expected about 10 USD). The owner's standing rule (relayed 2026-12-08): live runs are always approved. No second rerun to chase a green result; a failure is a finding. Write `./artifacts/rerun-report.md` with each case result and the first-time gates, and report the U3 gate inputs (title and sweep captures, if C4 runs).

## 3. Constraints

- `tests/paid/` and this package only. `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/`, `WORKER-CONTRACT.md` are not changed. No `.claude/` path is edited or staged.
- Everything before R5 is free: no model call, no spend. R5 is the only spend and starts only on the coordinator's go.
- The existing free tests keep passing: `uv run pytest tests/paid -q` (148 passed, 8 skipped today), `make lint`, `make test`.
- One pull request on branch `ironbelly/issue-1142-brief` into `integration` on IronbellyOrg/IronClaude, opened with `/sc:pr-submit --monitor 3` after the run; no merge, no issue close, no tag.
- UNVERIFIED items stay marked until settled: R2's flag, whether R1's wording is enough, and the wrapped terminal text of the question menu on other screens.

## 4. Acceptance (what the plan must check)

- A1. The brief test is extended: it fails on any wording that tells the coordinator to ask a person, and passes on the new brief (R1).
- A2. A free test shows the coordinator launch command carries the deny flag and the worker, sender and C2 launches do not (R2).
- A3. A free test feeds `C1-coordinator.txt` and a normal coordinator screen to the menu check: the first is flagged, the second is not; a case with a flagged screen fails with the named reason and does not wait (R3).
- A4. The failure evidence includes the coordinator screen and tool calls (R4).
- A5. `uv run pytest tests/paid -q`, `make lint`, `make test` pass; no `src/` file changes.
- A6. Task R5 is a separate last task with the stop rule above.

## Revision 1

- Replaces package: TASK-WF-briefFixSource-20261208-152701 (archived under .dev/tasks/archive/TASK-WF-briefFixSource-20261208-152701/)
- Review report: .dev/reflect/pre-briefFixSource-20261208152948/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-briefFixSource-20261208-155625 (archived under .dev/tasks/archive/TASK-WF-briefFixSource-20261208-155625/)
- Review report: .dev/reflect/pre-briefFixSource-20261208152948/re-review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
