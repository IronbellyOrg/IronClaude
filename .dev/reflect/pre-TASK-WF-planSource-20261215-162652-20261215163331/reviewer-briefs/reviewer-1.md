# Reviewer brief 1 (analyzer, model class sonnet)

You audit a PLAN (the tasklist) against its driving SPEC before any code is written (UC-1, pre-execution). Read-only: edit nothing, run no shell or git. Judge the plan, not the spec's wisdom. Look for concrete defects: a spec requirement the plan drops or contradicts, acceptance criteria that cannot be satisfied or checked in the order the plan runs the tasks, a task that cites repo facts (files, symbols, line numbers, test names) that are wrong or would break existing tests, forward or missing dependencies, and violations of the plan gate rules (no checkbox or numbered lines; each REQ id on a Covers line inside a task body and nowhere else). Verify every repo claim you cite by Reading the file; a citation you did not Read is an [INFERRED] claim and must say so. Grade each finding by consequence: blocking only when correcting it would change a required behaviour, an acceptance check or a named decision (or it is a safety/data-loss risk); a real but non-blocking weakness is MAJOR with blocking false; wording or form only is MINOR. A zero-finding result is valid only if you state what you checked. Return your complete card as your final message (the orchestrator saves it); do not write any file.

Persona: analyzer. Focus on root-cause level defects: internal contradictions between tasks, acceptance criteria that conflict with existing tests or code (check tests/asks/test_asks.py, src/superclaude/cli/asks/net.py, the engine state helpers), wrong dependencies and ordering, and decisions the plan leaves ambiguous that an implementer would have to guess.

## T1 card excerpt

## Routing

- `coverage_degraded: parsed-sparse` (34 inferred > 5 parsed) is a table-wide pre-filter: no Tier 1 stop may fire. Independently, `S_domains` = 3 triggers §5.3 rule 4 and `S_scope` 14 exceeds the T1 ceiling. Decision: Tier 2.

## Findings (grounded; each cites a line that was Read)

- F1. Task 9 acceptance asks `coordinator-standing --help` to list `owned`, which exists only after Task 10 (phase 4), and says "Task 10 extends it", but Task 10's acceptance has no `--help` check. Task 9 depends on Task 7 only (tasklist:144, :149; Task 10 acceptance at tasklist:163-167). An implementer executing in order cannot satisfy line 149 at Task 9 and nothing later verifies it.
- F2. Task 12 asks `install_net` to "report the existing job's `reuseSession` value" and to "keep `exists`" (tasklist:186) while requiring the existing tests to pass (tasklist:193). Those tests compare the whole returned dict: `tests/asks/test_asks.py:563-566` expects `{"status": "exists", "enabled": True}` and `:596` expects `{"status": "exists", "enabled": False}`; the fake rows there carry no `reuseSession` key (`tests/asks/test_asks.py:552`). Adding a key to the `exists` result breaks them, and the plan defines no behaviour for a listed job that has no `reuseSession` key at all (is a missing key false, so `needs-migration`?). The field name `reuseSession` itself is unverified (source.md:208 says the verbs are unverified).
- F3. Task 8 and Task 7 use two different default lock stories: Task 7 says `decide` and `begin-create` must not take `${HOME}/.aidev/coordinator-ensure.lock` (cron already holds it), while `decide` still writes the record and the state file; a person running `decide` by hand while the cron holds nothing is unguarded. Source.md:169 only requires the lock for person-run commands, so this matches the spec; noted as a risk, not a defect.
- F4. `owned` (Task 10) needs the Orca worktree list and `worker-list`; the plan builds a new `Policy` but does not say how `tests/engine/test_callsite_inventory.py` (FILES list at :55-57 scans only `asks/`, `sweep/ledger.py`, `engine/orca.py`, `coord_watch/`) will see the new call sites. The new package is outside every scan, so the policy is enforced only by its own test (tasklist:167). Acceptable, but not stated.
- F5. Task 13 adds `RULE_PHRASES` entries; `tests/skills/test_worker_contract.py` parametrizes every rule through `test_rule_check_fails_when_rule_removed` and the `must_becomes_may` mutation tests (:1812-1832), so wording must contain a MUST-style phrase the mutation tests can flip. The task tells the implementer to "use the rule wording the other checks accept" (tasklist, Task 13), which is correct but vague.
- F6. Task 4 and Task 5 split one decision function into two tasks that edit the same function in `decide.py`; Task 5 is sequenced after Task 4 and the shared evaluation order is stated in both, so they stand alone adequately.
- F7. The plan has no task that records the "script's title test is case-sensitive and misses `COORD-Ironclaude-2`" follow-up for the Coder side (source.md:196); Task 14 lists the fixtures but not that follow-up. Minor.

## Recommendations (each names a target)

- Fix F1 by moving the `owned` listing check to Task 10's acceptance or dropping it from Task 9 (tasklist:149).
- Fix F2 by stating that `reuseSession` is added to the `install_net` result only when the listed row carries that key and is false (status `needs-migration`), leaving the `exists` dict byte-equal to today's, and by saying what a missing key means (tasklist:186-193).
- F7: add the case-sensitivity follow-up to Task 14's list (tasklist, Task 14 body).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T16:30:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1399 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1399

### .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:1-223

```
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSource-20261215-162652
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Issue 1399: resume the standing coordinator after a restart and never create a second one (IronClaude branch)

Source: ./source.md
Goal: After a workspace restart the Coder script can ask one new `superclaude coordinator-standing` verb group whether to keep, wait for, report on, or create a coordinator session. A session is created at most once, an existing coordinator is never duplicated, the ask-net automation reuses its session, and the coordinator rules and an owner-facing interface document describe the restart and ownership behaviour.

## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/` and `tests/` only (plus the one document named in Task 14). The `.claude/` copies are made by `make sync-dev` and are never staged.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The open owner decision L3 (attach an existing agent or terminal to a Run without a new agent) is not implemented and not decided by any task. Ownership is delivered at the report level (L0), the coordinator adoption rule (L1) and takeover with the owner's go (L2) only, and the text a task writes must say that L3 is open.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.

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

In `src/superclaude/cli/coord_standing/decide.py` add the answer function for the case where at least one coordinator terminal is connected, using one fixed evaluation order for the whole function (the order of this task and Task 5): unreadable input gives `unknown` first and writes nothing; then the connected-terminal rules below; saved evidence (a saved conversation or tab record for the Coordinator folder) never overrides a matched, identity-passing connected terminal, because a connected coordinator always has its own saved conversation. Rules: when a matched terminal's session id equals the record's id the answer is `keep` (reason `standing-connected`) and every other connected terminal is listed in `extras` (handles), nothing is closed; the `session-id-changed` wait applies only when the standing session is not connected, that is when no matched terminal runs the record's id and a matched terminal runs a different id (for example after `/clear` in the standing tab), answer `wait` with reason `session-id-changed`; with a record and only unmatched terminals the answer is `wait` (`unmatched-terminals`); with no record, exactly one matched terminal that passes the identity check gives `keep` (reason `first-seen-recorded`) and the record is written through Task 1's store; with no record and more than one connected terminal, or a first-seen terminal that fails the identity check, the answer is `ambiguous` (reason `identity-check-failed` for a failed identity check) and carries `candidates` (session id, last-activity time, label), newest first; with no record and a connected terminal that has no match the answer is `unknown` (reason `no-match-for-connected-terminal`).

Covers: REQ-1399001, REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_connected.py` passes and covers: a matched terminal with the record's id gives `keep`; the standing session connected plus two other terminals gives `keep` with `extras` of two handles and no tab closed; a launched session now connected, matched, identity-passing, with its own saved conversation and tab record present and no record yet gives `keep` and writes the record, and a second run answers `keep` from the record (this test must fail if saved evidence is allowed to override such a terminal).
- A matched terminal with a session id different from the record's, and no matched terminal with the record's id, gives `wait` with reason `session-id-changed` and never `keep`; with the standing session connected and an extra matched tab on another session the answer stays `keep` with that tab in `extras`.
- A connected terminal with no tab record gives `unknown` when no record exists and `wait` (`unmatched-terminals`) when a record exists, never `keep`.
- A first-seen terminal failing the identity check (claim tab, automation session, `COORD-IronClaude-tools`) gives `ambiguous` with reason `identity-check-failed` and a candidates list; two connected terminals and no record give `ambiguous`.
- An unparseable terminal list, an unreadable tab-records directory and a corrupt record each give `unknown` and no file is written.

## Task 5: Answer logic when no coordinator terminal is connected

Depends on: Task 4

Continue the same answer function (same evaluation order) for the case where no coordinator terminal is connected or the Coordinator worktree is missing. In order: a record exists and the worktree is missing gives `wait` (`worktree-missing`), a person decides; a record exists and nothing is connected gives `wait` (`record-no-terminal`); the creation marker is spent and no session has appeared gives `wait` (`marker-spent`), and this comes before any saved-evidence answer; no record, no marker and saved evidence (a saved conversation or a tab record for the Coordinator folder) gives `ambiguous` (`saved-evidence-blocks-create`) with `candidates`, never `create`; with no record, no connected terminal, no marker and no saved evidence the answer is `create` (`no-prior-session`). When the worktree is missing and `--worktree-path` is absent, the saved-evidence check goes by repo name (Task 2); when that pattern cannot be evaluated the answer is `unknown`. A pure function: it writes nothing, it never launches anything and it never reads `worker-list`.

Covers: REQ-1399002, REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_idle.py` passes and covers: the real 2026-12-13 shape (no record, nothing connected, a saved conversation and 30 tab records for the Coordinator folder present, no marker) gives `ambiguous` with candidates and never `create`, and the test fails if the saved-evidence block is removed; the same state with a record gives `wait` (`record-no-terminal`); a new workspace with no evidence and nothing connected gives `create`, and after the marker is spent the next answer is `wait` (`marker-spent`) even when saved evidence has appeared.
- `--worktree-missing` with a record gives `wait` (`worktree-missing`); with no record, no evidence and no marker gives `create`; after the marker is spent gives `wait`; with no worktree path and a planted evidence folder for the repo gives `ambiguous`, not `create`; an unevaluable by-name pattern gives `unknown`.
- Overlapping answers follow the one order stated in the task (unknown, then connected-terminal rules, then worktree-missing, record, marker, evidence, create) and a parametrized test pins that order.
- The function is asserted to perform no file write and no Orca call.

## Task 6: Add the waiting state and the 24-hour alert

Depends on: Task 5

Extend the decision step in `src/superclaude/cli/coord_standing/decide.py` (or a small `waiting.py` it imports) with the alert bound, using the state file of Task 1. Rules: the first run that answers `wait` or `ambiguous` writes `waiting_since`; the answer carries `alert: true` once `now - waiting_since` exceeds the bound (default 24 hours, taken from the environment variable `COORD_WAIT_ALERT_SECS`, default 86400) and then at most once per 24 hours, counted from `last_alert`, which is written when an alert is raised; `waiting_since` and `last_alert` are cleared when the answer is `keep` or `create`; an `unknown` answer neither sets nor clears them. The times use a clock parameter so tests can move time without sleeping. The alert only raises a flag in the answer: nothing is launched or changed because of it.

Covers: REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_alert.py` passes and shows: `alert` is false before the bound, true on the first run after it, false again within the next 24 hours, true again after 24 hours from `last_alert`; the same holds for an `ambiguous` host (an `ambiguous` answer is not silent).
- The times persist across a new process or a re-created module object (the test reads them back from the state file) and are cleared by a `keep` or `create` answer.
- A failed launch (marker spent, nothing connected) gives `wait` with reason `marker-spent`, and the alert follows the same bound.
- Setting `COORD_WAIT_ALERT_SECS` to a smaller value moves the bound; an invalid value falls back to 86400 and does not crash.

## Phase 3: Verb commands and registration

## Task 7: Add the `decide` and `begin-create` commands with the frozen output and exit codes

Depends on: Task 6

Add `src/superclaude/cli/coord_standing/commands.py` with the click group `coordinator_standing_group` (name `coordinator-standing`) and export it from `src/superclaude/cli/coord_standing/__init__.py`. `decide` takes `--repo`, `--worktree-path` (optional when `--worktree-missing` is given), `--worktree-id` or `--worktree-missing`, `--terminals-json`, `--worktrees-json`, `--state-dir`, `--tab-records-dir` and `--projects-dir`, runs Tasks 2 to 6, and prints exactly one JSON object `{"schema": "coordinator-standing/1", "repo": ..., "answer": "keep|wait|ambiguous|unknown|create", "session": ..., "extras": [...], "candidates": [...], "reason": ..., "alert": false}` with exit 0 for every answer including `unknown`. The reason codes are `standing-connected`, `first-seen-recorded`, `record-no-terminal`, `unmatched-terminals`, `marker-spent`, `saved-evidence-blocks-create`, `identity-check-failed`, `no-match-for-connected-terminal`, `worktree-missing`, `session-id-changed`, `unreadable-input`, `no-prior-session`. `begin-create --repo <Repo> [--state-dir <dir>]` writes the marker and exits 0 when it wrote it, exit 4 when the marker already exists. A click usage error exits 2; an internal error or a state directory that cannot be written exits 3 with no answer. `decide` and `begin-create` are called by the cron script, which already holds the lock `${HOME}/.aidev/coordinator-ensure.lock`, so they must not take that lock.

Covers: REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_contract.py` passes: it runs the commands through click's test runner and asserts the schema string, the closed set of answers and reason codes, exit 0 for each answer, exit 2 for a missing `--repo`, exit 3 for a state directory that cannot be written, and exit 4 for a second `begin-create`.
- The create-once flow runs end to end in a test: `decide` answers `create`, `begin-create` exits 0, the next `decide` answers `wait` with reason `marker-spent`, a second `begin-create` exits 4.
- An answer value outside the five listed never appears in output (the test enumerates every path of the answer function).
- `decide` run with `--worktree-missing` and no `--worktree-path` is accepted.

## Task 8: Add the person-run `record` and `clear` commands with the shared lock

Depends on: Task 7

In `src/superclaude/cli/coord_standing/commands.py` add `record --repo <Repo> --session <id> [--force]` and `clear --repo <Repo> [--record] [--marker]`. `record` sets the standing record and refuses a session id that has no saved conversation for the Coordinator folder unless `--force` is given. `clear --record` removes only the record, `clear --marker` removes only the spent marker, and neither removes anything it was not named for. Both commands take the same lock the cron and boot runs hold, `${HOME}/.aidev/coordinator-ensure.lock`, through `locked(path, lock_name, timeout)` of `src/superclaude/cli/engine/state.py` (:33; its lock file is `path.parent / lock_name`, so pass a path inside `${HOME}/.aidev` and the name `coordinator-ensure.lock`) with a short timeout; when the lock is held they exit 5 and print "busy, retry". Neither command ever closes a tab or launches a session.

Covers: REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_commands.py` passes: `record` without a saved conversation exits non-zero and writes nothing unless `--force`; `record` with a saved conversation writes the record; `clear --record` leaves the marker and `clear --marker` leaves the record (file existence asserted).
- With the lock file held by another process (flock in the test), `record` and `clear` exit 5 and change nothing.
- After a spent marker (a failed launch) `clear --marker` makes the next `decide` answer `create` again, and without it the answer stays `wait` with reason `marker-spent` (a person clears the marker; the script never does).
- After a matched terminal runs a new session id (the `/clear` case) the answer is `wait` with reason `session-id-changed`, and `record` with the new id then makes the next `decide` answer `keep`.
- The restart owner step `record --repo IronClaude --session <id>` works against a fixture where the saved conversation exists, which is the path the owner takes to name the standing coordinator before the restart.

## Task 9: Register the verb group on the CLI and update the command roster test

Depends on: Task 7

In `src/superclaude/cli/main.py` add the deferred registration for `coordinator_standing_group` after the `asks_group` block (:593-595), in the same style (import with the `noqa` comment used there, then `main.add_command(coordinator_standing_group, name="coordinator-standing")`). In `tests/cli/test_cli_registration.py` add `"coordinator-standing"` to `EXPECTED_TOP_LEVEL_COMMANDS` (:34) and update the count in the comment above it (currently 20). Check that no other test enumerates the top-level roster by running the whole `tests/cli/` folder.

Acceptance criteria:
- `uv run superclaude coordinator-standing --help` lists `decide`, `begin-create`, `record`, `clear` and `owned` (the `owned` command is added in Task 10; until then the check covers the four of this phase and Task 10 extends it).
- `uv run pytest tests/cli/ -v` passes, including `test_top_level_commands_equal_expected_roster` in `tests/cli/test_cli_registration.py`.
- `uv run pytest tests/engine/ -v` still passes (the import-boundary and zero-invocation tests in `tests/engine/` do not see the new group as a violation).

## Phase 4: Ownership report

## Task 10: Add the `owned` ownership report (L0)

Depends on: Task 7

Add `src/superclaude/cli/coord_standing/owned.py` and an `owned --repo <Repo>` command in `src/superclaude/cli/coord_standing/commands.py`. It resolves the Run the way the ask relay does: the Run bound to this terminal through `bind_run` of `src/superclaude/cli/sweep/probes.py` (:482), else the project Run found by `discover_project_run` of `src/superclaude/cli/asks/relay.py` (:244), reporting `unknown` instead of guessing when neither gives exactly one Run. It then reads `orchestration worker-list --run <id> --json` (worker rows carry `resource.worktreeId`, as `src/superclaude/cli/sweep/ledger.py:75` reads them) and the Orca worktree list for the repo, and prints JSON with the Run id, `under_run` (worktrees of the project that have a worker in the Run) and `not_under_run` (the rest). Every Orca call goes through a checked runner built with `checked_runner` from `src/superclaude/cli/asks/policy.py` (:57) and its own `Policy` listing exactly the argv it uses; do not edit `src/superclaude/cli/sweep/ledger.py` or the ask policies. The report is read-only: it attaches nothing, takes over nothing and never gates `decide`. The printed text names the limit: ownership at this level is a measured report, and attaching an existing agent to a Run (L3) is an open owner decision.

Covers: REQ-1399002, REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_owned.py` passes: with a fake Orca, `owned` lists the worktrees of the project that have a worker under the Run as `under_run` and the others as `not_under_run`; a failed `worker-list` read gives a non-zero exit and an error message, not an empty report.
- A test replaces the `worker-list` reader with one that raises on any call, runs `decide` for every answer case of Tasks 4 to 6, and asserts every answer is unchanged and the reader was never called (the coordinator owns everything only as a report; the session answer does not depend on it).
- A project with several or no Runs gives `unknown` for the Run and no guess.
- The command issues only the Orca argv listed in its policy (a test passes an unlisted argv and sees it refused).

## Phase 5: Ask-net automation

## Task 11: Make the ask-net job reuse its session

In `src/superclaude/cli/asks/net.py` change `create_args` (:31) so the argument at :44 is `"--reuse-session"` instead of `"--fresh-session"`, so later automation runs go to the previous live session of the job and no new coordinator-worktree session is started each run. In `tests/asks/test_asks.py` change the assertion at :573 (`"--fresh-session" in argv`) to pin `--reuse-session` and assert `--fresh-session` is absent. `src/superclaude/cli/asks/policy.py` builds `ASK_CONTROL` from `net.create_args` (:29), so no policy edit is expected; confirm that `tests/engine/test_allowlist_asks.py`, `tests/engine/test_callsite_inventory.py` (the `test_the_net_calls_fit_the_control_policy` test at :336) and `tests/asks/test_sentinel_pins.py` still pass, and fix any pin that names the old flag. The job stays `enabled: false` where it is today; this task does not switch any job on.

Covers: REQ-1399004

Acceptance criteria:
- `uv run pytest tests/asks/ tests/engine/ -v` passes with the argv pin on `--reuse-session`.
- `create_args("path:/x")` contains `--reuse-session` and does not contain `--fresh-session`; `ASK_CONTROL` still admits that argv (checked by the existing allowlist test).
- A repo-wide search for `fresh-session` outside `.dev/` and `CHANGELOG.md` finds nothing in `src/` or `tests/`.

## Task 12: Report and migrate an existing job that still starts fresh sessions

Depends on: Task 11

In `src/superclaude/cli/asks/net.py` make `install_net` (:77) report the existing job's `reuseSession` value and return the new status `needs-migration` when it is false (keep `exists` for a job that already reuses, and keep reporting `enabled`); never edit or enable the job from `install_net`. Add `superclaude asks install-net --migrate` to `install_net_command` in `src/superclaude/cli/asks/commands.py` (:135-146): it recreates the job with `--reuse-session` and runs only after the owner's go in chat (state this in the command help, as the command does today for first creation) and never switches a disabled job on. First read `orca automations --help` to find the verb that removes or edits an automation (it is not known today; the paid harness in `tests/paid/harness.py` uses `automations remove`), write the migration against that verb, and add the argv to the `ASK_CONTROL` policy in `src/superclaude/cli/asks/policy.py` and a row for each new runner call site to the `CALLS` table of `tests/engine/test_callsite_inventory.py` (:62), keeping `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` (:484) true. If no verb exists to edit or remove a job, stop at the `needs-migration` report and record in the command output that the migration needs the job removed by hand; do not invent a verb.

Covers: REQ-1399004

Acceptance criteria:
- `tests/asks/test_asks.py` has tests showing: `install_net` returns `needs-migration` for a listed job with `reuseSession: false`, returns `exists` for one with `reuseSession: true`, and never calls `automations create` or any edit for an existing job.
- With `--migrate` and a fake Orca, a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true; a disabled job stays disabled.
- Only the argv in the policy runs (the policy test and `uv run pytest tests/engine/ -v` pass), and the tests for `install_net` that existed before (`test_install_creates_the_job_once_and_is_a_no_op_when_it_exists`, `test_a_deleted_job_is_defined_again_for_the_next_run`, `test_dry_run_creates_nothing_and_a_failed_list_never_creates`, `test_a_disabled_job_is_reported_not_switched_on`) still pass.
- The test list does not include a "two scheduled runs add no second session" test, because the schedule is Orca's and a fake cannot run it; only the argv pin and the `needs-migration` status are tested.

## Phase 6: Coordinator rules and the interface document

## Task 13: Add the restart and ownership rules to the worker contract and its test

Depends on: Task 10, Task 12

In `src/superclaude/core/WORKER-CONTRACT.md`, in `### Run rule` (:97) add bullets that state: after a restart or resume the coordinator is the standing session that `superclaude coordinator-standing decide` reports as `keep`; a coordinator session never starts another coordinator session, another Run or an automatic second session; a session that finds itself among `extras` or not matched to the record reports to the person and does nothing else. State the ownership rule: after `run-current` and `run-use` the coordinator runs `superclaude coordinator-standing owned --repo <RepoName>`, records in its run note the worktrees it adopts, reports the ones not under the Run to the person, and takes over a worktree that already has an agent only with a new agent through the handoff precedent, only with the owner's go per worktree and under the closure clause (:463); say plainly that attaching an existing agent or terminal to a Run without a new agent is an open owner decision and is not done. In the ask-net bullets (:154-159) mention that `install-net` creates the job with `--reuse-session` and that `install-net --migrate`, after the owner's go, replaces an old job that still starts fresh sessions. In `tests/skills/test_worker_contract.py` add `RULE_PHRASES` entries (:25) for the restart rule and the ownership rule so removing a phrase fails the test, and keep every existing test passing: they parametrize over all `RULE_PHRASES` (:1514, :1812), so use the rule wording the other checks accept (for example, use MUST where a sibling rule does). Do not add a path of the form `src/superclaude/...` inside the contract text (the contract is installed to `~/.claude/`).

Covers: REQ-1399002, REQ-1399003

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including new tests that fail when a restart-rule or ownership-rule phrase is removed (a mutation test in the style of `test_rule_check_fails_when_rule_removed`).
- The contract text names `decide`, `keep`, `extras`, `owned`, `run-current` and `run-use`, states that the coordinator never starts a second coordinator or Run, and states that L3 is open.
- `test_contract_names_the_safety_net_job_as_the_installer_defines_it` (`tests/skills/test_worker_contract.py:2010`) still passes.

## Task 14: Write the interface document for the Coder script and the owner check

Depends on: Task 7, Task 8, Task 10

Create `docs/developer-guide/coordinator-standing-interface.md`, the text the coordinator posts on Coder issue 531 (issues 516 and 531 and 552 are sub-issues of issue 1399 and close together). Write it from the shipped verb, not from memory: the call line (arguments of `decide`, with the script calling the verb by its absolute install path because cron has no login PATH), the JSON output with reason codes, the other commands, the exit-code table with the script's reaction (a verb failure logs `FAIL`, sets `fail=1` and launches nothing; a missing verb, empty or invalid JSON or an unknown schema is also a verb failure), the answer-to-action table (on `create` the script re-fetches the terminal list into fresh files, calls `decide` again on them and only if it again answers `create` calls `begin-create` and only if that exits 0 launches, with the second `decide` coming before `begin-create`; a failed launch keeps the marker spent), where the call goes in the script (the branch check at the early return stays upstream with its exit 1; the `other` coordinator check stays upstream of the verb; the call for the missing-worktree launch path comes after the `other` check and before the missing-row block, `begin-create` immediately before `orca worktree create`; the session launch path keeps its comment, `created` shortcut and `other` check and calls the verb in place of the grace and launch block; the script's `case` has a default branch that launches nothing), and the eleven conformance fixtures the Coder test runs with a stub verb. Also state: the deploy order (install the verb on a workspace before the changed script runs, because a missing verb fails closed with no launch and exit 1); that resume is met only by Orca's own restore and that resume by id is a named follow-up (whether Coder 531 closes on the `wait` behaviour or stays open is for the coordinator to settle when it posts); the first-seen risk (an old coordinator tab restored late could be recorded as the standing session on a workspace with no record, with `record` as the correction); the owner check (the owner closes every extra Claude tab of the Coordinator worktree except the standing one, records the standing session with `record`, restarts; done when `decide` answers `keep` with that session, exactly one coordinator terminal is connected and `extras` is empty, no marker was written, and the coordinator rebinds with `run-current` and `run-use` and the `owned` report lists every worktree of the project with those not under the Run named); and the narrowing: the owner's acceptance of owning all worktrees is met at the report, adoption and takeover levels only, and fully only if the open L3 decision allows it or the owner accepts that level.

Covers: REQ-1399003, REQ-1399005

Acceptance criteria:
- `docs/developer-guide/coordinator-standing-interface.md` exists and quotes every argument, answer value, reason code and exit code that the code of Task 7 and Task 8 defines (a reviewer can compare the document with the output of `uv run superclaude coordinator-standing decide --help`).
- The document names Coder 516, 531 and 552 as the sub-issues, says that the edit of `coordinator-ensure` belongs to the Coder coordinator and is not part of this branch, and lists the eleven conformance fixtures with the second-`decide` fixture and the stub answering an unlisted value.
- The document states the owner's 24-hour alert bound, the spent marker after a failed launch, and the open L3 decision, and carries no instruction to stage `.claude/` files.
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

## Coverage slice

| Requirement | Source | Spec line | Status | Matched task |
|---|---|---|---|---|
| REQ-1399001 | parsed | source.md:19 | covered | Task 3,Task 4 |
| REQ-1399002 | parsed | source.md:20 | covered | Task 4,Task 5,Task 6,Task 10,Task 13 |
| REQ-1399003 | parsed | source.md:21 | covered | Task 8,Task 10,Task 13,Task 14 |
| REQ-1399004 | parsed | source.md:22 | covered | Task 1,Task 5,Task 7,Task 11,Task 12 |
| REQ-1399005 | parsed | source.md:23 | covered | Task 14 |
| INF-002 | inferred | source.md:8 | UNMAPPED | - |
| INF-003 | inferred | source.md:9 | UNMAPPED | - |
| INF-004 | inferred | source.md:3 | UNMAPPED | - |
| INF-012 | inferred | source.md:109 | UNMAPPED | - |
| INF-031 | inferred | source.md:203 | UNMAPPED | - |
