# Reviewer 1 brief

## T1 card excerpt

#### Root cause / deviation

| # | Finding | Class | Citation |
|---|---|---|---|
| D1 | Task 17 says the `retire-copy` command "calls `retire_copy` from `decision_store.py`", but no task adds `retire_copy`: Task 15 adds `copy_mirror` only and the word `retire_copy` appears once in the plan. The superseded plan said "add a last `retire_copy(source, coordinator)`"; the rewrite of this task dropped the "add". | Drift (introduced by the regeneration) | plan:244, plan:217 |
| D2 | Task 17 creates `decision_commands.py` and registers `repair` and `retire-copy`, but the module also needs the shared helpers Tasks 18 to 21 use; each later task "adds" to it, which is consistent. No defect found. | Authorized expansion | plan:244, plan:274 |
| D3 | Task 12 produces the single `reason` order and names `mirror_pending` "produced by Task 15", a later task; the token exists as a name only until Task 15. Acceptance of Task 12 cannot test `mirror_pending`. | Authorized expansion | plan:176, plan:217 |

#### Risk surface

- Blast radius: Task 17 edits `scripts/worktree_cleanup.py` (`_apply_removal` at line 4843, used by `retire` and `prune --apply`) and adds the first new `asks` commands; a fault refuses removals. The plan adds a refusal test, a `prune --apply` test, and a run outside the project.
- Task 12 edits `AsksRelayModule.output` (asks/module.py:108 to 148), the one relay path; guarded by decision D-2 and an extended fixture.
- The plan now runs `make test`, `make lint`, `make sync-dev`, `make verify-sync` after seven packages; a failing gate stops the next package.
- UNVERIFIED items the plan marks: Orca notice header text, `AskUserQuestion` result shape, sweep join field, read cap value, engine folder name, transcript `cwd` and `sessionId` fields.
- Held, not delivered: WORKER-CONTRACT.md edits, live checks, release flags, `classified` events.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T20:50:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-989 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-989

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:172-184

````markdown
## Task 12: Hook the ledger steps into the asks engine module

Depends on: Task 11

In `src/superclaude/cli/asks/module.py` change `AsksRelayModule.output` (lines 108 to 148): call `decision_ingest.record_scan` before `relay.send` (line 117), then the forward reader after it, under a time check against the module budget (`SPEC timeout_s=45.0`, line 225, inside the engine tick budget validated at `src/superclaude/cli/engine/registry.py:34`). A failed append never blocks the relay of that ask (design section 5.1, decision D-2): the run is `degraded` with new reason token `ledger_unwritten` and the append is retried on the next tick from the same payload. Add reason tokens next to `REASON_*` at lines 60 to 65 and state one order for the single `reason` slot of `ModuleOutput` (set at lines 128 to 146; M-3): the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout` (use for ledger locks), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` (produced by Task 15) and the token of a stopped forward read; every ledger token present also goes in a `ledger_reasons` list in the module payload so none is hidden. Extend the existing `env` fixture of `tests/asks/test_module_relay.py` (its tests use `root=env.tmp`, which is not a git checkout, and assert the exact reason, lines 71 to 76 and 150 to 239) with a fake git answer for the `worktree list` template and a healthy temporary Coordinator source, so the old reason assertions stay as written (M-7), and add missing-checkout and simultaneous relay-and-ledger failure cases. Do not register a new module (`MODULES` at `src/superclaude/cli/engine/registry.py:13-17` is unchanged). Extend `tests/asks/test_module_relay.py`; run `tests/engine/test_registry_modules.py`, `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_callsite_inventory.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a tick over a fixture scan writes one `asked` per ask before the relay of that ask is sent (check A) and a second tick over the same scan writes nothing new and sends nothing new.
- With the ledger forced to fail (lock held), the relay is still sent for the ask, the module output carries reason `ledger_unwritten`, and the next tick writes the missing `asked` line.
- The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006), and no new engine module, timer or wake is registered (check H).
- The old reason assertions of `tests/asks/test_module_relay.py` pass unchanged on the extended fixture; a run with a relay reason and a ledger token reports the relay reason in `reason` and the ledger token in `ledger_reasons`; with the relay healthy and the ledger forced to fail, `reason` is `ledger_unwritten`.
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:213-225

````markdown
## Task 15: Copy each grown source to its mirror every tick

Depends on: Task 3, Task 12

In `src/superclaude/cli/asks/decision_store.py` add `copy_mirror(source, coordinator)` and call it from `AsksRelayModule.output` after the forward reader (requirements section 6.7 steps 1, 2 and 5, section 6.4). Read the source up to its last LF under the source lock, release it, then take the destination folder's lock and replace the mirror (temporary file plus `os.replace`) only when the current mirror is a byte prefix of the source; no operation holds two locks. A mirror that is not a byte prefix is kept and reported with reason token `mirror_diverged`; when the source holds a newer `repaired` event the old mirror is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written. A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`. Each mirror carries its source's size cap; the Coordinator folder total only warns at 75 percent of `MAX_FOLDER_BYTES` and never refuses a copy. When the Coordinator lookup of Task 3 fails, copy nothing and record the reason token. The copy takes the remaining module time as an argument (the asks module budget `timeout_s=45.0`, `module.py:225`) and starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3); otherwise it skips that source this tick and records `mirror_pending`, and the next tick copies it. The check sits before each source and again before the `os.replace` of the temporary file. Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes with check O fixtures: a grown source reaches its mirror within one tick; a non-prefix mirror is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed and a fresh copy written; a reused worktree name gets a hash-suffixed mirror; the folder total only warns.
- A crash between the temporary file and `os.replace` leaves the old mirror intact and the next tick completes the copy; resolved events (answers) remain in the mirror (the roll-up on the Coordinator branch keeps resolved history).
- `Coordinator.jsonl` is never copied over itself and is read as a registered source.
- A controlled clock that expires before a source copies nothing further and reports `mirror_pending`; one that expires while a source near `MAX_SOURCE_BYTES` is read leaves the old mirror intact and reports `mirror_pending`; the next tick completes the copy.
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:227-238

````markdown
## Task 16: Add the operator repair function

Depends on: Task 3, Task 15

In `src/superclaude/cli/asks/decision_store.py` add `repair(source, *, original_copy_dir)` following requirements section 6.8: preserve the original as a private evidence copy, validate a replacement holding the valid prefix, atomically replace the source under the same lock, replay the original input with its unchanged `event_id`, then append a `repaired` event (written by `repair`) naming the evidence copy and the valid byte count. Never run it automatically. The command wrapper `asks repair` is created and registered in Task 17 together with `decision_commands.py` (M-2); flags beyond the source path and the evidence-copy directory are not fixed by the requirements (design section 13, decision D-1). Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes: a source with a damaged interior line is repaired to its valid prefix, the evidence copy keeps the original bytes, the `repaired` event is last, and the fold afterwards lists the same open ask ids as before the damage.
- A repair never runs on a source that is not damaged and never deletes the evidence copy.
- A mirror that is no longer a byte prefix after a repair is handled by the mirror rules of Task 15.
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:240-253

````markdown
## Task 17: Add the retire copy, the retire refusal, source_retired and the first `asks` commands

Depends on: Task 3, Task 15, Task 16

Read `scripts/worktree_cleanup.py` fully (its internals were not read when this plan was made; anchors found since: `RefusedCommand` at line 134, `Runner.check_allowed` at line 427, `_apply_removal` at line 4843, called by the `prune --apply` path at line 4962 and by `retire` at line 5094; its docstring at line 32 says it runs under `uv run --no-project` and its imports at lines 37 to 56 are standard library only) and `src/superclaude/commands/worktrees.md` (line 15 names the script for retire, line 93 says `/sc:closeout` does not touch worktrees). The script cannot import the package, so the retire copy is a command (M-5). Create `src/superclaude/cli/asks/decision_commands.py` with two Click commands: `retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports: exit 0 when source and mirror are equal, 2 when they differ, 3 on failure; `--annotate` appends one `source_retired` annotation to `Coordinator.jsonl` for each still-open ask of that source, which the view later shows as one counted line, and only the owner's words close them) and `repair <source> <evidence-dir>` (a wrapper over `repair()` of Task 16, M-2; exit 0, 2 or 3 as the other commands). Register both on `asks_group` (`src/superclaude/cli/asks/commands.py:72`), edit both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the group becomes relay, retire-net, net-status, repair, retire-copy) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 133 to 137), and add `tests/asks/test_asks.py` to the acceptance command (M-1). Later tasks add `outstanding`, `answer` and `decided` to this module and edit the same pins. In `scripts/worktree_cleanup.py` add one entry in `Runner.check_allowed` allowing exactly `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy <absolute worktree path> [--annotate]` (find the checkout from `Path(__file__)`, as `default_landed_paths` at line 121 finds its files, so an older installed `superclaude` is never used) and put one hook into `_apply_removal`, before `remove_worktree`: when `<worktree>/.dev/decisions/` holds a `.jsonl` file (checked with the standard library) the script runs `retire-copy`, and a nonzero exit returns `failed` and removes nothing; a worktree with no ledger source is unchanged and calls nothing; `--annotate` runs only after a confirmed removal. `retire --apply` and `prune --apply` both go through `_apply_removal`, so both get the copy and the refusal. Add `tests/worktree_cleanup/test_retire_copy.py`, extend `tests/asks/test_decision_rollup.py`, and keep the script's existing tests passing: `tests/worktree_cleanup/test_runner.py`, `tests/worktree_cleanup/test_automation_definition.py`, `tests/commands/test_worktrees_command.py` and `tests/core/test_how_we_work_worktree_policy.py`. For readers: design section 3 lists four new commands; this plan adds `retire-copy` as the fifth (design section 14.1), which makes eight `asks` command names in all.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/asks/test_asks.py tests/worktree_cleanup tests/commands/test_worktrees_command.py tests/core/test_how_we_work_worktree_policy.py -v` passes: `retire --apply` and `prune --apply` both refuse while source and mirror differ and succeed when they are equal; `source_retired` is written once per still-open ask and only after the removal; a failed removal annotates nothing; retiring a worktree with no ledger source is unchanged.
- A test launches the script by absolute path under `uv run --no-project` from an empty directory outside the checkout and shows that `retire-copy` runs from the script's own checkout and that a missing command or a nonzero exit refuses the removal.
- `superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3; both pins and the user guide table list relay, retire-net, net-status, repair and retire-copy.
- After retire the mirror is still read as complete history and its open asks stay open; `/sc:closeout` code and docs are not changed.
- Package gate (package 4, Tasks 15 to 17): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:270-281

````markdown
## Task 19: Add the outstanding command and register the new subcommands

Depends on: Task 17, Task 18

Add the Click command `outstanding [--if-changed] [--json] [--all] [--with-decide]` to `src/superclaude/cli/asks/decision_commands.py` (created by Task 17) and register it on the existing `asks_group` (`src/superclaude/cli/asks/commands.py:72`; the existing commands `relay_command` line 95, `retire_net_command` line 139, `net_status_command` line 152 and the commands of Task 17 keep their exit codes). Exit codes (requirements section 8.1): `--if-changed` exits 0 only when it prints a changed nonempty list and then stores the fingerprint, prints exactly `outstanding: unchanged <first 8 hex>`, or prints exactly `outstanding: empty <first 8 hex>` for an empty list that became empty or is empty on the first run and stores it; every other outcome exits 3 with one line `outstanding: failed <reason token>` (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); exit 1 is never produced on purpose, and an uncaught exception or signal prints no sentinel. Without `--if-changed` the command prints the current list or `No outstanding decisions.`, never reads or writes the last-shown state, and exits 3 on damage after printing `ledger damaged: <n> unreadable lines in <path>` first. The two pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) get `outstanding` (the list is then relay, retire-net, net-status, repair, retire-copy, outstanding). Extend `tests/asks/test_decision_view.py` and `tests/engine/test_cli.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including both updated command-list tests; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
- Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
- A process killed by a signal prints no sentinel (test with a subprocess).
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:283-296

````markdown
## Task 20: Add the answer command for the owner's chat words

Depends on: Task 6, Task 7, Task 8, Task 10, Task 19

In `src/superclaude/cli/asks/decision_commands.py` add `answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event_id>]` following requirements sections 7.1, 7.5, 7.8, 7.9 and 10.1. The command reads the owner's record from the transcript itself (the answer text is never an argument), refuses a record the machine-marker constant matches (exit 2 `machine_record`), requires a bound code equal to the argument (else exit 2 `pointer_mismatch`) or, when the record names no code, closes the named entry only if it is the only open entry in the whole fold (`match: named_by_cli`, else exit 2 `ambiguous`), checks the saved `payload_hash` (exit 2 `hash_mismatch` and a `flagged hash_mismatch` line), and appends `answered`, `withdrawn` or `corrected` with `by: coordinator:<name>`, `channel: chat`, `evidence_at`, `evidence` and the verbatim answer to the source of the checkout it runs in (`Coordinator.jsonl`). Before it reads the transcript it checks that the transcript is the coordinator's own (M-8): the command runs in the checkout `coordinator_checkout()` returns (Task 3), the transcript is a regular non-symlink `.jsonl` file, the record's `cwd` resolves to that checkout and the record's `sessionId` equals the transcript file name; otherwise it exits 2 `not_coordinator_transcript` and writes nothing (UNVERIFIED: the fields `cwd` and `sessionId` of a live transcript record; read one record under `~/.claude/projects/` before relying on them). The token is not in requirements section 8.1: list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help; the requirements file is not edited. Damage rule (M-6): when ledger damage hides neither the `asked` line of the named entry nor the open set, the answer succeeds; when it hides either, the command exits 3 and appends nothing; the no-code fallback (the only open entry in the whole fold) refuses when damage could hide an open entry. Register `answer` on `asks_group` and add it to both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and to the table in `docs/user-guide/cli-groups.md` (lines 133 to 137). `--channel relay` exits 2 `relay_deferred` and `--channel dashboard` exits 2 `dashboard_not_released` while the flag constant is False; worker-session free text is never accepted here. Exit 0 applied or duplicate, 2 refused (tokens of requirements section 8.1 including `unmatched`, `context_request`, `event_conflict`, `oversized`), 3 failure. Extend `tests/asks/test_decision_authority.py` and `tests/asks/test_decision_matching.py`, and add the `answer` command's closing site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py tests/asks/test_asks.py -v` passes with checks B, G, K and L: one closure per answered ask with the exact answer bytes, evidence location and channel in separate resolved history, identical results after a restart; a withdrawal is recorded as `withdrawn` and never counted as an answer; a chat record naming no code while two entries are open exits 2 `ambiguous` and writes nothing.
- An owner answer typed in the coordinator's chat closes exactly the matched entry; the relay and dashboard channels exit 2 and write nothing; an answer typed in a worker session is not accepted by this command and is not a closing path (the closers and the matching of worker-session answers are fixed in version 1 as documented).
- The command writes only the one line and the ledger answer path never sends or edits anything else (no Orca call, no git call).
- A paired fixture holds identical valid answer text, bound code and question hash in a coordinator transcript (applied) and in a worker transcript (exit 2 `not_coordinator_transcript`, nothing written).
- An answer succeeds when unrelated lines of the ledger are damaged; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback refuses when damage could hide an open entry.
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:326-356

````markdown
## 14. Revision 1: blocking findings of the reflect review

This section was added after `/sc:reflect --mode pre` reviewed the first plan built from this design (report: `.dev/reflect/pre-designSpec-20261217205647/REPORT.md`, merged findings: `.dev/reflect/pre-designSpec-20261217205647/adversarial/merged-output.md`; superseded package `TASK-WF-designSpec-20261217-204916`). Where this section and sections 1 to 13 disagree, this section wins. Every plan task that follows from it carries the finding id in its text.

### 14.1 Blocking findings the new plan must fix

- M-1, command registration order. Registration of the new `asks` commands is split across the tasks that create them. The task that creates `decision_commands.py` registers only the commands it creates; later tasks register `answer` and `decided`. The command-list pins `tests/asks/test_asks.py` lines 747 to 748 (`test_the_asks_group_has_the_relay_retire_and_status_commands_only`) and lines 751 to 760 (`test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names`), and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (the table at lines 133 to 137), are edited in the same task as each registration, and each registering task adds `tests/asks/test_asks.py` to its acceptance command. The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, decided.
- M-2, the `asks repair` command. Section 3 names `repair` as a Click command; the first plan only built the `repair()` function. A task creates the `repair` Click command over the function (source path plus evidence-copy directory, open item D-1) and its acceptance check runs `superclaude asks repair <source> <dir>` and checks exit 0, 2 and 3.
- M-3, time budget of the mirror copy (section 10, `mirror_pending`). The mirror copy checks the remaining module time before each source and copies a source only when at least a stated reserve is left (the NFR-006 figure of 5 seconds is the floor); otherwise it records the reason `mirror_pending`. The asks module states one order for its single `reason` slot: the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` and the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload so none is hidden. Tests use a controlled clock that expires before a source and one that expires during a source near the size cap.
- M-4, synchronization gate. `make verify-sync` fails in a fresh checkout because `.claude/output-styles` does not exist until `make sync-dev` writes it. Everywhere the plan or a gate runs `make verify-sync` it runs `make sync-dev` first. The scope rule reads: never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the gitignored copies.
- M-5, retire hook. `scripts/worktree_cleanup.py` uses the standard library only and runs under `uv run --no-project` (script line 32, imports at lines 37 to 56), so it cannot import `decision_store`. The retire copy is a new subcommand `superclaude asks retire-copy <worktree> [--annotate]` that keeps the lock and mirror-naming rules in the one package writer. The script reaches it through one new entry in `Runner.check_allowed` (script lines 427 to 454) and runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, so an older installed `superclaude` is never used. The hook goes once into `_apply_removal` (script line 4843), before `remove_worktree`, so `retire --apply` and `prune --apply` (the callers at script lines 4962 and 5094) both get the copy and the refusal; a nonzero exit refuses the removal. `--annotate` (the `source_retired` events) runs only after a confirmed removal. The task that adds the hook runs after the task that creates `decision_commands.py`. Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directory outside the checkout, a `prune --apply` test and a failed-removal test. Sections 3 and 4 gain one note: the new `asks` subcommands are five (`outstanding`, `answer`, `decided`, `repair`, `retire-copy`), eight command names in all.
- M-6, answer under unrelated damage (section 10, requirements 8.1). `asks answer` succeeds when the damage in the ledger is elsewhere; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback (the only open entry in the whole fold) refuses when damage could hide an open entry.
- M-7, test isolation (section 11). A shared constraint: tests use temporary worktree roots, temporary private state directories and synthetic approval records, and fixtures assert that every writable root is temporary. The task that hooks the ledger into `asks/module.py` extends the existing module fixture in `tests/asks/test_module_relay.py` with a fake git answer and a healthy temporary Coordinator source, so the old reason assertions stay as written.
- M-8, owner transcript check (requirements section 7.1, the `chat` row). `asks answer` exits 2 with the new token `not_coordinator_transcript` unless the command runs in the checkout that `coordinator_checkout()` returns, the transcript is a regular non-symlink `.jsonl` file whose record `cwd` resolves to that checkout, and the record's `sessionId` equals the transcript file name. Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinator transcript (applied) and a worker transcript (exit 2, nothing written). The new token is listed in `docs/reference/decision-ledger.md` and in the command help; the requirements file is not edited.

### 14.2 Findings that counted toward the route; the new plan must not repeat them

- M-9 (Medium): the git allowlist task named two engine pin tests; it must name `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_inventory.py` (line 38) and `tests/engine/test_registry_modules.py` (lines 56 to 59), and state the template form `("-C", "<root>", "worktree", "list", "--porcelain")` in a new Policy, leaving `ASK_ROOT_GIT` alone.
- M-10 (Medium): the plan stated the regression gate only for the whole change; section 11 requires it for every package and the last one, so the plan names package boundaries and gates each.
- M-11 (Medium): the scope rule allowed edits only under four folders while one task writes `./artifacts/worker-contract-patch.md` in the package; the scope rule allows that one file.

### 14.3 Notes to apply as well

- Add the Depends-on lines for readers: Task 8 for the tasks that extend its allowed-site list, the mirror task for the repair task, the ingest tasks for the relay-code task, the mirror and answer tasks for the consumers task.
- The watcher-mute task depends on the outstanding-command task.
- The dashboard adapter task reads `src/superclaude/cli/observe/questions.py` and `src/superclaude/cli/observe/adapter.py` first.
- The Policy objects in `policy.py` run from line 22 to line 70.
- The style-test task adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 to 47) and changes the count assertions.
- The append task enters `private_umask` before `locked(...)`, because `locked` creates the lock folder under the process umask.
- Executor facts (`~/.claude/skills/sc-implement-protocol/SKILL.md`, lines 89, 97, 115): tasks run in document order and Depends-on lines are not used for ordering, so every dependency must point to a task earlier in the file.

````

## Coverage slice

Coverage rows for the six parsed requirements (the rows this reviewer checks for deviation classification).

| Requirement | Source | Matched tasks | Method | Ratio | Citation |
|---|---|---|---|---|---|
| REQ-989001 | parsed | 1, 2, 3, 4, 9, 11, 12, 15, 16, 17, 18 | exact |  |  |
| REQ-989006 | parsed | 6, 7, 14, 20, 26 | exact |  |  |
| REQ-989002 | parsed | 1, 2, 9, 11, 12, 13 | exact |  |  |
| REQ-989003 | parsed | 6, 7, 10, 11, 14, 15, 20, 26 | exact |  |  |
| REQ-989004 | parsed | 6, 7, 8, 10, 20, 21 | exact |  |  |
| REQ-989005 | parsed | 18, 19, 22, 23, 25 | exact |  |  |
