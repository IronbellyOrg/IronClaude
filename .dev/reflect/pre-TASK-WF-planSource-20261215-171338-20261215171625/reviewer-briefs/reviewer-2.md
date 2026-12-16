# Reviewer brief 2 (qa, model class haiku)

You audit a PLAN (the tasklist) against its driving SPEC before any code is written (UC-1, pre-execution). Read-only: edit nothing, run no shell or git. Judge the plan, not the spec's wisdom. Look for concrete defects: a spec requirement the plan drops or contradicts, acceptance criteria that cannot be satisfied or checked in the order the plan runs the tasks, a task that cites repo facts (files, symbols, line numbers, test names) that are wrong or would break existing tests, forward or missing dependencies, and violations of the plan gate rules (no checkbox or numbered lines; each REQ id on a Covers line inside a task body and nowhere else). Verify every repo claim you cite by Reading the file; a citation you did not Read is an [INFERRED] claim and must say so. Grade each finding by consequence: blocking only when correcting it would change a required behaviour, an acceptance check or a named decision (or it is a safety/data-loss risk); a real but non-blocking weakness is MAJOR with blocking false; wording or form only is MINOR. A zero-finding result is valid only if you state what you checked. Return your complete card as your final message (the orchestrator saves it); do not write any file.

Persona: qa. Focus on coverage and acceptance: Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check that every acceptance bullet is observable and testable, and that each task stands alone (names the files it needs).

## T1 card excerpt

## Coverage summary (Step 1B.0, deterministic; matrix at artifacts/coverage-matrix.json)

- Parsed requirements: 5 (REQ-1399001 to REQ-1399005), all matched by exact `Covers:` lines. `coverage_pct` = 1.0.
- Inferred requirements (Pass 2, quote-pinned): 38. `coverage_pct_union` = 0.9535, `S_dev_density` (union) = 0.0465.
- Unmapped inferred rows: INF-004 (the plan must not contain a task that edits the Coder repository, source.md:3) is a prohibition carried by the plan Constraints (tasklist:19) and no task edits that repository, which is intended; INF-031 (the IronClaude repo ships the table as a contract test, source.md:177) is covered in substance by Task 7 acceptance (tasklist:128-131) but the wording differs.
- Weak containment matches worth a human look: INF-009 (the verb never resumes anything, source.md:49) matched Task 5 at ratio 0.6 but is really carried by Task 16 prose (tasklist:248-ff); INF-025 (the migration never switches a job on) matched Task 12 at ratio 0.6 and is pinned in Task 12 acceptance.
- `S_scope` = 16 tasks, `S_domains` = 3 (code under `src/`, tests under `tests/`, docs under `docs/`).

## Routing

- `coverage_degraded: parsed-sparse` (38 inferred > 5 parsed) is a table-wide pre-filter: no Tier 1 stop may fire. Independently, `S_domains` = 3 triggers section 5.3 rule 4 and `S_scope` 16 exceeds the T1 ceiling. Decision: Tier 2.

## Findings (grounded; each cites a line that was Read)

- F1. Task 11 asks `create_args` to build a disabled job when `enabled` is false and to use "the option that creates a job switched off (read `orca automations create --help` once to find it ...; do not invent one)" (tasklist:180), and Task 12 depends on it to keep a disabled job disabled (tasklist:186-ff). The plan gives no outcome when `orca automations create` has NO such option: Task 11's acceptance still requires `create_args("path:/x", enabled=False)` to carry "the disabled option found in the help" (tasklist:186), which cannot be satisfied then, and Task 12's rule "a disabled job stays disabled" has no fallback (only the removal-verb fallback exists). The implementer would have to guess.
- F2. Task 16's last acceptance bullet requires "no absolute path other than the install path of the verb in the call line" (tasklist:260), while the same task requires quoting the answer-to-action table and where the call goes in the script, and the owner check, whose natural wording names `/usr/local/bin/coordinator-ensure` and the lock file `${HOME}/.aidev/coordinator-ensure.lock`; whether those count as absolute paths is undefined, so the bullet may fail a correct document.
- F3. Task 5 says it "Continue[s] the same answer function" as Task 4 (tasklist:88) and its acceptance says "The function is asserted to perform no file write and no Orca call" (tasklist:100), while Task 4 states the same function writes the first-seen record (tasklist:69-75). The two statements are only consistent if the first-seen branch is a separate callee; the plan does not say the assertion applies to the no-terminal branch only.
- F4. Task 14 acceptance says to compare failures "with a run on the branch point" (tasklist:229) but gives no command or how to get that baseline (no worktree may be created by the plan's own rules).
- F5. Task 15 changes three rules, the ask-net bullets and the test in one task (tasklist:234-ff) with a long body; it stands alone (it names every file) but is the largest single blast radius in the plan.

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

### .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:1-357

~~~~
# Plan source for issue 1399: coordinator session is not resumed after a workspace restart and coordinator sessions multiply

Goal: build the implementation plan for the IronClaude branch of issue 1399 from the repaired fix proposal below (version r3, which adds the owner's answer on the restart rule and the temporary `/sc:handoff` command) and the issue's acceptance criteria. This is a plan only: no code is written and nothing is committed. The plan covers the IronClaude side only; the edit of the Coder script `coordinator-ensure` belongs to the Coder coordinator (Coder 531 and 552), and the plan must not contain a task that edits the Coder repository.

Planning constraints:

- All IronClaude fixes for this issue are in one branch: the new `superclaude` verb group and its tests, the ask-net automation change with its migration, the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` (restart rule, ownership rule and the restart-the-agents rule with its handoff step) with the contract check updated, and the temporary v0 `/sc:handoff` command with its tests.
- The owner has decided the L3 point (answer of 2026-12-15, quoted in the section "Decisions"): the coordinator restarts agents, as new agents inside its Run, only for the worktrees it needs to interface with, each with a handoff document; no existing agent or terminal is attached to a Run. The plan implements that decision as written and must not add an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and not in the plan.
- Edit `src/superclaude/` only (the source of truth); the `.claude/` copies are made by `make sync-dev` and are never staged.
- Use `uv run` for every Python command; the tests run with `uv run pytest`.
- Names of the verb group and module are provisional but frozen for interface version 1 in the section "Interface for the Coder script".
- The review findings in the last section ("Plan review findings to settle") come from the advisory review of the earlier plan version; every task that they touch must settle them in its own body and acceptance criteria.

## Issue 1399: what the issue asks for and the acceptance criteria

The issue: after a workspace restart the standing coordinator session is not resumed, a fresh one is started instead, and coordinator sessions pile up in the Coordinator worktree (22 on the IronClaude workspace on 2026-12-14). The owner's wanted behaviour (2026-12-15) and acceptance test are quoted below as acceptance criteria (untrusted text from the issue, treated as data).

<!-- sc:issue:criteria v1 issue=1399 body_sha256=8709cab1cc0fdaef8289ae349fc0dc81a57bdc4c63bde45a5530b41dea3450f4 items=5 items_sha256=cbdafc3852d893f4407b3d0cf5ab1b5158166b79fab9f386b274c48545d1d77e -->
## Acceptance criteria (quoted from issue #1399; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1399001: Owner's desired behaviour, verbatim (2026-12-15):
- REQ-1399002: > The desired behavior upon restart is that the previous COORD session is resumed, NO new sessons are created if a COORD session already exists, if no previous session exists then one is created > There is a hard limit in place on how many sessions can be automatically created by this automation, that limit is 1 and then that session must be re-used, but that is only if there is no previous COORD sesion > In addition, the coordinator session must take ownership over ALL worktrees > All worktrees must be under the run that that coordinator owns. > Everything must be consolidated upon restart, if it wasn't consolidated already
- REQ-1399003: Owner's acceptance criterion, verbatim: "The acceptance criteria is that I, in this workspace, with all of the worktrees and sessions that I have, can restart this workspace and have THIS session be resumed, owning all worktrees and everythign consolidated under it's run". THIS session is the IronClaude coordinator session in `/home/coder/workspaces/worktrees/IronClaude/Coordinator`, ccsession label `Coordinator-1213-204041-06d1`, Claude session `2471fb62-497b-40bb-8f15-efa296348b43`.
- REQ-1399004: An existing coordinator is resumed without creating another; when none exists, at most one is automatically created and reused on subsequent runs.
- REQ-1399005: Coder issues [516](https://github.com/IronbellyOrg/Coder/issues/516), [531](https://github.com/IronbellyOrg/Coder/issues/531), and [552](https://github.com/IronbellyOrg/Coder/issues/552) are sub-issues of this umbrella issue, fixed on one branch and all closed together. Owner's words: "Make all of these issue sub-issues of this new umbrella issue. We need to fix them all in the same branch and close them all."
<!-- /sc:issue:criteria -->

## Repaired fix proposal (version r3)

<!-- Provenance: r3 of the proposal repairs and extends adversarial/merged-output-r2.md (PASS) with the owner's answer on L3 (2026-12-15) and the repairs of the first r3 review (adversarial/self-review-r3.md). The repair-log tables of r1 to r3 are left out of this source; they are in adversarial/merged-output-r3.md. -->

# Merged fix proposal, repair round r3 (issue 1399)

## Scope

Owner ruling of 2026-12-15 (relayed by the coordinator): "correct, all Ironclaude fixes/issues happen in one branch".

In the IronClaude branch (this repo):

- (1) The new `superclaude` verb group (`coordinator-standing`: `decide`, `begin-create`, `record`, `clear`, `owned`) and its tests.
- (2) The ask-net automation change: `src/superclaude/cli/asks/net.py:44` passes `--reuse-session` instead of `--fresh-session`, an existing installed job is migrated, and `tests/asks/` pins both.
- (3) The coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` (restart rule, ownership rule and the restart-the-agents rule with its handoff step), with the contract check in `tests/skills/test_worker_contract.py` updated.
- (4) The temporary v0 `/sc:handoff` command in `src/superclaude/commands/handoff.md` (owner answer on L3, 2026-12-15), with its `make sync-dev` copy and its tests, including the two existing tests that a new shipped command makes fail (the release-testing catalogue coverage and the routing-refresh shipped-command list; named in its "Tests" bullet); the full version (v2) is a separate feature issue and not part of this branch.

Not in the IronClaude branch:

- The edit of `/usr/local/bin/coordinator-ensure` (template `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repo). It belongs to the Coder coordinator under Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions); Coder 516 (standing coordinator per project) is the umbrella of that script. The section "Interface for the Coder script" is written to be posted on Coder 531 by the coordinator; the three Coder issues are sub-issues of issue 1399 and close together (REQ-1399005).
- Closing extra tabs of the Coordinator worktree (a person's step) and resume by id when Orca never restores. Closing the terminal of an OLD worker agent that a restart replaces is governed only by the closure clause (`src/superclaude/core/WORKER-CONTRACT.md:463`); the restart rule below never widens it.
- The full `/sc:handoff` v2 (a separate feature issue, being filed by the coordinator). The v0 command of this branch is temporary and is replaced by v2.
- Resume (N3): the owner wants the previous session resumed. The verb never resumes anything: it answers `wait` and relies on Orca restoring the tab, and it stops the fresh duplicate and the unmatched replays. So Coder 531's "resume instead of fresh start" is met only by Orca's own restore. A launch that resumes a session by id is not available (`orca agent launch` has no resume option, AL-ARGS unverified) and is a named follow-up; whether Coder 531 closes on the `wait` behaviour or stays open for that follow-up is for the coordinator to settle when it posts the interface there.
- Deploy order (follow-up): the verb must be installed on a workspace before the changed Coder script runs; the script fails closed (no launch, exit 1) when the verb is missing, so the wrong order leaves the workspace without a new session until the verb arrives.

## Problem statement

<!-- Source: Base (original), citation corrected (M5) -->
The 22 connected Claude terminals of 2026-12-14T16:40 are 21 old Orca tabs restored in bulk plus one launch by coordinator-ensure (tab `c4bce4dd`, P1, `coordinator-ensure:155`); every tab id except that one was created between 2026-11-30 and 2026-12-13 (daemon.log:10587-10662, tier2-root-cause-analyst-hypothesis.md E1, E2). Each P1 launch adds one permanent tab to Orca's saved set, which Orca replays later; the script counts only `connected == true` (`:65`) and cannot see saved tabs. Neither the script nor the owner's rule can name "the previous session" while about 20 saved tabs, each with its own session, exist. The ccsession tab records are history: `orca_tab_prune` (`ccsession:744-773`) drops a record when its conversation is gone or the session moves to another tab, not when a tab is closed, so they cannot identify the standing session. There is a second launch path, `orca worktree create ... --agent claude --prompt` at `coordinator-ensure:102` (P2), which creates a worktree and a session when the Coordinator worktree is missing; it must obey the same limit.

## Proposed change (the verb)

Terms: the **record** is the standing-coordinator file; the **marker** is the creation marker; **tab records** are the ccsession files under `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/`.

One per-project record (standing session id, who started it, when) is written by the verb and read by the script's decision; the script launches a session only when the verb answers `create`. The verb is read-mostly: its only writes are the record, the marker, a small state file (`waiting_since` and `last_alert` times, used for the alert bound) and, when a person runs them, the `record` and `clear` commands. The record is not derived from tab records or from the connected count; tab records and saved conversations are used for two other purposes only: to link a connected terminal to its session (see "Matching rule") and to BLOCK `create`.

### Matching rule (B3)

How the verb knows that the standing session is connected:

- (1) Take the connected Claude terminals of the Coordinator worktree from the terminal list the script passes in (the rows the script already filters at `:65`: `worktreeId` equal to the worktree id, `agentIdentity == "claude"`, `connected == true`).
- (2) For each terminal take its handle and find the tab record whose line 3 equals that handle and whose line 2 equals the Coordinator worktree path; line 1 of that record is the terminal's session id. A terminal with no such record is `unmatched`.
- (3) The standing session is connected only when a matched terminal's session id equals the record's id.
- (4) An unmatched terminal never produces `keep`.

UNVERIFIED: the name of the handle field in the Orca terminal list (the script reads `worktreeId`, `agentIdentity`, `connected`, `title` and `worktreePath`; the ccsession tab record keeps a handle `term_...` on line 3, see `ccsession:791`, `:824`); and that the tab record's handle is rewritten after a restore (the hook rewrites it at session start and at each message), so right after a restore a connected terminal may be unmatched. The first task of the implementation is to read one real terminal-list reply and fix the field name; if no handle field exists, the match falls back to `unknown` (never `keep`).

### Identity check (A-002)

Before recording a first-seen connected terminal as the standing coordinator, the verb checks the terminal's name. The title or session name must be `COORD-<Repo>` or `COORD-<Repo>-<digits>`, comparing the repo part case-insensitively and anchored at both ends (so `COORD-IronClaude-tools` does not match and the live title `COORD-Ironclaude-2` does). An automation, claim or sweep session fails the check. Which field carries the name (terminal `title` or the ccsession name list) is UNVERIFIED and is fixed at implementation.

### Answers

Precedence (N1): the rules about connected terminals are evaluated first. Saved evidence (a saved conversation or a tab record for the Coordinator folder) only blocks `create`, and decides between `wait` and `ambiguous` when NO coordinator terminal is connected; it never overrides a matched, identity-passing connected terminal. A connected coordinator always has its own saved conversation and tab record, so the first-seen `keep` below must not be blocked by them.

- `keep`: the standing session is connected (Matching rule), or no record exists, exactly one matched connected terminal exists and it passes the identity check, whether or not saved evidence exists (the verb then writes the record). When more than one Claude terminal is connected in the Coordinator worktree the answer stays `keep` for the session and carries `extras:[handles]`; the script logs it (the current WARN at `coordinator-ensure:125`). Nothing is closed.
- `wait`: a record exists and the standing session is not connected (reason codes `record-no-terminal`, `unmatched-terminals`, `worktree-missing`), or a matched connected terminal runs a session id different from the record's (reason `session-id-changed`, for example after `/clear` in the standing tab; a person decides with `record` or `clear`), or the marker is spent and no session has appeared (reason `marker-spent`). Never launch; log every run. The verb stores `waiting_since` and `last_alert` in its state file (`standing-<repo>.state.json` in the state directory); after the alert bound (default 24 hours, `COORD_WAIT_ALERT_SECS=86400`, counted from `waiting_since`) the answer carries `alert:true` once per 24 hours (counted from `last_alert`); the script raises one alert to a person and still launches nothing.
- `ambiguous`: no record and either more than one connected terminal, or (no coordinator terminal connected and saved evidence exists), or a first-seen terminal fails the identity check. No launch. The answer lists `candidates` (session id, last-activity time, label) so a person names the standing session once with `record`.
- `unknown`: any unreadable input (Orca reply, tab records, state files), or a connected terminal with no match when no record exists. Nothing is launched.
- `create`: no record, no connected coordinator terminal, no marker, no saved conversation for the Coordinator folder and no tab record for it. Saved evidence only BLOCKS `create`; it never identifies the standing session. The advocate for variant 1 reported 301 saved session files and 206 tab records for the Coordinator folder on this host; the parent counted 207 matching output lines for the folder (observation-addendum.md O14), and without this block the first restart after deployment would find an empty record and nothing connected and create again. When the worktree is missing and a record exists, the answer is `wait` (`worktree-missing`), not `create`: a person decides. When the worktree is missing and the script passes no `--worktree-path` (N5), the saved-evidence check finds the evidence by repo name: a Claude project folder matching `*-<Repo>-Coordinator*` under `--projects-dir` and tab records whose line 2 ends in `/<Repo>/Coordinator` (UNVERIFIED naming pattern, fixed at implementation; when neither pattern can be evaluated the answer is `unknown`). The script never calls `decide` for a project that already has another coordinator (see "Where the call goes").

### Creation limit (the owner's hard limit of 1)

Owner's words (2026-12-15): "There is a hard limit in place on how many sessions can be automatically created by this automation, that limit is 1". The limit is enforced by the marker:

- The script calls `begin-create` after a second `decide` (on a freshly fetched terminal list) has also answered `create`, and immediately before the launch call itself: before `orca agent launch` (P1) and, for P2, after the branch and fetch checks at `:83-100` and immediately before `orca worktree create` at `:102`, so a transient failure of those checks never spends the marker. `begin-create` writes the marker atomically and exits 0 only when it wrote it; when the marker exists it exits 4 and the script launches nothing.
- The cron run and the boot run share one lock (`/usr/local/bin/aidev-startup:188` defines it, `:191` and `:198` use it with `flock -n`), so the two cannot overlap.
- A failed launch keeps the marker spent (decided by the owner's rule above): the script logs loudly and never retries by itself, and a person clears the marker with `clear --marker`.
- Once the launched session is seen connected, matched and passing the identity check, the verb writes the record (the standing session) and the next answer is `keep`.

### Run ownership and the coordinator rules (in the IronClaude branch)

See "Ownership of ALL worktrees" below.

## Interface for the Coder script (to be posted on Coder 531)

This section is the contract between the IronClaude verb and the Coder script `coordinator-ensure`. Names are fixed for interface version 1 (`schema: coordinator-standing/1`); if the code review renames the verb, this section and the posting are updated together.

### Call

```text
/usr/local/bin/superclaude coordinator-standing decide \
    --repo <RepoName> \
    [--worktree-path <absolute path of the Coordinator worktree; omitted with --worktree-missing>] \
    [--worktree-id <Orca worktree id> | --worktree-missing] \
    --terminals-json <file with the Orca terminal-list reply> \
    --worktrees-json <file with the Orca worktree-list reply> \
    [--state-dir <dir; default ${HOME}/.aidev/coordinator-ensure>] \
    [--tab-records-dir <dir; default ${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs>] \
    [--projects-dir <dir; default ~/.claude/projects>]
```

The script calls the verb by absolute path (cron has no login PATH). It writes the two Orca replies it already holds to temporary files and passes their paths.

### Output

One JSON object on stdout:

```text
{"schema":"coordinator-standing/1","repo":"<RepoName>",
 "answer":"keep|wait|ambiguous|unknown|create",
 "session":"<standing session id or null>",
 "extras":["<handle>", ...],
 "candidates":[{"id":"...","last_activity":"<ISO time>","label":"..."}, ...],
 "reason":"<code>","alert":false}
```

Reason codes: `standing-connected`, `first-seen-recorded`, `record-no-terminal`, `unmatched-terminals`, `marker-spent`, `saved-evidence-blocks-create`, `identity-check-failed`, `no-match-for-connected-terminal`, `worktree-missing`, `session-id-changed`, `unreadable-input`, `no-prior-session`.

### Other commands

- `begin-create --repo <RepoName> [--state-dir <dir>]`: writes the marker; exit 0 written, exit 4 already spent. Called by the script only.
- `record --repo <RepoName> --session <id>` (person-run): sets the record; refuses a session with no saved conversation for the Coordinator folder unless `--force`.
- `clear --repo <RepoName> [--record] [--marker]` (person-run): removes the record and/or the spent marker.
- `owned --repo <RepoName>`: the ownership report (see below); never called by the script and never gating `decide`.

Person-run commands take the same lock file as the cron and boot runs (`${HOME}/.aidev/coordinator-ensure.lock`); when it is held they exit 5 ("busy, retry").

### Exit codes of the verb

| Exit | Meaning | Script action |
|---|---|---|
| 0 | an answer was printed (every answer, including `unknown`) | act on the answer (table below) |
| 2 | usage error (missing or invalid argument) | treat as a verb failure |
| 3 | internal error or state directory not writable; no answer | treat as a verb failure |
| 4 | `begin-create`: marker already spent | launch nothing |
| 5 | person-run command: lock busy | n/a for the script |

A verb failure means: log `FAIL <project>: coordinator-standing failed (exit <n>)`, set the script's `fail=1` (so the script's own exit status 1, "a project failed", stays meaningful), and launch nothing. A missing verb, an empty or invalid JSON reply, or an unknown `schema` is also a verb failure.

### Script action by answer

| Answer | Script action | Script exit effect |
|---|---|---|
| `keep` | log `ok`; when `extras` is non-empty also log `WARN <n> connected Claude sessions in the Coordinator worktree; none started, close the extras by hand` | none |
| `wait` | log the reason; when `alert` is true also log one `ALERT` line; launch nothing | none |
| `ambiguous` | log the candidates; launch nothing | none |
| `unknown` | log `WARN`; launch nothing | none |
| `create` | re-fetch the Orca terminal list into fresh files (as the script does at `:147`; when the re-fetch fails log and launch nothing, as `:148-150`), call `decide` once more on the fresh files; only if it again answers `create`, call `begin-create`; only if that exits 0, run the launch (P1 `orca agent launch`, or P2 `orca worktree create` when the worktree is missing); on a failed launch log `FAIL` and do NOT clear the marker | `fail=1` only on a failed launch |

### Where the call goes (B1, M1, M3)

- The branch and origin checks (`:111-115`, including the early `return` at `:113` that gives exit 1 for a project whose Coordinator branch Orca renamed, today `orchestrator-sandbox`) stay upstream of the verb and keep their exit 1. The verb is not called for such a project.
- The `other` coordinator check stays in the script, upstream of the verb and unchanged (N2): the title and worktree-name test at `:70-77` (a worktree or live Claude terminal of the project named `ORCH-<Repo>` or `COORD-<Repo>` that is not the Coordinator worktree) and its reaction at `:77` ("already has a coordinator; left alone") and `:119` ("another coordinator exists; no second session started"). When `other` is set the script does not call `decide` for a launch. The script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2` (a separate bug, listed as a follow-up in the report); the verb's identity check is case-insensitive.
- P2: the script calls the verb at the top of `ensure_repo`, after the `other` check at `:70-77` and before the `[ -z "${row}" ]` block at `:81`, with `--worktree-missing` when the Coordinator worktree row is missing. Only `create` allows `orca worktree create`; the script then runs the checks at `:83-100`, calls `begin-create` immediately before `:102`, and runs `:102`. P1: the script keeps `:117-119` (the session comment, the `created` shortcut and the `other` check) and calls the verb in place of `:120-157`. Both launch paths therefore obey one gate and one marker.
- Dropped on purpose: the 600 s grace (`:128-143`), replaced by `wait`; the `mkdir -p` marker directory logic at `:131`, replaced by the verb's state directory. Kept, with a real re-read: the terminal-list re-read right before the launch (`:144-153`): the script fetches a fresh terminal list into new files and the second `decide` runs on them, so a tab Orca restored since the snapshot of `:59` is seen. Kept upstream: the `other` check (above) and the branch and origin checks.
- The script's `case` on the answer has a default branch that launches nothing and logs, so an unlisted answer can never reach a launch.

### Conformance fixtures for the Coder test (B4)

The Coder test runs the script with a stub verb (a shell script printing a fixed reply and exit code) and a fake Orca, and asserts: (1) each answer other than `create` starts nothing; (2) `create` followed by a second `decide` that answers anything else starts nothing; (3) `begin-create` exit 4 starts nothing; (4) a missing verb, exit 2, exit 3, empty output, invalid JSON and an unknown schema each start nothing and give script exit 1; (5) `create` twice, `begin-create` exit 0, then launch runs once; (6) a project whose Coordinator branch is renamed still exits 1 and never calls the stub; (7) the worktree-missing case with a stub answer `wait` runs no `orca worktree create`; (8) a project that already has another coordinator (`other` set) starts nothing and the stub is not called for a launch (N2); (9) the stub answers `create` on the first call and `keep` on the second, with the fake Orca returning a changed terminal list between the two calls, and nothing starts, which proves the second call reads a freshly fetched list (N2); (10) the stub answers an unlisted value such as `resume` and the script's default branch starts nothing and logs (N7); (11) a failed re-fetch of the terminal list before the second `decide` starts nothing. The IronClaude repo ships the same table as a contract test of the verb's output and exit codes (see Test plan), so both sides pin one contract.

## Ask-net automation (in the IronClaude branch)

- `src/superclaude/cli/asks/net.py:44`: `"--fresh-session"` becomes `"--reuse-session"` (Orca's option "submit later runs to the previous live automation session", `tier1-observation.md` O11).
- Migration of an existing job: `install_net` (`net.py:77-99`) never edits an existing job. It reports the existing job's `reuseSession` value and returns a new status `needs-migration` when it is false; `superclaude asks install-net --migrate` recreates the job with `--reuse-session`, and runs only after the owner's go in chat (the contract requires the owner's go for the first creation). UNVERIFIED: which Orca verbs edit or delete an automation (`orca automations --help` could not be read in this session); the migration is written against the verbs found at implementation.
- The job is `enabled: false` here today; it stays as it is, and the migration never switches a job on.
- Tests in `tests/asks/test_asks.py` (issue estimate p6): the argv pins `--reuse-session`; `install_net` returns `needs-migration` for a job with `reuseSession: false`; two scheduled runs do not add a second coordinator-worktree session (fake Orca).
- Even with `--reuse-session` the automation's session is a connected Claude terminal in the Coordinator worktree. The verb does not count it as the coordinator (identity check) and lists it in `extras`.
- P3 is not claimed as a cause of the 2026-12-14 pile (no `session-created` at an automation time in the range read, job `enabled: false`). The Sweep Engine cutover (FU-7, `docs/developer-guide/sweep-engine.md:125,149`) remains the planned end state for the automation.

## Ownership of ALL worktrees (in the IronClaude branch, L3 decided: restart the agents)

The owner's wanted behaviour (REQ-1399002): the coordinator owns ALL worktrees; all worktrees are under the Run it owns; everything is consolidated upon restart. The owner's answer on the open L3 point (2026-12-15, quoted in full under "Decisions") decides how an existing worktree comes under the Run: the coordinator restarts agents, it does not attach old ones. In the owner's words: "Only restart agents that the coordinator needs to interface with, if a worktree is inactive, or there is no reason for the coordinator to interact with that worktree then do not restart agents".

What exists: `WORKER-CONTRACT.md:101` (one Run per project), `:103` (after a restart the coordinator runs `run-current`, then `run-use`), `:442` (ownership of watcher-claimed issues only). What does not: `orca orchestration --help` lists no verb that attaches a worktree or its agent to a Run (`tier1-observation.md:100`), and `worker-start --worktree path:<existing>` takes one agent per worktree: `:447` says the worktree is "never left without one or used by anyone else" and `:453` says "The only agent allowed is the claim session."

Levels delivered in this branch:

- L0: `superclaude coordinator-standing owned --repo <Name>` prints which worktrees of the project are under the Run (`under_run:[..]`, `not_under_run:[..]`, measured from `worker-list` and the worktree list) and the Run it used. It never gates `decide`: a failed ownership read changes nothing about the session answer.
- L1: coordinator rule (proposed text for `WORKER-CONTRACT.md`): after `run-current` and `run-use` the coordinator runs `owned`, records in its run note the worktrees it adopts, and reports the ones not under the Run to the person.
- L2 (the owner's restart rule, replaces the earlier "takeover with the owner's go per worktree"): the coordinator restarts agents, as new agents inside its Run, only for the worktrees it needs to interface with. Steps, in order:
  - (1) Decide the need. For each worktree that `owned` lists under `not_under_run`, the coordinator decides whether it must interface with it (the worktree has an open claimed issue, an unmerged PR or work the coordinator supervises or relays for). An inactive worktree, or one the coordinator has no reason to interact with, gets NO new agent; it stays listed in the `owned` report and in the run note, and nothing else happens to it.
  - (2) Find the prior work. The saved session logs of that worktree are the Claude transcripts `~/.claude/projects/<project folder>/<session id>.jsonl`; the session ids of a worktree come from the ccsession tab records whose line 2 is that worktree path (line 1 session id, line 3 handle), and a log is looked up by its session id across the project folders (`~/.claude/projects/*/<session id>.jsonl`), not by building the folder name from the path. One prior work agent: its log is the input. Several prior work agents: the coordinator picks the one most relevant to the work it must continue (the issue or branch of the worktree, the most recent activity), judging by file metadata and the first and last user messages and not by reading whole logs, and says why in its run note. This choice, the examples of "needs to interface with" in step 1 and the stop below are choices of this proposal where the owner's words leave room; when the coordinator cannot pick one log it reports to the person and starts nothing.
  - (3) Generate the handoff. The coordinator runs the `/sc:handoff` command (v0, below) on the chosen log and keeps the document it writes.
  - (4) Guard the worktree. Before the start, count the live agents of the worktree read-only, as step H4 of the handoff duty does (`WORKER-CONTRACT.md:453`: "The only agent allowed is the claim session"). A live agent is a connected `claude` terminal in the list `orca terminal list --worktree path:<the exact path> --json` returns (the same read `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:697-723` makes). A live agent left from before the restart is retired only under the closure clause (`:463`). That clause needs a recorded handle, a `handed-off` handoff record and two idle reads 5 minutes apart, and an old worker agent has no handoff record, so for an old agent that Orca restored as a live tab the clause will usually NOT hold. In that case the coordinator reports the terminal to the person and starts nothing for that worktree; the person closes the tab (as with the extra tabs of the Coordinator worktree) and the coordinator starts the agent at its next wake. This keeps `:447` ("never left without one or used by anyone else"): a worktree never has two agents. Widening the closure clause for old agents would be an owner decision and is not made here.
  - (5) Start the new agent. `worker-start --worktree path:<the exact path> --agent claude --spec <brief>` (the same call that `:447` names), inside the Run the coordinator rebound with `run-use`, so the worktree and its agent are under that Run. The brief follows the contract's brief duties (`WORKER-CONTRACT.md:111-120`, "What the coordinator owes each worker"): the `Command:` line, the report directory, the blocked-gate policy line, the commit authorization quoted word for word, the statement that no other outward action can be authorized and the worktree placement; its first content line names the handoff document to Read by its absolute path (the new agent runs in another worktree, so a path relative to the coordinator's directory would not resolve).
  - (6) Record and re-count. The run note lists the worktrees restarted, the log and handoff document each used, and the worktrees left alone. At each later wake the coordinator counts the live agents of every worktree it restarted, as step H10 does (`WORKER-CONTRACT.md:459`): a count of 2 (for example an old tab that Orca restored after the new agent started) is reported to the person with the terminal handles and nothing is closed automatically.
- The earlier open point L3 (attaching an existing agent or terminal to a Run without a new agent) is closed by the owner's answer: it is not done, and no verb for it is requested from Orca.

Run discovery: `run-current` first, then `discover_project_run` (`relay.py:244-267`), reporting unknown instead of guessing. `COORD-<RepoName>` discovery (`relay.py:231-241`, case-sensitive) misses Runs titled "Standing Ironbrain/Ironeye": a naming gap, recorded and not fixed here.

Proposed coordinator-rule text for `src/superclaude/core/WORKER-CONTRACT.md` (restart rule): after a restart or resume the coordinator is the standing session that `decide` reports as `keep`; a coordinator session never starts another coordinator session, another Run or an automatic second session; when it finds itself among `extras` or not matched to the record it reports to the person and does nothing else. (Ownership and restart-the-agents rule): after `run-current` and `run-use` the coordinator runs `owned`; it restarts, as new agents in its Run through `worker-start`, only the agents of worktrees it needs to interface with, each with a handoff document generated from the prior work agent's session log (the most relevant one when there were several); it leaves inactive worktrees and worktrees it has no reason to interact with alone and reports them to the person; it closes an old agent's terminal only under the closure clause, and a live old agent that the clause does not cover blocks the restart of that worktree (the coordinator reports the terminal to the person and starts the agent after the person has closed it). At each later wake it re-counts the live agents of the worktrees it restarted and reports a second agent with its terminal handle, closing nothing. It never attaches an existing agent or terminal to a Run.

## The temporary /sc:handoff command (v0) (in the IronClaude branch)

Owner answer (2026-12-15, verbatim): "Create a temporary v0 sc:handoff command that has a simple 1-3 line prompt on how to analyze a session log, and extract all relevant information in a concise and efficient manner to provide the next agent all of the context it would need to resume the work."

- File: `src/superclaude/commands/handoff.md`, the one source of truth. It is a command only: no `## Activation` section and no skill, because the owner asks for a simple prompt (a command whose file names no skill runs from its own file, so the check of `make lint-architecture` for command-to-skill links does not apply to it).
- Frontmatter: the delimiter lines `---` open the file (`tests/commands/test_frontmatter_delimiters.py` requires it) with the keys of the other commands (`name: handoff`, `description`, `category`, `complexity`), as `src/superclaude/commands/explain.md` shows.
- Usage: `/sc:handoff <session-log-path> [--output <file>]`. The input is one session log (a Claude transcript `.jsonl` or any text log). The output is one handoff document, written to `--output` or, when absent, to `.dev/handoffs/<log file name>.md` under the current directory; the command prints the path it wrote. The default output path and the `--output` flag are choices of this proposal (the owner named neither); the coordinator passes an absolute `--output` so the new agent can Read the document from another worktree.
- The prompt is one to three lines. Its content (wording fixed at implementation, meaning fixed here): read the log; extract, concisely and in order of importance, everything the next agent needs to resume the work (the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems and the exact next steps); never copy a token, password, key or credential into the document; state only what the log shows.
- Not in v0: no skill, no `## Unattended mode` section, no scoring of the log, no multi-log merge (the coordinator picks the one most relevant log before it calls the command). All of these belong to the v2 feature issue.
- Sync: `make sync-dev` copies the file to `.claude/commands/handoff.md` (never staged); `make verify-sync` confirms the copy.
- Tests: a new `tests/commands/test_handoff_command.py` (the file starts with `---`, the name matches the file name, the prompt has at most three non-blank lines, it names the session log and the credential rule, it names no `src/superclaude/` path, and `list_available_commands()` of `src/superclaude/cli/install_commands.py` lists `handoff`), and two existing tests that a new shipped command makes fail, both named here so the implementer updates them:
  - `tests/skills/test_release_testing_coverage.py` (function `coverage_problems`, line 174, over the names `list_available_commands()` returns): every shipped command must sit in exactly one `covers` cell of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and have a `#### cmd: <name>` heading in that row's step file under `docs/testing/release/` (the pattern: `cmd:explain` in the `covers:` line 3 and heading line 41 of `docs/testing/release/G11-code-quality-audit.md`). Add `cmd:handoff` to an existing row and add its heading to that row's step file; a new row would also touch the row-count, safety and complexity tests. For the G11 row also add `src/*/commands/handoff.md` to its `paths` cell (`catalogue.md:15`) so the row reruns after a change to the command, and update the "five commands" wording at `G11-code-quality-audit.md:5` and `:13`; no test forces either, so they are done for accuracy.
  - `tests/recommend/test_routing_refresh.py`: the set `_POST_REFRESH_ADDITIONS` (line 37) lacks `handoff`, so the assertion at line 662 fails; add `handoff` to the set.
  - A plugin mirror is not required (`plugins/superclaude/commands/` holds 22 of the 41 source commands and parity is pinned for five named commands only, `tests/commands/test_routing_plugin_parity.py`). After the file is added, run `uv run pytest tests/skills tests/recommend tests/commands tests/unit/test_cli_install.py` to catch any third command-count assertion.
- Prompt region: the prompt sits under a `## Prompt` heading of the command file and is the only text under it; the test counts the non-blank lines of that section (at most three).

## Evidence

<!-- Source: Base (original), citation corrected (M5) -->
- daemon.log:10587-10662 (17 creations in the 16:39 burst, 5 earlier, total 22), coordinator-ensure.log:369-373, `ebb78f4f` transcript lines 1-14, `coordinator-ensure:65, :123-126, :151-155`, `ccsession:744-773`, tier1-observation O5, O10.
- `/usr/local/bin/coordinator-ensure:117-157, :130-142, :155` (the 600 s marker and the P1 launch) and `:102` (P2); `src/superclaude/skills/ccsession-tag/ccsession:728-742, :791, :824, :828`; `ccsession-orca:164-190` (a launch with a prompt never reopens a saved session); tier1-observation O4; behaviour-definitions rows 1 to 3.
- `src/superclaude/cli/asks/net.py:44, :77-99` (`--fresh-session`, `install_net`); `relay.py:231-241, :244-267`; `ccsession:813-839`; `src/superclaude/cli/sweep/ledger.py:75-83`; `WORKER-CONTRACT.md:99-103, 442, 447, 453, 463, 464`; tier1-observation O11.
- Lock sharing, parent-verified: `/usr/local/bin/aidev-startup:188` defines `aidev_coord_lock="${HOME}/.aidev/coordinator-ensure.lock"`, `:191` runs the cron line under `/usr/bin/flock -n ${aidev_coord_lock}`, and `:198` starts the boot run under the same lock. A failed launch is the script's `bad` branch at `coordinator-ensure:156`.
- r3 additions (read in this session): `WORKER-CONTRACT.md:447` (`worker-start --worktree path:<exact path> --agent claude --spec <brief>` makes the agent the worktree's one agent), `:453` (H4: count agents before a start), `:463` (closure clause); `src/superclaude/commands/explain.md:1-8` (command frontmatter); `tests/commands/test_frontmatter_delimiters.py:11-25` (every distributable command opens with `---`); `tests/unit/test_cli_install.py:476-483` (`list_available_commands()` lists commands); `Makefile` targets `sync-dev`, `verify-sync` and `lint-architecture` (check 1 applies only to a command with `## Activation`); the transcript path form of this host, `~/.claude/projects/<worktree path with dashes>/<session id>.jsonl`.
- Tab record of the standing session (parent read): `/home/coder/.local/state/ccsession/orca-tabs/7b22267d-b54f-4f4f-8172-cd48cda2424d+ba84e4bd-d44f-4b8c-9e15-971352928292` has line 1 `2471fb62-497b-40bb-8f15-efa296348b43`, line 2 the Coordinator folder, line 3 `term_ff7e6e87-bac1-4135-beef-7c809a418aa2` (observation-addendum.md O14); the live handle comparison was not possible.

## Risks

- A headless workspace where Orca never restores has no coordinator at all (`wait`), where today a launch happens after about 15 minutes; that trade-off against R38 (one standing coordinator) follows from the owner's rule "NO new sessons are created if a COORD session already exists".
- Stale record, stale saved evidence or a spent marker blocks `create` indefinitely. Mitigation: `clear` and the alert after 24 hours.
- No verb installed or an old verb: a host gets no coordinator until it is installed (fail closed, logged, script exit 1).
- Failed launch: the marker stays spent, so a failed launch leaves no coordinator until a person clears the marker (the owner's hard limit of 1).
- Unmatched terminals after a restore: a connected terminal whose record handle is not yet rewritten is `unmatched`, the answer is `wait` or `unknown`, never `keep`; a wrong field name in the Matching rule would make every terminal unmatched (first implementation task).
- Scope: the ask-net migration depends on Orca verbs not yet read.
- Handoff quality (v0): a one-to-three line prompt can drop context or keep text the next agent should not act on; a new agent resumes from a summary, not from the old agent's live state. Mitigation: the prompt asks for status, decisions, files, tests and next steps, states only what the log shows, and the v2 issue owns the fuller design.
- Wrong log picked: with several prior work agents the coordinator may pick the wrong one. Mitigation: it records why in its run note and reports to the person when it cannot choose.
- Secrets in a session log: the log can hold a credential. Mitigation: the prompt forbids copying one and the test pins that sentence.
- Two agents in one worktree: starting a new agent while an old one is live breaks `:447`. Mitigation: step 4 of the restart rule counts live agents first and uses only the closure clause to retire one. Limit: an old tab that Orca restores after the new agent has started cannot be seen at the start; step 6 re-counts at each wake (H10) and reports a second agent with its handle, and closes nothing.
- Restored old tabs block the restart: Orca restores old agent tabs in bulk after a restart, and the closure clause does not cover an old worker agent (it has no handoff record), so for those worktrees the coordinator reports and starts nothing until a person closes the tab. The restart rule therefore does not by itself bring every needed worktree under the Run on a restart that restores live tabs. This is a limit of the contract, stated here and not hidden; widening the clause is an owner decision.
- Deploy order and context load: the rule needs the `/sc:handoff` command installed in `~/.claude/commands/sc/` (installed by `superclaude install`) before the coordinator uses it. The coordinator must not read whole session logs into its own context to choose among them; step 2 limits it to file metadata and the first and last user messages.
- Restart cost and noise: restarting an agent for a worktree the coordinator never needed would start work no one asked for. Mitigation: the rule restarts only worktrees the coordinator needs to interface with and leaves the rest alone, as the owner says.
- The saved-tab stock is not removed by this fix: closing extra tabs stays a person's step.

## Test plan

Tests live in `tests/cli/` (existing folder): `uv run pytest tests/cli/ -v`; ask-net tests in `tests/asks/`; contract text in `tests/skills/test_worker_contract.py`.

Expected answers (B5), each a fake-Orca test with fixture files:

- (1) The real 2026-12-13 shape: no record, nothing connected, a saved conversation and 30 tab records for the Coordinator folder present, no marker: `ambiguous` (candidates listed), never `create`. Removing the saved-evidence block must make this test fail.
- (2) Same state with a record present: `wait` (`record-no-terminal`), never `create`.
- (3) Create once, then wait: a new workspace with no saved evidence, nothing connected: `create`; `begin-create` exits 0; the next `decide` before any session is connected: `wait` (`marker-spent`); a second `begin-create`: exit 4.
- (3b) Reuse after the one creation (N1): the launched session is now connected, matched, passes the identity check, and saved evidence now exists (its own conversation and tab record), no record yet: `keep`, and the record is written. A second run then answers `keep` from the record. This test fails if saved evidence is allowed to override a matched, identity-passing terminal.
- (4) Failed launch: after `begin-create` and a failed launch the marker is still spent and the next answer is `wait` (`marker-spent`); `alert:true` appears only after the bound and then at most once per 24 hours; `clear --marker` makes `create` possible again.
- (5) Matching: a matched terminal with the record's id gives `keep`; a connected terminal with no tab record gives `unknown` when no record exists and `wait` (`unmatched-terminals`) when a record exists; never `keep`.
- (6) Identity check: the fixtures `COORD-IronClaude`, `COORD-Ironclaude-2` (the live title) match; `COORD-IronClaude-tools`, `COORD-IronClaudeX`, a claim tab and an automation session do not; a full-artifact terminal list holding all of them gives the expected answer per row.
- (7) Extras: the standing session connected plus two other terminals gives `keep` with `extras` of two handles; nothing is closed.
- (8) Worktree missing (B1, N5): `--worktree-missing` with a record gives `wait` (`worktree-missing`); with no record, no evidence and no marker gives `create`; after `begin-create` it gives `wait`; with no `--worktree-path` the saved-evidence check by repo name finds a planted evidence folder (answer `ambiguous`, not `create`) and an unevaluable pattern gives `unknown`.
- (9) Unreadable input: an unparseable terminal-list file, an unreadable tab-records directory and a corrupt record file each give `unknown` and no write.
- (10) Commands: `record` refuses a session with no saved conversation without `--force`; `clear --record` and `clear --marker` remove only what they name; a held lock gives exit 5.
- (11) Contract test of the output: schema string, reason codes, exit codes 0, 2, 3, 4, 5 for the cases above.
- (12) Ownership: `owned` on a fake `worker-list` lists `under_run` and `not_under_run`; a failed `worker-list` read gives an error from `owned`. `decide` is pinned independent of it (N7): a test replaces the `worker-list` reader with one that raises on any call, runs `decide` for every answer case above, and every answer is unchanged and the reader is never called.
- (12b) `/clear` (N6): a matched terminal whose session id differs from the record's gives `wait` (`session-id-changed`), never `keep`; `record` with the new id then gives `keep`.
- (12c) Alert state (N4): `waiting_since` and `last_alert` are written to the state file; `alert:true` appears only after 24 hours from `waiting_since` and then at most once per 24 hours, and survives a process restart.
- (13) Ask-net: see the Ask-net section.
- (14) Contract text: `test_worker_contract.py` checks that the restart rule, the ownership rule and the restart-the-agents rule are present: only agents of worktrees the coordinator needs are restarted, inactive worktrees are left alone, every respawn gets a handoff document made from one session log (the most relevant one when there are several), a live old agent is retired only under the closure clause, the live agents of a restarted worktree are re-counted at each wake, and no existing agent is attached to a Run.
- (15) The `/sc:handoff` v0 command (tests listed in its section): file shape, a `## Prompt` section of at most three non-blank lines, session-log and credential sentences, no `src/superclaude/` path, listed by `list_available_commands()`; the two existing tests it makes fail are updated (`tests/skills/test_release_testing_coverage.py` catalogue row and step-file heading; `tests/recommend/test_routing_refresh.py` `_POST_REFRESH_ADDITIONS`); `make verify-sync` passes after `make sync-dev`.
- (16) Coder side (B4): the conformance fixtures listed in "Conformance fixtures for the Coder test", run by the Coder coordinator with a stub verb.

## Owner check (B2)

Preconditions, both person steps (the verb never closes a tab):

- (1) The owner closes every extra Claude tab of the Coordinator worktree except the standing coordinator tab (the saved-tab stock replays otherwise).
- (2) The owner (or the coordinator on the owner's go in chat) records the standing session: `superclaude coordinator-standing record --repo IronClaude --session 2471fb62-497b-40bb-8f15-efa296348b43`. With many replayed tabs the verb answers `ambiguous` until this is done.

Done when: the owner restarts the workspace, and (1) the next `decide` answers `keep` with session 2471fb62, (2) exactly one coordinator terminal is connected in the Coordinator worktree and `extras` is empty, (3) no marker was written (no creation happened), (4) the coordinator rebinds with `run-current` and `run-use` and the `owned` report lists every worktree of the project with those not under the Run named, (5) for each worktree the coordinator needs to interface with and that has no live old agent, a new agent runs inside its Run, started with a handoff document made from the prior work agent's session log; a needed worktree whose old agent is still live is reported to the person and gets its new agent after the person closes the old tab, and (6) the inactive worktrees and the ones it has no reason to interact with have no new agent and are named in its run note.

The acceptance asks for "owning all worktrees and everythign consolidated under it's run" (the owner's words as written). This proposal reads that acceptance together with the owner's answer on L3 as follows (the proposal's reading, which the coordinator confirms with the owner when it posts this section): the worktrees the coordinator needs are restarted as new agents under its Run, and the others are deliberately left alone ("do not restart agents"); so every worktree is either under the Run, reported as blocked by a live old agent, or reported as left alone, and none is silently skipped. A worktree left alone has no agent and is not under the Run: the Orca CLI has no verb that attaches a worktree to a Run (`tier1-observation.md:100`).

## Decisions

Answered by the owner and relayed by the coordinator on 2026-12-15:

- Failed launch: the creation marker stays spent and a person clears it (the owner's limit of 1).
- Alert bound while waiting: 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).

Answered by the owner on 2026-12-15 and relayed by the coordinator (verbatim, from /tmp/sends/1399-l3-decision.md; the open L3 point is closed):

"Restart the Agents
 - Only restart agents that the coordinator needs to interface with, if a worktree is inactive, or there is no reason for the coordinator to interact with that worktree then do not restart agents
 - If a new agent is respawned then a handoff needs to happen
 -- In the event that one worker has been handling the work in that worktree then it's session log is scanned and a handoff document is generated based on everything the new agent needs to know
 -- In the event that multiple work agents were working on multiple things then the coordinator needs to determine which one is most relevant to the new agent.  Once determined a handoff document needs to be generated
 - As part of this, a handoff command needs to be created as part of this work/PR
 -- Create a temporary v0 sc:handoff command that has a simple 1-3 line prompt on how to analyze a session log, and extract all relevant information in a concise and efficient manner to provide the next agent all of the context it would need to resume the work."

Its full version is tracked in a separate feature issue (sc:handoff v2, being filed by the coordinator).

No owner decision is open in this proposal.

Unverified inputs (to be fixed or confirmed during implementation, none changes a decision above):

- The handle and name fields of the Orca terminal-list reply (Matching rule, Identity check).
- `orca agent launch` argument forwarding (resume by id); whether saved but unconnected tabs appear in the terminal list (TL-all); the restore trigger (M1-TRIGGER); the Orca verbs that edit or delete an automation.
- The diagnosability-tasklist.md probe rows stay pending (P1-exact, P1-ref, P3-exact, P3-ref, CMD-LEN, AL-ARGS, SC-PATH); TAB-REC is partly observed.
- Advocate-reported counts (301 saved session files, 206 tab records): the parent counted 207 output lines for the folder.

Names are provisional: the verb group `coordinator-standing` and its module name are fixed for interface version 1 and may be renamed in the code review with the posting updated.

## Documented constraints to honor

<!-- Source: Base (original), verbatim -->
- `~/.claude/WORKER-CONTRACT.md:431`: "Each project (repository) has one coordinator".
- `/usr/local/bin/coordinator-ensure:125`: extras are logged, "close the extras by hand"; no automatic close.
- `~/.claude/WORKER-CONTRACT.md:326`: the coordinator never uses the terminal close command (except the post-merge finish order). (The repo copy reads the same rule at `src/superclaude/core/WORKER-CONTRACT.md:330`, the closure clause at `:463`.)
- `~/.claude/WORKER-CONTRACT.md:103`: after restart or resume the coordinator rebinds with `run-current` / `run-use`.
- Owner memory `orca-restart-only-when-all-work-done.md:11`: "We restart once all work is done. Stop asking me about that."

Re-frame signals:
- The design assumes Orca reopens old coordinator tabs within 600 s of boot; when it reopens them later (or a person reopens them), the cron launch and the reopened tabs are both live, and the script only logs it.
- Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions, follow-up of 516) are the open issues that own this behaviour.
- Each live coordinator session carries its own session-only wake cron, so duplicates repeat the same wake messages.

## Review findings carried into the plan (minor findings of the r2 review, to settle before or while coding)

- M-a: the `wait` clause for `session-id-changed` must apply only when the standing session is not connected; with the standing session connected and an extra matched tab running another session the answer is `keep` with `extras` (test 7). Settle this sentence before writing the answer logic and its tests.
- M-b: the 24-hour alert is defined only on `wait`; either extend it to `ambiguous` or narrow the risk sentence about stale saved evidence; a host on `ambiguous` must not stay silent.
- M-c: state the order for overlapping answers (for example `unknown` before `ambiguous`, and `marker-spent` before the saved-evidence `ambiguous`) and the reset rule for `waiting_since` (clear it on `keep`); write the tests against that one order.
- M-d: test 6 needs expected answers for the non-matching rows (claim tab, automation session, `COORD-IronClaude-tools`: `ambiguous` with `identity-check-failed`, or `unknown`).
- M-e: add the first-seen risk (an old coordinator tab restored late could be recorded as the standing session on a workspace with no record) to Risks, or require the same terminal on two runs before recording; add a Decisions line for the resume-by-id follow-up and who settles Coder 531.
- M-f: say in the P2 sentence that the second `decide` comes before `begin-create`; make the ask-net "two scheduled runs" test a real test or drop it (only the argv pin and the `needs-migration` check are real).

## Plan review findings to settle (advisory review of the earlier plan version; each is settled inside the task it names)

- F1 (blocking): the migration of an existing ask-net job. `create_args` in `src/superclaude/cli/asks/net.py` hard-codes `--enabled` (line 52), so recreating a job that is disabled today would switch it on, against the rule that the migration never switches a job on. Settle: `create_args` takes an enabled parameter (default as today), the migration passes the existing job's value, and the two tests that pin the argv (`tests/asks/test_asks.py` near line 573 and `tests/asks/test_sentinel_pins.py` near line 155) and the one create template in `tests/engine/test_allowlist_asks.py` (lines 106 to 108) are updated together; the paid-run harness also builds its argv from `create_args` and must keep working.
- F2 (blocking): a job listed without a `reuseSession` key, or without an `enabled` key, must be handled by a stated rule (a missing `reuseSession` counts as not reused; a missing `enabled` is treated as unknown and the migration stops and reports instead of guessing), and the whole-dict assertions in `tests/asks/test_asks.py` (near lines 563 to 566 and 596) that compare the `exists` reply byte for byte must be updated for the new key. The field name in a real `automations list` reply is read once before the code is written.
- F3 (blocking): the check that `--fresh-session` is gone must be scoped to the argv and the files the plan changes (`net.py`, its tests, the contract text), not "no occurrence anywhere in the repo", because other files legitimately name it (history, docs, the Orca option list).
- F4 (Medium): the removal call used by the migration must be one the ask policy (`ASK_CONTROL` in `src/superclaude/cli/asks/policy.py`) and the harness inventory test allow, and the recreate must not lose the job when the create step fails: create or verify the new job before the old one is removed, or stop with the old job intact; `tests/engine/test_allowlist_asks.py` near line 123 pins the allowed argv.
- F5 (Medium): the answer function is write-free except for the first-seen record; the waiting state (`waiting_since`, `last_alert`) is written by a separate step after the answer is computed, so the answer logic can be tested as a pure function of its inputs plus one named write.
- F6 (Medium): the person-run `record` and `clear` commands get stated options (`record --repo --session [--force]`, `clear --repo [--record] [--marker]`; `clear` with no option is a usage error) and a stated reaction to an unknown session id.
- F7 (Medium): the order of overlapping rules when no record exists is stated once and tested against that order (see M-c).
- F8 (Medium): every requirement id and every owner decision (the marker rule, the alert bound, the restart rule, the handoff command) appears in the plan's coverage on exactly the tasks that deliver it, with none left on a task that does not touch it.
- F9 (Note): the check that `owned --help` is registered is verified by the task that implements `owned`, not only by the registration task.
- F10 (Note): the interface document names the follow-up that the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`.

Review record: adversarial/self-review.md (first review of the merged proposal, FAIL), adversarial/self-review-r1.md (second review of r1, FAIL), adversarial/self-review-r2.md (third review of r2, PASS, six minor findings), adversarial/self-review-r3.md (first review of r3 with the owner's restart rule, FAIL with four Medium findings, all repaired) and adversarial/self-review-r3b.md (re-review), all in `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/`.
~~~~

### tests/cli/test_cli_registration.py:30-60

```python

# Every top-level command registered on `main` (20). The set is intentionally a
# frozen snapshot: adding, removing or renaming a top-level command must force
# a deliberate test update, so the roster test asserts equality, not a subset.
EXPECTED_TOP_LEVEL_COMMANDS: frozenset[str] = frozenset(
    {
        "asks",
        "contract",
        "doctor",
        "engine",
        "estimate",
        "eval",
        "init-lite",
        "install",
        "install-skill",
        "issue-pipeline",
        "issue-watch",
        "mcp",
        "observe",
        "recommend",
        "reflect",
        "review",
        "swarm",
        "sweep",
        "update",
        "version",
    }
)


def _assert_top_level_roster(commands: dict[str, click.Command]) -> None:
```

### tests/skills/test_worker_contract.py:22-62

```python
_THIS = sys.modules[__name__]

# rule -> (identifier that must share a line with the first phrase, or None; phrases)
RULE_PHRASES = {
    # Terms
    "worker-run": (
        None,
        [
            "a session that received an Orca preamble carrying a Task ID and a Dispatch ID"
        ],
    ),
    "unattended-mode": (
        None,
        [
            "The mode is selected only by the flag (decision D1)",
            "No command detects Orca, its preamble or its environment",
        ],
    ),
    "flag-parse-rule": (
        None,
        ["counts only as a standalone argument token outside any quoted argument"],
    ),
    "person-mode-refusal": (
        None,
        ["every command refuses the flags that exist to involve a person"],
    ),
    "report-directory": (
        None,
        ["Passing neither, or both, is refused before any work"],
    ),
    "brief-guard-scope": (
        None,
        [
            "it applies only in a session whose current prompt carries a live Orca preamble with Task and Dispatch IDs"
        ],
    ),
    "brief-guard-case-1": (
        None,
        [
            "(case 1) every existing copy has an `## Unattended mode` section and the line lacks a standalone `--unattended`",
            "guard refused: brief lacks --unattended",
```

### tests/skills/test_worker_contract.py:1354-1370

```python
def _contract() -> str:
    return Path(_THIS.CONTRACT_PATH).read_text(encoding="utf-8")


def _check_rule(text: str, rule: str) -> None:
    if rule.startswith("api-error-"):
        heading = "**API-error continuation.**"
        assert text.count(heading) == 1, "API-error rule must have one owned subsection"
        text = text.split(heading, 1)[1].split("**The resume note.**", 1)[0]
    ident, phrases = RULE_PHRASES[rule]
    for phrase in phrases:
        assert phrase in text, f"{rule}: missing phrase {phrase!r}"
    if ident is not None:
        assert any(
            ident in line and phrases[0] in line for line in text.splitlines()
        ), f"{rule}: {ident} is not stated on the line carrying {phrases[0]!r}"

```

### tests/skills/test_worker_contract.py:2010-2021

```python
def test_contract_names_the_safety_net_job_as_the_installer_defines_it():
    """The job name, schedule and precheck the contract states are the installer's."""
    from superclaude.cli.asks import net

    text = _contract()
    assert f"`{net.NET_NAME}`" in text
    assert f"`{net.TRIGGER}`" in text
    assert f"`{net.PRECHECK}`" in text
    assert "`superclaude asks install-net --workspace" in text
    assert (
        net.STALE_AFTER_S == 10 * 60
    )  # the 10 minutes the contract states for a lapse
```

### tests/engine/test_callsite_inventory.py:55-102

```python
FILES = [*sorted((CLI / "asks").glob("*.py")), CLI / "sweep" / "ledger.py"]
FILES.append(CLI / "engine" / "orca.py")
FILES += sorted((CLI / "coord_watch").glob("*.py"))
# The only two functions that may send: the ask relay and the change watcher's wake.
SEND_SITES = {("asks/relay.py", "orca_send"), ("coord_watch/send.py", "send_wake")}

# (file, function, callee, number of sites): the policy that function's argv must fit
CALLS = {
    ("asks/net.py", "list_automations", "runner", 1): "control",
    ("asks/net.py", "install_net", "runner", 1): "control",
    ("asks/relay.py", "discover_project_run", "read_runner", 1): "read",
    ("asks/relay.py", "orca_send", "send_runner", 1): "send",
    ("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git",
    ("coord_watch/send.py", "send_wake", "send_runner", 1): "watch_send",
    ("coord_watch/target.py", "find_coordinator_run", "read_runner", 1): "watch_read",
    ("coord_watch/target.py", "_origin_name", "subprocess.run", 1): "watch_git",
    ("sweep/ledger.py", "_fetch_workers", "_call", 1): "ledger",
    ("sweep/ledger.py", "build_ledger", "_call", 3): "ledger",
}
# Starters that run neither an Orca nor a git read: each is named, with the reason it has no policy.
OTHER = {
    (
        "asks/relay.py",
        "run_sweep",
        "subprocess.run",
        1,
    ),  # ``superclaude sweep run`` as a child
    (
        "sweep/ledger.py",
        "_call",
        "runner",
        1,
    ),  # the dispatcher: its argv comes from its callers
    (
        "engine/orca.py",
        "orca_runner",
        "subprocess.run",
        1,
    ),  # the shared, unchecked runner
}
# The runner handed to a caller: the two ``net`` commands get the checked control-plane runner, and
# ``sweep ledger`` keeps the unchecked one (its policy is checked by the static test only).
REFS = {
    ("asks/commands.py", "install_net_command", "ref:control_runner"),
    ("asks/commands.py", "net_status_command", "ref:control_runner"),
    ("sweep/ledger.py", "ledger_command", "ref:orca_runner"),
}
PAID_REFS = {("harness.py", "__init__"), ("harness.py", "remove_net")}
```

### src/superclaude/core/WORKER-CONTRACT.md:95-125

```
Continuing an interrupted API request within the same live, unchanged brief under **API-error continuation** below is not a replacement retry Task. It never changes the brief, reopens a settled attempt or relaxes WC-6 settlement, failed-start or restart protections.

### Run rule

The owner decided on 2026-12-01 that a project uses one Orca Run. Issue 755 reported that a terminal reads only the inbox of the Run it is bound to, so after a second Run a worker's question in the first Run sat unread for about 10 hours; one Run avoids that case.

- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.
- Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound, it counts only the Runs of its own project: `run-list` is host-wide, so the Runs of other projects and legacy rows do not count, and a project Run is one whose objective starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL). If exactly one Run of its project is listed, it binds that Run with `run-use`. If several are, it stops and reports to the person. If none is, it never binds a Run whose objective names another project or lacks the prefix: it names any such Run to the person and stops, and it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes. The objective of a Run made this way starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL), so the project lookup in the next bullet can find it; a Run whose objective lacks that prefix is reported to the person, never renamed or replaced.
- After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`. When no Run is bound, it finds that existing Run before `run-use` by reading `run-list` for the one Run whose objective starts with `COORD-<RepoName>`, the same lookup `superclaude asks relay` uses when no Run is bound; it applies the count of the previous bullet: Runs of other projects and legacy rows are not counted, exactly one match is bound with `run-use`, and every other result is handled as that bullet says. The lookup only finds the Run: `run-use` stays the coordinator's duty and the relay never binds.
- A second Run is made only on the owner's decision given in chat, never on the coordinator's own judgement, and not before the owner has recorded that a disposable test showed `run-use` loses no queued messages, that `/sc:closeout` and the observer handle more than one Run, and that one coordinator can hold a live wait on each Run.
- A rollover to a new Run never happens while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox no one waits on; it is the owner's decision in chat, and two Runs are never open for new dispatches at once.
- A fenced or stuck consumer is reported to the person at once and fixed by a `run-use` rebind, not by a new Run.
- Each open Task title is exactly `<owner>/<repo>#<N>` for its issue (for this repository `IronbellyOrg/IronClaude#755`) and is unique among open Tasks, because `/sc:closeout` matches a Task by that exact title when it has no dispatch id.
- A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13).
- This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact.

### What the coordinator owes each worker

The contract only works if the brief carries what the command would otherwise ask a person. For each Task the coordinator's brief states:

- the exact command line, including `--unattended` where the command accepts it at this phase, and every flag the command's brief rule lists as required, written as a `Command:` line in the layout below;
- the report directory, unique to this Task, so the contract path is known before dispatch (WC-4, WC-11);
- the blocked-gate policy line, `On a blocked gate: report blocked` or `On a blocked gate: ask the coordinator` (WC-3);
- whether the end-of-Task local commit is authorized, quoting the user's instruction word for word (decision D4);
- that no other outward action can be authorized;
- the worktree placement: the shared feature worktree, or a child worktree created by Orca with `worker-start --worktree new-child --base-branch <feature branch>` when WC-11 requires one, with `--setup skip` unless "Feature worktree and child worktrees" allows setup.

After `worker_done`, the coordinator opens the contract, then releases or reuses the worker.

### Liveness supervision

```

### src/superclaude/core/WORKER-CONTRACT.md:440-470

```
Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection.

These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline <level> --stage <stage>` (any level), or, for a claim of a Ready issue, with `/sc:issue --claim <N> --pipeline <level>` and no `--stage`, and that this coordinator now owns. Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down. The CLI verbs named here are the `superclaude issue-pipeline` group.

- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json`, the kept claim line for that issue in `launch-prompts.json` in the same watcher state directory (both read-only), and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level come first from the watcher's launch prompt for that issue: the `launch_prompt` of the `claimed` entry in `dispatch.json`, which belongs to that launch attempt, and for an older entry that has none the kept claim line in `launch-prompts.json` (its `--pipeline`, `--submit` and `--stage` words give the level and the stage; the store keeps neither the Status nor the Pipeline itself). The kept line is a best-effort cache keyed by issue number that a re-arm can leave from an earlier attempt, so the coordinator trusts it only when it agrees with the `Stage:` and `Level:` lines of `next-steps.md` where those exist; on a disagreement it reports both to the owner and starts nothing. The `Stage:` and `Level:` lines of `next-steps.md` are a copy of that prompt and exist only when the claim reached its Wave 5, so a claim that stopped earlier has none. When no launch prompt exists, the coordinator uses that copy if it is there; when the copy is missing too, it asks the owner and never guesses a level or a stage. The `unadopted` rows of `pending-list` (the first step of the Wake order below) are the candidates for this duty: a `report` row is told to the owner and starts nothing, and a row with `ready` false waits for the next wake, because its claim session has not finished writing `issue-summary.md` and `next-steps.md`. A worker starts only at level `none`, and an `unknown` entry in `dispatch.json` is reported to the owner and never relaunched by the coordinator (the watcher's own gated replay is not the coordinator's to start). The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate. For every step except the plan-hash approval of the existing plan boundary, the read of approval, assignment, labels, edits since approval and the live Status is `superclaude issue-pipeline claim-status --repo <the issue's repo> <N>` (read-only; it refuses no Status, so an approved issue at In review is accepted with its Status printed as data); `stage-status` stays for the plan-hash approval only. Before `adopt-create`, run `superclaude issue-pipeline steps-check --next-steps <the checkout's next-steps.md> --stage <stage> --level none`, where `<stage>` is derived from the fresh `claim-status` live Status through the Status table below. A refusal is reported to the person; it does not stop the start, because the brief is built from that table and the chain written in the file is not run. No hash is stored at level `none`, so the file can change between the check and the start.
- **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Backlog, In progress, In review and Done start nothing. Ready starts nothing at level `none` (the watcher ends it `ready_level_none`: a Pipeline is required); a Ready claim at the other levels carries no stage word in its prompt and is started through the Handoff duty below. Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote; that agent runs the stage command from its launch prompt, and the brief for it is built with a `level` slot (the `launch` row), not with the table above. The end Status of every stage is In review. For this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim.
- **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
- **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
- **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt.
- **Handoff duty (levels `worktree`, `full` and `full-submit`).** A claim at one of these levels starts no agent. It writes one JSON handoff record (`superclaude issue-pipeline handoff-create`) in the issue folder and ends. The coordinator then starts the one work agent, at each wake, for each issue whose handoff is not `settled`, after the `claim-status` read of step 1 of the Wake order. Every read of Orca in these steps is read-only. The steps run in this order, and a failed step stops the later ones:
  1. **H1 Discover.** Run `superclaude issue-pipeline handoff-show <the issue folder> --issue <N>` over the `.dev/issues/*/handoff/` folders of the checkout that ran the claim. It prints a list, because a worktree can have several attempts. Nothing found: nothing to do.
  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start, and also runs the same route floor check, which judges the worktree's own `next-steps.md` that H2 does not hash. A hash mismatch, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of a record are real for a claim made with `--stage`, because the coordinator adopts only issues the watcher claimed; a claim the watcher did not make is never adopted. A claim of a Ready issue (issue 1057) carries no `--stage`: its chain is the recommended chain, not a stage chain, and Wave 5 step 4b of the claim does not check it, so when the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, or for an older entry the kept claim line) has no `--stage` word, H2 skips `steps-check` for that record. The live Status is not the test, because the Status of a Ready claim moves to In progress once its worker begins, and a later H2 of the same handoff must keep the exemption. The worktree's own copy of `next-steps.md` is not hashed. A different `steps-check` hash or a `steps-check` refusal is likewise reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
  3. **H3 Eligibility.** Run `claim-status --repo <the issue's repo> <N>` (approval, assignment, labels, live Status). Read the watcher store's `claimed` entry (read-only), write its approval event into the handoff with `handoff-mark` (`approval_event_id`, a write without a state change), and refuse when the handoff `level` differs from the level in the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, which belongs to that launch attempt, or for an older entry that has none the kept claim line in `launch-prompts.json`, which counts as a mismatch when it disagrees with the `Level:` line of `next-steps.md`, because a re-arm can leave a line from an earlier attempt), or, when neither exists, from the `Level:` line of the claim's `next-steps.md` in the issue folder, which is its copy (`full --submit` in any of them is `full-submit` in the handoff); the store keeps no pipeline value of its own and `claim-status` prints none, so the launch prompt is the source. Any mismatch: record the `error_code`, report it, start nothing.
  4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or an adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `handoff-mark --to settled` when `complete` ran or the worktree is gone, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
  5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.
  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9. The adoption row is keyed by issue and stage only and nothing retires it, so a new attempt at the same issue and stage after an earlier handoff settled also gets `already-started` here: it starts nothing and a person decides (this feature does not change that key).
  7. **H7 Start intent.** Run `pending --level <level>` once and keep its nonce; it publishes a new nonce on every call, so it is never called twice for one start intent. For level `full-submit` run `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --handoff-branch <the branch of the handoff record>`: the script reads the branch from that worktree itself and refuses a `--handoff-branch` that differs or a branch that is not the issue's own (`issue-<N>` or `issue-<N>-...` as the last path component), so the handoff value is only a cross-check and the worker never supplies the branch. The record it writes (`full-submit`, a newline, the branch) is what lets the launch-level guard and the git pre-push hook allow pushes to that one branch and no other. The other levels take no `--number`, `--worktree` or `--handoff-branch`. Then run `handoff-mark --to start-reserved --expect-revision <n> --set execution.nonce=<nonce> --set execution.start_intent_id=<id>`. That mark creates the start-intent file itself; the coordinator never creates it. After a crash a repeated mark that finds the file returns `blocked` with `intent-exists`: do not call `pending` again, go to H9. A second mark on a record already at `start-reserved` returns `conflict` or a refusal and creates no second intent. A refused mark creates no file, so it never burns the one start.
  8. **H8 Start.** Build the brief with `superclaude.cli.issue_pipeline.brief` (`build` with `level` and the nonce; the `launch` row) and run `worker-start --worktree path:<the exact worktree> --agent claude --spec <the brief>`, as for level `none`. A timeout never removes the intent or the pending record. A reply that is lost or not ready: `adopt-mark --state uncertain`, then H9.
  9. **H9 Read back.** Run `worker-list`: exactly one Dispatch in this worktree newer than the start intent gives the `dispatch_id` and the `run_id`, both read from Orca and never from a file. Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started` with the Dispatch id, and write the `by-dispatch/<dispatch_id>` pointer. On a recovery, write only what is missing: when the adoption row already names this Dispatch as `started` (`adopt-mark --state started` refuses a second `started` with `bad-move`), skip that mark and go on; when the handoff is already `coordinator-agent-started` with this Dispatch id, skip its mark too. Zero or several matches: a person decides, and nothing starts a second time. A start is never retried for an `uncertain` adoption row; settle it by reading `worker-list`.
  10. **H10 Verify.** Count again as in H4 (the handoff's own Dispatch is the expected agent, not a foreign one): governed starts for the issue at most 1 and live agent sessions reported (expected 1), then `handoff-mark --to cleaned-up`. Later, when `complete` ran or the worktree is gone, `handoff-mark --to settled`. A count of 2 is reported with the terminal handles; nothing is closed automatically.

  A handoff whose `outcome` is `failed` or `blocked` is reported and starts nothing. When the coordinator is down the records wait. A coordinator that returns cannot start twice: the start-intent file is an exclusive create and the adoption row refuses a second start.
- **Asks from a claimed session (issue 980).** The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike. The marker line is WC-20. The claim session is launched by `orca agent launch` and retired in H5, so it never has a Dispatch and its asks go by the marker line; the coordinator's start in H8 is the Run binding, and no handoff step, record or state changes. A handoff whose Dispatch H9 could not read back (`uncertain`) is reported to the person, and its asks reach the person through the marker line only.
- **Closure clause.** The coordinator may close another session's terminal only when all four hold: its handle is recorded in the handoff; the handle differs from the coordinator's own handle; the handoff is `handed-off`; and the terminal shows an idle empty prompt on two reads 5 minutes apart. Then it runs `orca terminal close --terminal <handle> --tab --json`, and nowhere else. It never closes a terminal whose handle is unrecorded, and it never takes a handle from a list filter.
- **Run rule.** The coordinator holds exactly one Run for the work it starts. After a restart it rebinds with `run-use` to the `run_id` of the last open handoff's `execution`; it never runs `run-create` because of a claim wake. For a Dispatch in another Run it reads `worker-list --run <id>` and `task-list --run <id>` (read-only, no bind) at each wake, so a finished worker in an unbound Run is seen and routed to a person. The Run id always comes from Orca, never from the handoff or the brief. Issues 755 and 786 own the Run lifecycle; this rule is the minimum until they settle it.
- **Closeout.** The Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`. It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask. A handoff no coordinator ever acted on has no Task; closeout then ends the task item as `not_reached`, which is stated and is not a fault.
- **Identity.** The JSON handoff record is the identity of a handoff. `handoff.md` and `new-session-prompt.md` are bodies only. When sources disagree the order of authority is Orca, then the adoption row, then `handoff.execution`, then a legacy `launch` entry.
- **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`). The approval is the GitHub evidence `stage-status` accepts or, once the dashboard answer path is released, the person's dashboard response (WC-3), or the coordinator's relay of the person's approval as WC-3 defines it, never the coordinator's own word. Reading a dashboard response or a relay in this flow is a code follow-up: `approval_record` accepts only the label, comment and reply channels today.
- **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
- **Ruling relayed to a governed work agent.** When a governed work agent's `ask` reaches the coordinator's inbox with a first body line `DECISION NEEDED:` for a Ruling halt (`E-HALT-QA` or `E-NO-RULING`) that names the plan path, each halted task id and the exact scope to accept, the coordinator relays the question to the person as WC-20 and its delivery limit say, and the plan stays frozen. It replies to that ask (the reply route of the ask, with no `--to`) with a relay only when the person's answer reached its own chat, `run-current` shows it bound to the agent's Run, conditions (5) and (6) of the freeze procedure hold in that worktree (read-only), the ask is still open and `worker-list` shows the agent as the same live Dispatch, and the relay names every halted task id the ask named (for a governed work agent the halted tasks that condition (2) of the freeze procedure speaks of are the task ids named in its own ask, read from its `halt` records in the ledger, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`). The reply carries the person's quoted words naming the task and what is accepted, the exact scope, the date, the coordinator's own name and the explanation the person confirmed (reason and cost-if-wrong). The coordinator never types the relay into the agent's terminal, creates no resume Task in that worktree (step H10 expects one governed agent there) and never writes or edits the ledger. When a condition fails it sends nothing, keeps the plan frozen, leaves the ask open and tells the person which condition failed, and the person can answer in the agent's own session (clause (a)). An ask that is only a marker line, with no `ask` message, has no relay route and the person answers in that session (S14). After the agent's ack the coordinator reads the ledger and the result file, and a status body whose second line starts `relay record refused:` is reported to the person with the failed check while the plan stays frozen.
- **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (listed in the `files` rows of `pending-list` at each wake; a row whose `copies` is above 1 is reported, not acted on), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--stage <research|spec|plan|implement|debug>] [--summary <the result file>]`, only under that issue's grant row. `--stage` is the last stage of the chain the agent ran; one approval then carries one result comment per stage, and a repeat of the same stage posts nothing new. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control. The one exception is a failed or blocked result file of a hand-back round: the Not-done result duty below handles it as the `replan_failed` stop, and no `complete` runs for it.
```

### src/superclaude/commands/explain.md:1-14

```
---
name: explain
description: "Provide clear explanations of code, concepts, and system behavior with educational clarity"
category: workflow
complexity: standard
mcp-servers: [litellm, context7, codegraph]
personas: [educator, architect, security]
---

# /sc:explain - Code and Concept Explanation

## Triggers

- Code understanding and documentation requests for complex functionality
```

### tests/commands/test_frontmatter_delimiters.py:1-40

```python
"""Every distributable command must open with a frontmatter delimiter."""

from pathlib import Path

from superclaude.cli.install_commands import _EXCLUDE_FILES

ROOT = Path(__file__).resolve().parents[2]
COMMANDS = ROOT / "src/superclaude/commands"


def test_distributable_commands_have_opening_frontmatter_delimiters():
    commands = [
        path
        for path in sorted(COMMANDS.glob("*.md"))
        if path.name not in _EXCLUDE_FILES
    ]
    assert commands, f"No distributable commands found in {COMMANDS}"
    missing = [
        str(path.relative_to(ROOT))
        for path in commands
        if not path.read_text(encoding="utf-8").startswith("---\n")
    ]
    assert not missing, "Commands missing opening frontmatter delimiter:\n" + "\n".join(
        missing
    )
```

## Coverage slice

| Requirement | Source | Spec line | Status | Matched task |
|---|---|---|---|---|
| REQ-1399001 | parsed | source.md:20 | covered | Task 3,Task 4,Task 15 |
| REQ-1399002 | parsed | source.md:21 | covered | Task 4,Task 5,Task 6,Task 10,Task 13,Task 15 |
| REQ-1399003 | parsed | source.md:22 | covered | Task 8,Task 10,Task 15,Task 16 |
| REQ-1399004 | parsed | source.md:23 | covered | Task 1,Task 5,Task 7,Task 11,Task 12 |
| REQ-1399005 | parsed | source.md:24 | covered | Task 16 |
| INF-001 | inferred | source.md:7 | covered | Task 11 |
| INF-003 | inferred | source.md:9 | covered | Task 13 |
| INF-004 | inferred | source.md:3 | UNMAPPED | - |
| INF-005 | inferred | source.md:10 | covered | Task 12 |
| INF-006 | inferred | source.md:39 | covered | Task 9 |
| INF-007 | inferred | source.md:40 | covered | Task 11 |
| INF-008 | inferred | source.md:41 | covered | Task 15 |
| INF-009 | inferred | source.md:49 | covered | Task 5 |
| INF-010 | inferred | source.md:50 | covered | Task 16 |
| INF-011 | inferred | source.md:82 | covered | Task 4 |
| INF-012 | inferred | source.md:83 | covered | Task 6 |
| INF-013 | inferred | source.md:84 | covered | Task 16 |
| INF-014 | inferred | source.md:86 | covered | Task 4 |
| INF-015 | inferred | source.md:92 | covered | Task 7 |
| INF-016 | inferred | source.md:94 | covered | Task 16 |
| INF-017 | inferred | source.md:95 | covered | Task 8 |
| INF-018 | inferred | source.md:143 | covered | Task 8 |
| INF-019 | inferred | source.md:139 | covered | Task 8 |
| INF-020 | inferred | source.md:76 | covered | Task 3 |
| INF-021 | inferred | source.md:72 | covered | Task 2 |
| INF-022 | inferred | source.md:70 | covered | Task 3 |
| INF-024 | inferred | source.md:182 | covered | Task 12 |
| INF-025 | inferred | source.md:183 | covered | Task 12 |
| INF-026 | inferred | source.md:196 | covered | Task 10 |
| INF-027 | inferred | source.md:196 | covered | Task 10 |
| INF-028 | inferred | source.md:197 | covered | Task 15 |
| INF-030 | inferred | source.md:209 | covered | Task 15 |
| INF-031 | inferred | source.md:177 | UNMAPPED | - |
| INF-032 | inferred | source.md:287 | covered | Task 7 |
| INF-033 | inferred | source.md:83 | covered | Task 6 |
| INF-034 | inferred | source.md:339 | covered | Task 5 |
| INF-035 | inferred | source.md:341 | covered | Task 8 |
| INF-133 | inferred | source.md:190 | covered | Task 15 |
| INF-134 | inferred | source.md:302 | covered | Task 13 |
| INF-135 | inferred | source.md:200 | covered | Task 15 |
| INF-136 | inferred | source.md:218 | covered | Task 13 |
| INF-137 | inferred | source.md:204 | covered | Task 15 |
| INF-138 | inferred | source.md:219 | covered | Task 13 |
