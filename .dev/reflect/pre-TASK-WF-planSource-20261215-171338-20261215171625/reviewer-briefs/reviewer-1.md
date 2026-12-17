# Reviewer brief 1 (analyzer, model class sonnet)

You audit a PLAN (the tasklist) against its driving SPEC before any code is written (UC-1, pre-execution). Read-only: edit nothing, run no shell or git. Judge the plan, not the spec's wisdom. Look for concrete defects: a spec requirement the plan drops or contradicts, acceptance criteria that cannot be satisfied or checked in the order the plan runs the tasks, a task that cites repo facts (files, symbols, line numbers, test names) that are wrong or would break existing tests, forward or missing dependencies, and violations of the plan gate rules (no checkbox or numbered lines; each REQ id on a Covers line inside a task body and nowhere else). Verify every repo claim you cite by Reading the file; a citation you did not Read is an [INFERRED] claim and must say so. Grade each finding by consequence: blocking only when correcting it would change a required behaviour, an acceptance check or a named decision (or it is a safety/data-loss risk); a real but non-blocking weakness is MAJOR with blocking false; wording or form only is MINOR. A zero-finding result is valid only if you state what you checked. Return your complete card as your final message (the orchestrator saves it); do not write any file.

Persona: analyzer. Focus on root-cause level defects: internal contradictions between tasks, acceptance criteria that conflict with existing tests or code (check tests/asks/test_asks.py, src/superclaude/cli/asks/net.py, the engine state helpers), wrong dependencies and ordering, and decisions the plan leaves ambiguous that an implementer would have to guess.

## T1 card excerpt

## Routing

- `coverage_degraded: parsed-sparse` (38 inferred > 5 parsed) is a table-wide pre-filter: no Tier 1 stop may fire. Independently, `S_domains` = 3 triggers section 5.3 rule 4 and `S_scope` 16 exceeds the T1 ceiling. Decision: Tier 2.

## Findings (grounded; each cites a line that was Read)

- F1. Task 11 asks `create_args` to build a disabled job when `enabled` is false and to use "the option that creates a job switched off (read `orca automations create --help` once to find it ...; do not invent one)" (tasklist:180), and Task 12 depends on it to keep a disabled job disabled (tasklist:186-ff). The plan gives no outcome when `orca automations create` has NO such option: Task 11's acceptance still requires `create_args("path:/x", enabled=False)` to carry "the disabled option found in the help" (tasklist:186), which cannot be satisfied then, and Task 12's rule "a disabled job stays disabled" has no fallback (only the removal-verb fallback exists). The implementer would have to guess.
- F2. Task 16's last acceptance bullet requires "no absolute path other than the install path of the verb in the call line" (tasklist:260), while the same task requires quoting the answer-to-action table and where the call goes in the script, and the owner check, whose natural wording names `/usr/local/bin/coordinator-ensure` and the lock file `${HOME}/.aidev/coordinator-ensure.lock`; whether those count as absolute paths is undefined, so the bullet may fail a correct document.
- F3. Task 5 says it "Continue[s] the same answer function" as Task 4 (tasklist:88) and its acceptance says "The function is asserted to perform no file write and no Orca call" (tasklist:100), while Task 4 states the same function writes the first-seen record (tasklist:69-75). The two statements are only consistent if the first-seen branch is a separate callee; the plan does not say the assertion applies to the no-terminal branch only.
- F4. Task 14 acceptance says to compare failures "with a run on the branch point" (tasklist:229) but gives no command or how to get that baseline (no worktree may be created by the plan's own rules).
- F5. Task 15 changes three rules, the ask-net bullets and the test in one task (tasklist:234-ff) with a long body; it stands alone (it names every file) but is the largest single blast radius in the plan.

## Recommendations (each names a target)

- Fix F1 by stating the fallback when no create-disabled option exists: the migration stops with `needs-migration` and says so, and the Task 11 acceptance for `enabled=False` is conditional on that option existing (tasklist:180-186).
- Fix F2 by saying the interface document may name the script and lock paths as quoted install paths and limiting the bullet to personal or workstation paths (tasklist:260).
- Fix F3 by saying the no-write assertion applies to the no-connected-terminal branch (tasklist:100).
- F4: name the baseline method (run the same pytest folders on `git stash`-free checkout is not available; state that the failing test ids are listed in the task note instead).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T17:13:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1399 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1399

### .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:1-260

```
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSource-20261215-171338
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Issue 1399: resume the standing coordinator after a restart, never create a second one, and restart needed worktree agents with a handoff (IronClaude branch)

Source: ./source.md
Goal: After a workspace restart the Coder script can ask one new `superclaude coordinator-standing` verb group whether to keep, wait for, report on, or create a coordinator session. A session is created at most once, an existing coordinator is never duplicated, the ask-net automation reuses its session, the coordinator rules say that it restarts only the agents of worktrees it needs to interface with and gives each a handoff document made by a new temporary `/sc:handoff` command, and an interface document describes the behaviour for the Coder script.

## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 16 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13 and Task 15 text uses installed names only.

## Phase 1: Standing store and evidence readers

## Task 1: Add the standing record, creation marker and state file store

Create the package `src/superclaude/cli/coord_standing/` with `__init__.py` (empty for now) and `store.py`. `store.py` holds the per-project files kept in a state directory (default `${HOME}/.aidev/coordinator-ensure`, overridable by a parameter): the standing record (session id, who started it, when), the creation marker, and the state file `standing-<repo>.state.json` holding `waiting_since` and `last_alert` (times). Pick the record and marker file names here (for example `standing-<repo>.record.json` and `standing-<repo>.marker`) and pin them in tests. Write the record and the state file with `write_atomic` from `src/superclaude/cli/engine/state.py` (:65) and create the marker with an exclusive create (`O_CREAT | O_EXCL`) so exactly one caller wins; reuse `private_umask` (:109) for file modes. Reading a corrupt or unreadable record, marker directory or state file raises one typed error that the decision code maps to `unknown`, and the readers write nothing. The functions are: read and write the record, remove the record, try to create the marker (returns written or already-spent), remove the marker, read and write the state times.

Covers: REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_store.py` passes with `uv run pytest tests/cli/test_coordinator_standing_store.py -v` and shows that the first marker creation succeeds, a second one reports already spent, and two concurrent creations produce exactly one winner (the limit of one automatically created session).
- A corrupt record file, an unparseable state file and an unreadable state directory each raise the typed error and leave the files unchanged (test asserts byte equality before and after).
- The record and state files are written atomically (no `.tmp` file survives a forced failure) and with a private mode; the test checks the mode.
- Removing the record leaves the marker and the state file in place, and removing the marker leaves the record in place.

## Task 2: Add the evidence readers (tab records, saved conversations, terminal list)

Depends on: Task 1

Add `src/superclaude/cli/coord_standing/evidence.py` with three read-only readers. First, the ccsession tab records under `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/` (overridable): each file's line 1 is the session id, line 2 the worktree folder, line 3 the terminal handle (`term_...`); the format is written by `src/superclaude/skills/ccsession-tag/ccsession` (around :791 and :824) and that script is not edited. Second, saved conversations of the Coordinator folder under a projects directory (default `~/.claude/projects`, overridable): the folder name is the worktree path with `/` replaced by `-` (for example `-home-coder-workspaces-worktrees-IronClaude-Coordinator`); when the worktree path is not known, match a project folder against `*-<Repo>-Coordinator*` and tab records whose line 2 ends in `/<Repo>/Coordinator`; return the session id and last-activity time (file modification time) of each. Third, a parser for the Orca terminal-list reply file, whose shape is `{"ok": true, "result": {"terminals": [...]}}` with rows carrying `handle`, `title`, `connected`, `agentIdentity` and `worktreeId` (the `handle` field is read the same way by `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:718`; confirm the field names against one real reply file before relying on them, and when no `handle` field exists the parser reports that so the caller answers `unknown`). The parser also reads the worktree-list reply file to find the Coordinator worktree id when `--worktree-id` is not given. Any unreadable file, directory or malformed reply raises the typed error of Task 1.

Acceptance criteria:
- `tests/cli/test_coordinator_standing_evidence.py` passes and uses fixture files for: a tab-records directory holding 30 records for the Coordinator folder (the real 2026-12-13 shape) plus a record for another folder; a projects directory with one matching and one non-matching folder; a terminal-list file with a connected Claude terminal, a disconnected one and a non-Claude one.
- Planting evidence under a different repo name does not match when searching by repo name (`IronClaude` does not match `IronClaudeTools`).
- An unparseable terminal-list file, an unreadable tab-records directory and a terminal row missing `handle` each produce the typed error or a reported missing-field result, never an exception that escapes.
- The readers write nothing (test asserts the fixture directories are unchanged).

## Phase 2: Decision logic

## Task 3: Add the matching rule and the identity check

Depends on: Task 2

Add `src/superclaude/cli/coord_standing/decide.py` starting with two pure functions. The matching rule: from the connected Claude terminals of the Coordinator worktree (rows with `worktreeId` equal to the worktree id, `agentIdentity == "claude"`, `connected == true`), find for each terminal the tab record whose line 3 equals the terminal handle and whose line 2 equals the Coordinator worktree path; that record's line 1 is the terminal's session id; a terminal with no such record is `unmatched`; an unmatched terminal never yields `keep`. The identity check: the terminal title (or session name; the field that carries the name is fixed here by reading the real reply) must match `COORD-<Repo>` or `COORD-<Repo>-<digits>`, comparing the repo part case-insensitively and anchored at both ends, so `COORD-Ironclaude-2` (the live title) and `COORD-IronClaude` match while `COORD-IronClaude-tools`, `COORD-IronClaudeX`, a claim tab and an automation session do not. Use `re.escape` on the repo name.

Covers: REQ-1399001

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_match.py` passes and covers the fixtures `COORD-IronClaude`, `COORD-Ironclaude-2` (match) and `COORD-IronClaude-tools`, `COORD-IronClaudeX`, a claim tab title and an automation session title (no match), plus a full terminal list holding all of them with the expected per-row result.
- A terminal whose handle is in a tab record for a different folder is `unmatched`; a terminal with no handle field is `unmatched` and flagged so the answer layer can return `unknown`.
- The functions are pure (no file writes) and the matching rule never marks an unmatched terminal as the standing session.

## Task 4: Answer logic when a coordinator terminal is connected

Depends on: Task 3

In `src/superclaude/cli/coord_standing/decide.py` add the answer function for the case where at least one coordinator terminal is connected. Its only file write is the first-seen record (through the store of Task 1); it writes no waiting state (Task 6 does that after the answer) and reads no `worker-list`. One fixed evaluation order for the whole function (the order of this task and Task 5): unreadable input gives `unknown` first and writes nothing; then the connected-terminal rules; saved evidence (a saved conversation or tab record for the Coordinator folder) never overrides a matched, identity-passing connected terminal, because a connected coordinator always has its own saved conversation.

Rules with a record: when a matched terminal's session id equals the record's id the answer is `keep` (reason `standing-connected`) and every other connected terminal is listed in `extras` (handles), nothing is closed. The `session-id-changed` wait applies only when the standing session is not connected, that is when no matched terminal runs the record's id and a matched terminal runs a different id (for example after `/clear` in the standing tab): answer `wait` with reason `session-id-changed`. With a record and only unmatched terminals the answer is `wait` (`unmatched-terminals`).

Rules with no record, in this order (the order is the answer to the overlap question and the tests pin it): first, when any connected terminal is unmatched, the answer is `unknown` (reason `no-match-for-connected-terminal`); second, when more than one matched terminal is connected, `ambiguous`; third, with exactly one matched terminal, a failed identity check gives `ambiguous` (reason `identity-check-failed`) and a passed identity check gives `keep` (reason `first-seen-recorded`) and writes the record. Every `ambiguous` answer carries `candidates` (session id, last-activity time, label), newest first.

Covers: REQ-1399001, REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_connected.py` passes and covers: a matched terminal with the record's id gives `keep`; the standing session connected plus two other terminals gives `keep` with `extras` of two handles and no tab closed; a launched session now connected, matched, identity-passing, with its own saved conversation and tab record present and no record yet gives `keep` and writes the record, and a second run answers `keep` from the record (this test must fail if saved evidence is allowed to override such a terminal).
- A matched terminal with a session id different from the record's, and no matched terminal with the record's id, gives `wait` with reason `session-id-changed` and never `keep`; with the standing session connected and an extra matched tab on another session the answer stays `keep` with that tab in `extras`.
- A connected terminal with no tab record gives `unknown` when no record exists and `wait` (`unmatched-terminals`) when a record exists, never `keep`.
- A first-seen terminal failing the identity check (claim tab, automation session, `COORD-IronClaude-tools`) gives `ambiguous` with reason `identity-check-failed` and a candidates list; two matched connected terminals and no record give `ambiguous`; one matched passing terminal plus one unmatched terminal and no record gives `unknown` (the stated order, pinned by a parametrized test).
- An unparseable terminal list, an unreadable tab-records directory and a corrupt record each give `unknown` and no file is written; the test asserts that the only file the function ever writes is the first-seen record.

## Task 5: Answer logic when no coordinator terminal is connected

Depends on: Task 4

Continue the same answer function (same evaluation order) for the case where no coordinator terminal is connected or the Coordinator worktree is missing. It writes nothing. In order: a record exists and the worktree is missing gives `wait` (`worktree-missing`), a person decides; a record exists and nothing is connected gives `wait` (`record-no-terminal`); the creation marker is spent and no session has appeared gives `wait` (`marker-spent`), and this comes before any saved-evidence answer; no record, no marker and saved evidence (a saved conversation or a tab record for the Coordinator folder) gives `ambiguous` (`saved-evidence-blocks-create`) with `candidates`, never `create`; with no record, no connected terminal, no marker and no saved evidence the answer is `create` (`no-prior-session`). When the worktree is missing and `--worktree-path` is absent, the saved-evidence check goes by repo name (Task 2); when that pattern cannot be evaluated the answer is `unknown`. The function never launches anything and never reads `worker-list`.

Covers: REQ-1399002, REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_idle.py` passes and covers: the real 2026-12-13 shape (no record, nothing connected, a saved conversation and 30 tab records for the Coordinator folder present, no marker) gives `ambiguous` with candidates and never `create`, and the test fails if the saved-evidence block is removed; the same state with a record gives `wait` (`record-no-terminal`); a new workspace with no evidence and nothing connected gives `create`, and after the marker is spent the next answer is `wait` (`marker-spent`) even when saved evidence has appeared.
- `--worktree-missing` with a record gives `wait` (`worktree-missing`); with no record, no evidence and no marker gives `create`; after the marker is spent gives `wait`; with no worktree path and a planted evidence folder for the repo gives `ambiguous`, not `create`; an unevaluable by-name pattern gives `unknown`.
- Overlapping answers follow the one order stated in Task 4 and this task (unknown, then connected-terminal rules, then worktree-missing, record, marker, evidence, create) and a parametrized test pins that order.
- The function is asserted to perform no file write and no Orca call.

## Task 6: Add the waiting state and the 24-hour alert as a separate step

Depends on: Task 5

Add a separate function (in `src/superclaude/cli/coord_standing/decide.py` or a small `waiting.py` it imports) that takes the finished answer and the state file of Task 1 and returns the answer with the `alert` flag set; the answer functions of Task 4 and Task 5 never call it, so they stay testable without a state file. Rules: the first run that answers `wait` or `ambiguous` writes `waiting_since`; the answer carries `alert: true` once `now - waiting_since` exceeds the bound (default 24 hours, taken from the environment variable `COORD_WAIT_ALERT_SECS`, default 86400) and then at most once per 24 hours, counted from `last_alert`, which is written when an alert is raised; `waiting_since` and `last_alert` are cleared when the answer is `keep` or `create`; an `unknown` answer neither sets nor clears them. The times use a clock parameter so tests can move time without sleeping. The alert only raises a flag in the answer: nothing is launched or changed because of it.

Covers: REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_alert.py` passes and shows: `alert` is false before the bound, true on the first run after it, false again within the next 24 hours, true again after 24 hours from `last_alert`; the same holds for an `ambiguous` host (an `ambiguous` answer is not silent).
- The times persist across a new process or a re-created module object (the test reads them back from the state file) and are cleared by a `keep` or `create` answer.
- A failed launch (marker spent, nothing connected) gives `wait` with reason `marker-spent`, and the alert follows the same bound.
- Setting `COORD_WAIT_ALERT_SECS` to a smaller value moves the bound; an invalid value falls back to 86400 and does not crash.
- A test calls the answer functions of Task 4 and Task 5 with a state directory that does not exist and shows they still answer (the alert step is the only reader and writer of the state file).

## Phase 3: Verb commands and registration

## Task 7: Add the `decide` and `begin-create` commands with the frozen output and exit codes

Depends on: Task 6

Add `src/superclaude/cli/coord_standing/commands.py` with the click group `coordinator_standing_group` (name `coordinator-standing`) and export it from `src/superclaude/cli/coord_standing/__init__.py`. `decide` takes `--repo`, `--worktree-path` (optional when `--worktree-missing` is given), `--worktree-id` or `--worktree-missing`, `--terminals-json`, `--worktrees-json`, `--state-dir`, `--tab-records-dir` and `--projects-dir`, runs Tasks 2 to 6 (the answer, then the alert step), and prints exactly one JSON object `{"schema": "coordinator-standing/1", "repo": ..., "answer": "keep|wait|ambiguous|unknown|create", "session": ..., "extras": [...], "candidates": [...], "reason": ..., "alert": false}` with exit 0 for every answer including `unknown`. The reason codes are `standing-connected`, `first-seen-recorded`, `record-no-terminal`, `unmatched-terminals`, `marker-spent`, `saved-evidence-blocks-create`, `identity-check-failed`, `no-match-for-connected-terminal`, `worktree-missing`, `session-id-changed`, `unreadable-input`, `no-prior-session`. `begin-create --repo <Repo> [--state-dir <dir>]` writes the marker and exits 0 when it wrote it, exit 4 when the marker already exists. A click usage error exits 2; an internal error or a state directory that cannot be written exits 3 with no answer. `decide` and `begin-create` are called by the cron script, which already holds the lock `${HOME}/.aidev/coordinator-ensure.lock`, so they must not take that lock.

Covers: REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_contract.py` passes: it runs the commands through click's test runner and asserts the schema string, the closed set of answers and reason codes, exit 0 for each answer, exit 2 for a missing `--repo`, exit 3 for a state directory that cannot be written, and exit 4 for a second `begin-create`.
- The create-once flow runs end to end in a test: `decide` answers `create`, `begin-create` exits 0, the next `decide` answers `wait` with reason `marker-spent`, a second `begin-create` exits 4.
- An answer value outside the five listed never appears in output (the test enumerates every path of the answer function).
- `decide` run with `--worktree-missing` and no `--worktree-path` is accepted.

## Task 8: Add the person-run `record` and `clear` commands with the shared lock

Depends on: Task 7

In `src/superclaude/cli/coord_standing/commands.py` add `record --repo <Repo> --session <id> [--force]` and `clear --repo <Repo> [--record] [--marker]`. `record` sets the standing record and refuses a session id that has no saved conversation for the Coordinator folder unless `--force` is given; the refusal exits 2 and the message names `--force`. `clear --record` removes only the record, `clear --marker` removes only the spent marker, `clear` with neither option is a usage error (exit 2) and removes nothing, and neither option removes anything it was not named for. Both commands take the same lock the cron and boot runs hold, `${HOME}/.aidev/coordinator-ensure.lock`, through `locked(path, lock_name, timeout)` of `src/superclaude/cli/engine/state.py` (:33; its lock file is `path.parent / lock_name`, so pass a path inside `${HOME}/.aidev` and the name `coordinator-ensure.lock`) with a short timeout; when the lock is held they exit 5 and print "busy, retry". Neither command ever closes a tab or launches a session.

Covers: REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_commands.py` passes: `record` without a saved conversation exits 2 and writes nothing unless `--force`; `record` with a saved conversation writes the record; `clear --record` leaves the marker and `clear --marker` leaves the record (file existence asserted); `clear` with neither option exits 2 and removes nothing.
- With the lock file held by another process (flock in the test), `record` and `clear` exit 5 and change nothing.
- After a spent marker (a failed launch) `clear --marker` makes the next `decide` answer `create` again, and without it the answer stays `wait` with reason `marker-spent` (a person clears the marker; the script never does).
- After a matched terminal runs a new session id (the `/clear` case) the answer is `wait` with reason `session-id-changed`, and `record` with the new id then makes the next `decide` answer `keep`.
- The restart owner step `record --repo IronClaude --session <id>` works against a fixture where the saved conversation exists, which is the path the owner takes to name the standing coordinator before the restart.

## Task 9: Register the verb group on the CLI and update the command roster test

Depends on: Task 7

In `src/superclaude/cli/main.py` add the deferred registration for `coordinator_standing_group` after the `asks_group` block (:593-595), in the same style (import with the `noqa` comment used there, then `main.add_command(coordinator_standing_group, name="coordinator-standing")`). In `tests/cli/test_cli_registration.py` add `"coordinator-standing"` to `EXPECTED_TOP_LEVEL_COMMANDS` (:34) and update the count in the comment above it (currently 20). Check that no other test enumerates the top-level roster by running the whole `tests/cli/` folder.

Acceptance criteria:
- `uv run superclaude coordinator-standing --help` lists `decide`, `begin-create`, `record` and `clear` (the `owned` command is added in Task 10, which extends this check and runs it).
- `uv run pytest tests/cli/ -v` passes, including `test_top_level_commands_equal_expected_roster` in `tests/cli/test_cli_registration.py`.
- `uv run pytest tests/engine/ -v` still passes (the import-boundary and zero-invocation tests in `tests/engine/` do not see the new group as a violation).

## Phase 4: Ownership report

## Task 10: Add the `owned` ownership report

Depends on: Task 7, Task 9

Add `src/superclaude/cli/coord_standing/owned.py` and an `owned --repo <Repo>` command in `src/superclaude/cli/coord_standing/commands.py`. It resolves the Run the way the ask relay does: the Run bound to this terminal through `bind_run` of `src/superclaude/cli/sweep/probes.py` (:482), else the project Run found by `discover_project_run` of `src/superclaude/cli/asks/relay.py` (:244), reporting `unknown` instead of guessing when neither gives exactly one Run. It then reads `orchestration worker-list --run <id> --json` (worker rows carry `resource.worktreeId`, as `src/superclaude/cli/sweep/ledger.py:75` reads them) and the Orca worktree list for the repo, and prints JSON with the Run id, `under_run` (worktrees of the project that have a worker in the Run) and `not_under_run` (the rest). Every Orca call goes through a checked runner built with `checked_runner` from `src/superclaude/cli/asks/policy.py` (:57) and its own `Policy` listing exactly the argv it uses; do not edit `src/superclaude/cli/sweep/ledger.py` or the ask policies. The report is read-only: it attaches nothing, restarts nothing and never gates `decide`. The printed text names its limit: it is a measured report, the coordinator rules (Task 15) decide which listed worktrees get a new agent, and no existing agent is attached to a Run.

Covers: REQ-1399002, REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_owned.py` passes: with a fake Orca, `owned` lists the worktrees of the project that have a worker under the Run as `under_run` and the others as `not_under_run`; a failed `worker-list` read gives a non-zero exit and an error message, not an empty report.
- A test replaces the `worker-list` reader with one that raises on any call, runs `decide` for every answer case of Tasks 4 to 6, and asserts every answer is unchanged and the reader was never called (the session answer does not depend on the ownership report).
- A project with several or no Runs gives `unknown` for the Run and no guess.
- The command issues only the Orca argv listed in its policy (a test passes an unlisted argv and sees it refused).
- `uv run superclaude coordinator-standing --help` lists all five commands (`decide`, `begin-create`, `record`, `clear`, `owned`) and `uv run superclaude coordinator-standing owned --help` exits 0; `uv run pytest tests/cli/ -v` still passes.

## Phase 5: Ask-net automation

## Task 11: Make the ask-net job reuse its session and let `create_args` build a disabled job

In `src/superclaude/cli/asks/net.py` change `create_args` (:31) so the argument at :44 is `"--reuse-session"` instead of `"--fresh-session"`, so later automation runs go to the previous live session of the job and no new coordinator-worktree session is started each run. Give `create_args` a second parameter `enabled` (default true, so the default argv keeps `"--enabled"` at :52 exactly as today); when `enabled` is false the argv has no `--enabled` token and instead carries the option that creates a job switched off (read `orca automations create --help` once to find it, for example an explicit disabled option, and use exactly that; do not invent one). Update every pin that names the old flag or the enabled token in the same change: `tests/asks/test_asks.py` (:573, which asserts `--fresh-session` and `--enabled`), `tests/asks/test_sentinel_pins.py` (:155, asserts `--enabled` in the create argv) and `tests/engine/test_allowlist_asks.py` (:106-108, which asserts exactly one create template built from `net.create_args("<workspace>")`, and :119-122, the malformed-workspace case). `src/superclaude/cli/asks/policy.py` builds `ASK_CONTROL` from `net.create_args` (:29); with the default parameter no policy edit is needed in this task. Confirm that `tests/engine/test_callsite_inventory.py` (`test_the_net_calls_fit_the_control_policy` at :336) and `tests/paid/harness.py` (it builds its argv from `create_args`) still work. The job stays `enabled: false` where it is today; this task does not switch any job on.

Covers: REQ-1399004

Acceptance criteria:
- `uv run pytest tests/asks/ tests/engine/ -v` passes with the argv pin on `--reuse-session`.
- `create_args("path:/x")` contains `--reuse-session` and `--enabled` and does not contain `--fresh-session`; `create_args("path:/x", enabled=False)` contains `--reuse-session`, does not contain `--enabled` and carries the disabled option found in the help; `ASK_CONTROL` still admits the default argv (checked by the existing allowlist test).
- The string `--fresh-session` does not appear in `src/superclaude/cli/asks/net.py` and appears in `tests/asks/test_asks.py` only as the negative assertion; the check is scoped to those files and the tests listed above, because other files (history, docs, the Orca option list) may name the flag for other reasons.
- The argv pins in `tests/asks/test_sentinel_pins.py` and `tests/engine/test_allowlist_asks.py` name `--reuse-session` where they named the old flag and still pass.

## Task 12: Report and migrate an existing job that still starts fresh sessions

Depends on: Task 11

In `src/superclaude/cli/asks/net.py` make `install_net` (:77) report the existing job's `reuseSession` value and return the new status `needs-migration` (with the job's `enabled` value and `reuseSession: false`) when that value is explicitly false. First read one real `orca automations list --json` reply to confirm the field names `reuseSession` and `enabled`; if the real reply carries no `reuseSession` field at all, the report cannot tell the two kinds of job apart, so `install_net` keeps returning `exists` and the command output says so. A listed row without the key is not treated as false: unknown is not false, it returns `exists` exactly as today, so the whole-dict assertions in `tests/asks/test_asks.py` (:563-566 and :596) keep their current expected dict `{"status": "exists", "enabled": ...}`; the fake Orca of that test file is changed to store `reuseSession` and `enabled` from the create argv, so a job the fake created with `--reuse-session` is reported as `exists`. Never edit or enable the job from `install_net`. Add `superclaude asks install-net --migrate` to `install_net_command` in `src/superclaude/cli/asks/commands.py` (:135-146): it recreates the job with `--reuse-session`, passing the existing job's `enabled` value to `create_args` (so a disabled job stays disabled, and a job whose `enabled` key is missing is reported and left alone), and runs only after the owner's go in chat (state this in the command help, as the command does today for first creation). First read `orca automations --help` to find the verb that removes or edits an automation (the paid harness in `tests/paid/harness.py` uses `automations remove`); if no verb exists, stop at the `needs-migration` report and print that the job must be removed by hand; do not invent a verb.

Settle the policy and inventory pins in this task: add the exact removal argv, and a second create template for the disabled variant of `create_args`, to `ASK_CONTROL` in `src/superclaude/cli/asks/policy.py`; change `tests/engine/test_allowlist_asks.py` so the create-template test expects the two templates (:106-108) and the refused list no longer treats the now-allowed removal argv as refused (:123) while still refusing a variant of it; add a row for each new runner call site to the `CALLS` table of `tests/engine/test_callsite_inventory.py` (:62); and read `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` (:484) and make it true again (the harness removal argv must not become admitted by a policy the harness bypasses on purpose, so use a different argv shape or update that test's expectation, whichever the test's own text allows). The recreate is not atomic: when the create step fails after the removal, the command reports `failed` with the exact create argv to run by hand, and the next `install-net` run defines the job again (a deleted job is created again by the existing path).

Covers: REQ-1399004

Acceptance criteria:
- `tests/asks/test_asks.py` has tests showing: `install_net` returns `needs-migration` for a listed job with `reuseSession: false`, returns `exists` for one with `reuseSession: true` and for a row with no `reuseSession` key, and never calls `automations create` or any edit for an existing job.
- With `--migrate` and the fake Orca, a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true; a disabled job stays disabled; a job with no `enabled` key is not recreated and is reported.
- A failed create after a successful removal gives `failed` with the create argv, and a following `install_net` call creates the job (test with the fake).
- Only the argv in the policy runs (the policy test and `uv run pytest tests/engine/ -v` pass), and the tests for `install_net` that existed before (`test_install_creates_the_job_once_and_is_a_no_op_when_it_exists`, `test_a_deleted_job_is_defined_again_for_the_next_run`, `test_dry_run_creates_nothing_and_a_failed_list_never_creates`, `test_a_disabled_job_is_reported_not_switched_on`) still pass.
- The test list does not include a "two scheduled runs add no second session" test, because the schedule is Orca's and a fake cannot run it; only the argv pin and the `needs-migration` status are tested.

## Phase 6: The temporary handoff command

## Task 13: Add the temporary `/sc:handoff` command (v0) with its own tests

Create `src/superclaude/commands/handoff.md`, the one source of truth for the command; it is a command only (no `## Activation` section and no skill), so the command-to-skill check of `make lint-architecture` does not apply to it. The file opens with a `---` frontmatter line (`tests/commands/test_frontmatter_delimiters.py` requires it) and carries the keys `name: handoff`, `description`, `category` and `complexity`, as `src/superclaude/commands/explain.md` shows. Its body has a short purpose, the usage line `/sc:handoff <session-log-path> [--output <file>]`, a `## Prompt` section and a short boundaries note. The input is one session log (a Claude transcript `.jsonl` or any text log); the output is one handoff document written to `--output` or, when absent, to `.dev/handoffs/<log file name>.md` under the current directory, and the command prints the path it wrote. The default path and the `--output` flag are choices of this plan (the owner named neither). The `## Prompt` section is the only text under that heading and has one to three non-blank lines; its meaning (wording fixed here): read the log; extract, concisely and in order of importance, everything the next agent needs to resume the work (the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems and the exact next steps); never copy a token, password, key or credential into the document; state only what the log shows. Not in v0: no skill, no `## Unattended mode` section, no scoring of the log, no merge of several logs (the coordinator picks one log before it calls the command); these belong to the v2 issue. The file names no `src/superclaude/` path. Run `make sync-dev` to copy it to `.claude/commands/handoff.md` and confirm with `make verify-sync`; the `.claude/` copy is never staged and no plugin mirror is made (22 of 41 commands are mirrored and parity is pinned for five named commands only).

Covers: REQ-1399002

Acceptance criteria:
- `tests/commands/test_handoff_command.py` passes with `uv run pytest tests/commands/test_handoff_command.py -v` and checks: the file starts with `---`; `name` equals the file name; the `## Prompt` section has at most three non-blank lines; the file names the session log and states the credential rule; it contains no `src/superclaude/` path; and `list_available_commands()` of `src/superclaude/cli/install_commands.py` (:163) lists `handoff`.
- `uv run pytest tests/commands/ tests/unit/test_cli_install.py -v` passes (the frontmatter test and the install listing see the new file).
- `make sync-dev` then `make verify-sync` pass, and `make lint-architecture` still passes.
- No `src/superclaude/` path appears in the command text and the `.claude/` copy is not added to any staging command.

## Task 14: Update the two existing tests that a new shipped command makes fail

Depends on: Task 13

Adding `handoff` as a shipped command breaks two existing tests; update both in the same change. First, `tests/skills/test_release_testing_coverage.py` (function `coverage_problems`, :174, over the names `list_available_commands()` returns) requires every shipped command to sit in exactly one `covers` cell of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and to have a `#### cmd: <name>` heading in that row's step file under `docs/testing/release/` (the pattern is `cmd:explain` in the `covers:` line 3 and the heading near line 41 of `docs/testing/release/G11-code-quality-audit.md`). Add `cmd:handoff` to an existing row (the code-quality row of that file is the natural one) and add its `#### cmd: handoff` heading to that row's step file; a new row would also touch the row-count, safety and complexity tests, so do not add one. Also add `src/*/commands/handoff.md` to that row's `paths` cell (catalogue line 15) so the row reruns after a change to the command, and update the command count wording in `docs/testing/release/G11-code-quality-audit.md` (line 13 says "The five commands"). Second, `tests/recommend/test_routing_refresh.py`: add `handoff` to the set `_POST_REFRESH_ADDITIONS` (:37) so the assertion at :662 holds. Then run the wider folders to catch a third command-count assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_coverage.py tests/recommend/test_routing_refresh.py -v` passes.
- `uv run pytest tests/skills tests/recommend tests/commands tests/unit/test_cli_install.py` passes, or each failure left is shown to exist before this change (compare with a run on the branch point).
- The step file has exactly one `#### cmd: handoff` heading and the catalogue lists `cmd:handoff` in exactly one `covers` cell.

## Phase 7: Coordinator rules and the interface document

## Task 15: Add the restart, ownership and restart-the-agents rules to the worker contract and its test

Depends on: Task 10, Task 12, Task 13, Task 14

In `src/superclaude/core/WORKER-CONTRACT.md`, in `### Run rule` (:97) add bullets for the restart rule: after a restart or resume the coordinator is the standing session that `superclaude coordinator-standing decide` reports as `keep`; a coordinator session never starts another coordinator session, another Run or an automatic second session; a session that finds itself among `extras` or not matched to the record reports to the person and does nothing else. Add the ownership and restart-the-agents rule: after `run-current` and `run-use` the coordinator runs `superclaude coordinator-standing owned --repo <RepoName>`, records the result in its run note and reports the worktrees not under the Run to the person; for each worktree under `not_under_run` it decides whether it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); only for those worktrees it restarts an agent, as a new agent inside its Run through `worker-start --worktree path:<exact path> --agent claude --spec <brief>`; an inactive worktree, or one it has no reason to interact with, gets no agent and is named in the run note. Before the start it finds the prior work: the saved logs of that worktree are found from the ccsession tab records whose line 2 is the worktree path (line 1 is the session id) and looked up by session id in the Claude project folders (`~/.claude/projects/*/<session id>.jsonl`), not by building the folder name; with one prior work agent that log is the input, with several the coordinator picks the most relevant (the issue or branch of the worktree, the most recent activity) from file metadata and the first and last user messages and not by reading whole logs, and says why in its run note; when it cannot pick one it reports to the person and starts nothing. It then runs `/sc:handoff <log> --output <absolute path>` and the brief it sends follows the brief duties of this contract (the `Command:` line, the report directory, the blocked-gate policy line, the commit authorization quoted word for word, the statement that no other outward action can be authorized, the worktree placement) and names the handoff document to Read by its absolute path as its first content line. Guard: before the start it counts the live agents of the worktree as the handoff duty's count step does; a live old agent is retired only under the closure clause, which usually does not cover an old agent that Orca restored (no handoff record), so in that case the coordinator reports the terminal to the person and starts nothing until the person has closed it. At each later wake it re-counts the live agents of the worktrees it restarted and reports a second agent with its terminal handle, closing nothing. State plainly that the coordinator never attaches an existing agent or terminal to a Run. In the ask-net bullets (:154-159) mention that `install-net` creates the job with `--reuse-session` and that `install-net --migrate`, after the owner's go, replaces an old job that still starts fresh sessions. In `tests/skills/test_worker_contract.py` add `RULE_PHRASES` entries (:25) for the restart rule, the ownership rule and the restart-the-agents rule (only needed worktrees, inactive ones left alone, a handoff document from one log, live old agent only under the closure clause, re-count at each wake, no attach) so removing a phrase fails the test, and keep every existing test passing: they parametrize over all `RULE_PHRASES` (:1514, :1812), so use the rule wording the other checks accept (for example, use MUST where a sibling rule does). Do not add a path of the form `src/superclaude/...` inside the contract text (the contract is installed to `~/.claude/`).

Covers: REQ-1399001, REQ-1399002, REQ-1399003

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including new tests that fail when a restart-rule, ownership-rule or restart-the-agents phrase is removed (a mutation test in the style of `test_rule_check_fails_when_rule_removed`).
- The contract text names `decide`, `keep`, `extras`, `owned`, `run-current`, `run-use`, `worker-start` and `/sc:handoff`, states that the coordinator never starts a second coordinator or Run, states that only needed worktrees are restarted and inactive ones are left alone, and states that no existing agent or terminal is attached to a Run.
- The contract text says a live old agent that the closure clause does not cover blocks the restart of that worktree until a person closes it, and that a re-count at each wake reports a second agent without closing anything.
- `test_contract_names_the_safety_net_job_as_the_installer_defines_it` (`tests/skills/test_worker_contract.py:2010`) still passes, and `uv run pytest tests/skills -v` passes.

## Task 16: Write the interface document for the Coder script and the owner check

Depends on: Task 7, Task 8, Task 10, Task 15

Create `docs/developer-guide/coordinator-standing-interface.md`, the text the coordinator posts on Coder issue 531 (issues 516 and 531 and 552 are sub-issues of issue 1399 and close together). Write it from the shipped verb, not from memory: the call line (arguments of `decide`, with the script calling the verb by its absolute install path because cron has no login PATH), the JSON output with reason codes, the other commands, the exit-code table with the script's reaction (a verb failure logs `FAIL`, sets `fail=1` and launches nothing; a missing verb, empty or invalid JSON or an unknown schema is also a verb failure), the answer-to-action table (on `create` the script re-fetches the terminal list into fresh files, calls `decide` again on them and only if it again answers `create` calls `begin-create` and only if that exits 0 launches, with the second `decide` coming before `begin-create`; a failed launch keeps the marker spent), where the call goes in the script (the branch check at the early return stays upstream with its exit 1; the `other` coordinator check stays upstream of the verb; the call for the missing-worktree launch path comes after the `other` check and before the missing-row block, `begin-create` immediately before `orca worktree create`; the session launch path keeps its comment, `created` shortcut and `other` check and calls the verb in place of the grace and launch block; the script's `case` has a default branch that launches nothing), and the eleven conformance fixtures the Coder test runs with a stub verb. Also state: the deploy order (install the verb on a workspace before the changed script runs, because a missing verb fails closed with no launch and exit 1; install `/sc:handoff` before the coordinator uses the restart rule); that resume is met only by Orca's own restore and that resume by id is a named follow-up (whether Coder 531 closes on the `wait` behaviour or stays open is for the coordinator to settle when it posts); the first-seen risk (an old coordinator tab restored late could be recorded as the standing session on a workspace with no record, with `record` as the correction); the follow-up that the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`, while the verb's identity check is case-insensitive; the owner check (the owner closes every extra Claude tab of the Coordinator worktree except the standing one, records the standing session with `record`, restarts; done when `decide` answers `keep` with that session, exactly one coordinator terminal is connected and `extras` is empty, no marker was written, the coordinator rebinds with `run-current` and `run-use` and the `owned` report lists every worktree of the project with those not under the Run named, each needed worktree without a live old agent has a new agent in the Run started with a handoff document, a needed worktree whose old agent is still live is reported and gets its agent after a person closes the old tab, and the inactive worktrees have no new agent and are named in the run note); and the reading of the owner's acceptance: every worktree is either under the Run, reported as blocked by a live old agent, or reported as left alone, and none is silently skipped, which is the plan's reading of the acceptance together with the owner's restart answer and which the coordinator confirms with the owner when it posts.

Covers: REQ-1399003, REQ-1399005

Acceptance criteria:
- `docs/developer-guide/coordinator-standing-interface.md` exists and quotes every argument, answer value, reason code and exit code that the code of Task 7 and Task 8 defines (a reviewer can compare the document with the output of `uv run superclaude coordinator-standing decide --help`).
- The document names Coder 516, 531 and 552 as the sub-issues, says that the edit of `coordinator-ensure` belongs to the Coder coordinator and is not part of this branch, and lists the eleven conformance fixtures with the second-`decide` fixture and the stub answering an unlisted value.
- The document states the owner's 24-hour alert bound, the spent marker after a failed launch, the restart rule with its handoff step, the blocked case of a live old agent, and the case-sensitive title-test follow-up, and carries no instruction to stage `.claude/` files.
- The document contains no secret, token or credential and no absolute path other than the install path of the verb in the call line.
```

### src/superclaude/cli/asks/net.py:28-100

```python
Runner = Callable[[list[str]], tuple[int, str]]


def create_args(workspace: str) -> list[str]:
    """The ``orca automations create`` argv; ``workspace`` is the coordinator's worktree selector."""
    return [
        "automations",
        "create",
        "--name",
        NET_NAME,
        "--trigger",
        TRIGGER,
        "--provider",
        "claude",
        "--workspace",
        workspace,
        "--fresh-session",
        f"--extra-agent-args={MODEL_ARGS}",
        "--precheck",
        PRECHECK,
        "--precheck-timeout",
        str(PRECHECK_TIMEOUT_S),
        "--prompt",
        PROMPT,
        "--enabled",
        "--json",
    ]


def list_automations(runner: Runner) -> list[dict]:
    """The automations Orca lists; raises ``RuntimeError`` when the list cannot be read."""
    try:
        code, out = runner(["automations", "list", "--json"])
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise RuntimeError(
            f"orca automations list failed: {type(exc).__name__}"
        ) from None
    result = data.get("result") if isinstance(data, dict) else None
    rows = result.get("automations") if isinstance(result, dict) else None
    if code != 0 or not isinstance(rows, list):
        raise RuntimeError("orca automations list returned no automations list")
    return [r for r in rows if isinstance(r, dict)]


def find_net(rows: list[dict]) -> dict | None:
    return next((r for r in rows if r.get("name") == NET_NAME), None)


def install_net(runner: Runner, workspace: str, dry_run: bool = False) -> dict:
    """Create the job when it is absent. Returns ``{"status": ...}``.

    ``exists`` (nothing changed), ``created``, ``would-create`` (dry run) or ``failed``. An
    existing job that is disabled is reported (``enabled`` false), never switched on here.
    """
    try:
        existing = find_net(list_automations(runner))
    except RuntimeError as exc:
        return {"status": "failed", "reason": str(exc)}
    if existing is not None:
        return {"status": "exists", "enabled": existing.get("enabled")}
    argv = create_args(workspace)
    if dry_run:
        return {"status": "would-create", "argv": argv}
    try:
        code, out = runner(argv)
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError):
        return {"status": "failed", "reason": "orca automations create did not answer"}
    if code != 0 or not isinstance(data, dict) or data.get("ok") is not True:
        return {"status": "failed", "reason": "orca automations create was refused"}
    return {"status": "created"}

```

### tests/asks/test_asks.py:540-600

```python

    def __init__(self, rows):
        self.rows = rows
        self.calls: list[list[str]] = []

    def __call__(self, args):
        self.calls.append(args)
        if args[:2] == ["automations", "list"]:
            return 0, json.dumps(
                {"ok": True, "result": {"automations": list(self.rows)}}
            )
        if args[:2] == ["automations", "create"]:
            self.rows.append({"name": args[args.index("--name") + 1], "enabled": True})
            return 0, json.dumps({"ok": True, "result": {}})
        return 1, ""

    def creates(self):
        return [c for c in self.calls if c[:2] == ["automations", "create"]]


def test_install_creates_the_job_once_and_is_a_no_op_when_it_exists():
    orca = FakeOrca([])
    assert net.install_net(orca, "path:/x/coordinator") == {"status": "created"}
    assert net.install_net(orca, "path:/x/coordinator") == {
        "status": "exists",
        "enabled": True,
    }
    argv = orca.creates()[0]
    assert len(orca.creates()) == 1
    assert argv[argv.index("--name") + 1] == net.NET_NAME
    assert argv[argv.index("--trigger") + 1] == "*/5 * * * *"
    assert argv[argv.index("--precheck") + 1] == "superclaude asks relay --check"
    assert argv[argv.index("--workspace") + 1] == "path:/x/coordinator"
    assert "--fresh-session" in argv and "--enabled" in argv and argv[-1] == "--json"
    assert "opus" not in " ".join(argv)


def test_a_deleted_job_is_defined_again_for_the_next_run():
    """Simulated lapse: the job disappears from Orca; the installer defines a new one (M2)."""
    orca = FakeOrca([])
    net.install_net(orca, "path:/x")
    orca.rows.clear()  # the job was deleted, or Orca lost it
    assert net.install_net(orca, "path:/x") == {"status": "created"}
    assert len(orca.creates()) == 2
    assert net.find_net(net.list_automations(orca)) is not None


def test_dry_run_creates_nothing_and_a_failed_list_never_creates():
    orca = FakeOrca([])
    out = net.install_net(orca, "path:/x", dry_run=True)
    assert out["status"] == "would-create" and orca.creates() == []
    assert net.install_net(lambda a: (1, "not json"), "path:/x")["status"] == "failed"


def test_a_disabled_job_is_reported_not_switched_on():
    orca = FakeOrca([{"name": net.NET_NAME, "enabled": False}])
    assert net.install_net(orca, "path:/x") == {"status": "exists", "enabled": False}
    assert orca.creates() == []


def test_net_status_reports_a_missing_job_and_a_lapsed_scan():
```

### src/superclaude/cli/engine/state.py:25-79

```python
LOCK_TIMEOUT_SECONDS = 10


class LockTimeout(Exception):
    """The ledger lock was not free within the timeout."""


@contextlib.contextmanager
def locked(
    path: Path, lock_name: str, timeout: float = LOCK_TIMEOUT_SECONDS
) -> Iterator[None]:
    """Exclusive ``flock`` on the sidecar ``run-ledger.lock``; ``LockTimeout`` after ``timeout`` s.

    ``lock_name`` picks another sidecar in the same folder: the ask ledger of issue 980 takes
    its own lock (``asks.lock``) and so never waits on this ledger's.
    """
    # Imported here, not at module level: ``main`` imports this module for every command, so a
    # platform without fcntl must still import the CLI.
    import fcntl  # shortcut: fcntl is Linux and macOS only, add msvcrt locking if Windows is ever needed

    lock_file = Path(path).parent / lock_name
    lock_file.parent.mkdir(parents=True, exist_ok=True)
    with open(lock_file, "a") as handle:
        deadline = time.monotonic() + timeout
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise LockTimeout(
                        f"lock {lock_file} not free within {timeout} s"
                    ) from None
                time.sleep(0.05)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def write_atomic(path: Path, data: dict) -> None:
    """Temp file in the same folder, ``fsync``, ``os.replace``; the temp file never survives a failure."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp.{os.getpid()}")
    try:
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=1)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
```

### src/superclaude/cli/asks/policy.py:21-69

```python
# Read: the project Run lookup and the origin remote name, both of ``relay``. ``orchestration
# run-current`` is not here: ``_resolve_run`` reaches it through ``probes.bind_run``, which the
# sweep's ``ALLOWED_ORCA`` checks. The git read is checked by the static test only, not at run time.
ASK_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))
ASK_READ_GIT = Policy((("remote", "get-url", "origin"),))  # the arguments after ``git``

# Control plane: the two ``automations`` calls of ``net``. The create shape is built from
# ``net.create_args`` so the two cannot drift; the workspace is one token that is not a flag.
ASK_CONTROL = Policy(
    (("automations", "list", "--json"), tuple(net.create_args("<workspace>"))),
    {"<workspace>": r"[^-].*"},
)

# Send: ``relay.orca_send``. Subject and body are free text (newlines allowed); the target is one Run.
ASK_SEND = Policy(
    (
        (
            "orchestration",
            "send",
            "--to",
            "<to>",
            "--type",
            "status",
            "--subject",
            "<subject>",
            "--body",
            "<body>",
            "--json",
        ),
    ),
    {"<to>": f"run:{RUN_ID_RE}", "<subject>": r".*", "<body>": r".*"},
)

Runner = Callable[[list[str]], tuple[int, str]]


def checked_runner(policy: Policy, lookup: Callable[[], Runner]) -> Runner:
    """A runner that checks the argv against ``policy`` and only then calls ``lookup()``.

    ``lookup`` returns the unchecked runner and is called for each argv, so the name it reads is
    looked up at call time. A rejected argv raises ``ArgvRejected`` before any process starts.
    """

    def run(argv: list[str]) -> tuple[int, str]:
        check(policy, argv)
        return lookup()(argv)

    return run
```

### src/superclaude/cli/asks/commands.py:135-162

```python
@asks_group.command("install-net")
@click.option(
    "--workspace",
    required=True,
    help="The coordinator's worktree selector, e.g. path:/x.",
)
@click.option("--dry-run", is_flag=True, help="Print the Orca command; create nothing.")
def install_net_command(workspace: str, dry_run: bool) -> None:
    """Create the recurring Orca automation when it is absent. Needs the owner's go in chat first."""
    result = net.install_net(control_runner, workspace, dry_run)
    click.echo(json.dumps(result, indent=1))
    sys.exit(0 if result["status"] != "failed" else 1)


@asks_group.command("net-status")
def net_status_command() -> None:
    """Say whether the automation exists and when the last complete scan was; exit 1 on a lapse."""
    result = net.net_status(
        control_runner, run_ledger.last_scan(run_ledger.ledger_path(None)), _now()
    )
    click.echo(json.dumps(result, indent=1))
    healthy = (
        result["installed"] is True
        and result["enabled"] is not False
        and result["lapsed"] is False
    )
    sys.exit(0 if healthy else 1)
```

### src/superclaude/cli/main.py:585-612

```python
from superclaude.cli.sweep import sweep_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(sweep_group, name="sweep")

from superclaude.cli.contract import contract_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(contract_group, name="contract")

from superclaude.cli.asks import asks_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(asks_group, name="asks")

from superclaude.cli.engine.cli import engine_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(engine_group, name="engine")


from superclaude.cli.review import review_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(review_group, name="review")

from superclaude.cli.observe.commands import observe_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(observe_group, name="observe")

from superclaude.cli.estimate.cli import estimate_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(estimate_group, name="estimate")
```

### tests/engine/test_allowlist_asks.py:85-135

```python
def test_the_read_policies_refuse_extra_reordered_and_other_tokens(policy, argv):
    with pytest.raises(ArgvRejected):
        check(policy, argv)


# --- control plane -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "argv",
    [
        ["automations", "list", "--json"],
        net.create_args("id:abc"),
        net.create_args("path:/home/coder/workspaces/worktrees/Iron Claude/coord"),
        net.create_args("coordinator"),
    ],
)
def test_the_control_policy_accepts_what_net_runs(argv):
    check(CONTROL, argv)


def test_the_create_template_is_built_from_net_create_args():
    created = [t for t in CONTROL.templates if t[1] == "create"]
    assert created == [tuple(net.create_args("<workspace>"))]


@pytest.mark.parametrize(
    "argv",
    [
        [*net.create_args("id:abc"), "--x"],  # an extra token
        ["automations", "list", "--json", "--x"],
        ["--json", "automations", "list"],  # reordered
        ["list", "automations", "--json"],
        [*net.create_args("id:abc")[:2], *reversed(net.create_args("id:abc")[2:])],
        net.create_args(
            "--enabled"
        ),  # a malformed placeholder: the workspace is a flag
        net.create_args(""),  # an empty workspace
        ["automations", "remove", "--id", "x", "--json"],
        ["automations", "runs", "--json"],
    ],
)
def test_the_control_policy_refuses_extra_reordered_and_malformed(argv):
    with pytest.raises(ArgvRejected):
        check(CONTROL, argv)


def test_a_changed_create_literal_is_refused():
    argv = net.create_args("id:abc")
    argv[argv.index("--provider") + 1] = "codex"
    with pytest.raises(ArgvRejected):
```

### tests/skills/test_release_testing_coverage.py:132-240

```python
def shipped_names() -> dict[str, str]:
    """Every shipped name (written as in the catalogue) and where the installer lists it."""
    from superclaude.cli.install_agents import list_available_agents
    from superclaude.cli.install_commands import list_available_commands
    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS, _LEGACY_SCRIPTS
    from superclaude.cli.install_skill import list_available_skills
    from superclaude.cli.main import main

    names: dict[str, str] = {}
    for kind, source, found in (
        ("cmd", "list_available_commands()", list_available_commands()),
        ("agent", "list_available_agents()", list_available_agents()),
        ("skill", "list_available_skills()", list_available_skills()),
        ("hook", "_FRESHNESS_SCRIPTS", _FRESHNESS_SCRIPTS),
        ("hook", "_LEGACY_SCRIPTS", _LEGACY_SCRIPTS),
        ("cli", "main.commands", sorted(main.commands)),
    ):
        for name in found:
            names[f"{kind}:{name}"] = source
    # The two ccsession hooks are installed from the skill, with the skill's name as prefix.
    hooks = PACKAGE / "skills" / "ccsession-tag" / "hooks"
    for path in sorted(p for p in hooks.iterdir() if p.is_file()):
        names[f"hook:ccsession-{path.name}"] = "skills/ccsession-tag/hooks/"
    return names


def tracked_files() -> list[str]:
    git = shutil.which("git")
    if git is None:
        pytest.skip("git is not installed")
    out = subprocess.run(
        [git, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8", "surrogateescape")
    return [f for f in out.split("\0") if f]


# --- the checks --------------------------------------------------------------------------


def coverage_problems(rows: list[Row], shipped: dict[str, str]) -> list[str]:
    """Every shipped name in exactly one `covers` cell; every covered name is shipped."""
    owners: dict[str, list[str]] = {}
    for row in rows:
        for name in row.covers:
            owners.setdefault(name, []).append(row.id)
    problems = []
    for name, source in sorted(shipped.items()):
        ids = owners.get(name, [])
        if not ids:
            problems.append(
                f"{name} is shipped ({source}) but is in no `covers` cell: {FIX}"
            )
        elif len(ids) > 1:
            problems.append(
                f"{name} is in the `covers` cells of {', '.join(ids)}: keep it in one row"
            )
    for name, ids in sorted(owners.items()):
        if name not in shipped:
            problems.append(
                f"{name} in the `covers` cell of {ids[0]} is not shipped (renamed or "
                f"removed): fix the name in `templates/catalogue.md` and its step file"
            )
    return problems


def step_file_problems(rows: list[Row], root: Path) -> list[str]:
    problems = []
    for row in rows:
        if not row.steps.startswith(f"{STEP_DIR}/"):
            problems.append(f"row {row.id}: `steps` is not under {STEP_DIR}/")
        elif not (root / row.steps).is_file():
            problems.append(f"row {row.id}: the step file {row.steps} does not exist")
    return problems


def heading_problems(rows: list[Row], root: Path) -> list[str]:
    """One `#### <kind>: <name>` heading for each covered name, in the row's step file."""
    problems = []
    for row in rows:
        text = step_text(root, row)
        if text is None or not row.covers:
            continue
        found: Counter[str] = Counter()
        for _tier, heading in scan_steps(text):
            m = ENTRY.fullmatch(heading)
            if m:
                found[f"{m.group(1)}:{m.group(2)}"] += 1
        for name in row.covers:
            kind, _, short = name.partition(":")
            if found[name] != 1:
                problems.append(
                    f"{name} (row {row.id}) has {found[name]} headings "
                    f"`#### {kind}: {short}` in {row.steps}, expected one: {FIX}"
                )
        for name in sorted(found):
            if name not in row.covers:
                problems.append(
                    f"{row.steps} has a heading for {name}, which is not in the "
                    f"`covers` cell of row {row.id}: {FIX}"
                )
    return problems


def path_problems(rows: list[Row], files: list[str]) -> list[str]:
    """Every `paths` glob matches a real file; the matcher is the one of record.sh."""
    problems = []
```

### tests/recommend/test_routing_refresh.py:30-40

```python
_SKILLS = _REPO / "src/superclaude/skills"
_PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
# Commands shipped after the frozen routing-refresh research package was written:
# issue #323 (codegraph adoption, Phase 3) adds /sc:graph and /sc:impact, and
# issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
# /sc:worktrees, and issue #785 adds /sc:coordinator. The package is frozen, so the
# shipped set is compared minus these additions.
_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "release", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
# Commands removed after the frozen package was written: /sc:spawn (replaced by
# Orca), build, save, load, improve, cli-portify, index, index-repo and
# review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,
```

### tests/recommend/test_routing_refresh.py:650-665

```python
                    "report": "analyses/" + report.rsplit("/", 1)[1],
                }
            )
    commands = _data()["commands"]
    assert commands == rows
    inventory = json.loads((spec.parent / "inventory.json").read_text("utf-8"))
    names = {c["name"] for c in commands}
    assert names == set(inventory["commands"])
    assert set(inventory["retired_commands"]) == _RETIRED
    active = {c["name"] for c in commands if c["history"].startswith("Active")}
    assert (len(active), len(names - active)) == (43, 4)
    shipped = {p.stem for p in _COMMANDS.glob("*.md") if p.name != "README.md"}
    assert shipped - _POST_REFRESH_ADDITIONS == active - _POST_REFRESH_REMOVALS
    for command in commands:
        if command["name"] in _RETIRED:
            assert "R" in command["history"].split("; ", 1)[1].split("+")
```

### docs/testing/release/G11-code-quality-audit.md:1-45

~~~~
# Code quality, docs, audit

covers: cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator

Read `README.md` of this folder first (entry format, markers, safety rules). This group has no command line tool and no script, so all of its entries are Tier C: text typed into a live session of the INSTALLED candidate, with `HOME` set to the throwaway HOME that holds the install (`~/.claude/...` below is that copy). Every entry works in a scratch project that Step 1 builds, so no real repository is edited. The 5.0.0 guides have no text for these commands, so all of it is new.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/audit/` (the audit pipeline, its agents, checkpoints and budget), `tests/agents/test_agent_frontmatter_policy.py`.

## Steps

### Tier A - read-only smoke on the installed candidate

None. The five commands and the five agents have no command line leaf to run; their floor is the live session below.

### Tier B - a script run with fed input in a throwaway HOME

None, for the same reason.

### Tier C - a live, interactive session of the installed candidate

#### Step 1: scratch project

**Do:**

```bash
S=$(mktemp -d /tmp/rt-g11.XXXXXXXX); echo "S=$S"
mkdir -p "$S/proj/src" "$S/proj/checks" && cd "$S/proj" && git init -q .
printf '__pycache__/\n.pytest_cache/\n' > .gitignore
printf 'import os\nimport sys\n\n\ndef add(a, b):\n    return a + b\n' > src/calc.py
printf 'import sys\nsys.path.insert(0, "src")\nfrom calc import add\n\n\ndef test_add():\n    assert add(1, 2) == 3\n' > checks/test_calc.py
git add -A && git -c user.name=rt -c user.email=rt@example.invalid commit -qm fixture
git status --porcelain | wc -l; git diff --stat | wc -l
```

**Expected result:** the last two lines are `0` and `0`: a clean scratch repository with `src/calc.py` (two unused imports and one function `add`) and one test.

Start the live session with `$S/proj` as its working folder and keep it for every entry below, in the order given. After each entry, `git diff --stat` must print nothing (no tracked file edited); the entries that write say which new file they expect.

**Result:** (the runner fills this in)

#### cmd: explain

**Do:**

```text
~~~~

## Coverage slice

| Requirement | Source | Spec line | Status | Matched task |
|---|---|---|---|---|
| REQ-1399001 | parsed | source.md:20 | covered | Task 3,Task 4,Task 15 |
| REQ-1399002 | parsed | source.md:21 | covered | Task 4,Task 5,Task 6,Task 10,Task 13,Task 15 |
| REQ-1399003 | parsed | source.md:22 | covered | Task 8,Task 10,Task 15,Task 16 |
| REQ-1399004 | parsed | source.md:23 | covered | Task 1,Task 5,Task 7,Task 11,Task 12 |
| REQ-1399005 | parsed | source.md:24 | covered | Task 16 |
| INF-004 | inferred | source.md:3 | UNMAPPED | - |
| INF-031 | inferred | source.md:177 | UNMAPPED | - |
