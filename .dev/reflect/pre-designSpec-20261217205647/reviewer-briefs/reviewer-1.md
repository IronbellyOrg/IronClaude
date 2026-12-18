# Reviewer 1 brief

## T1 card excerpt

#### Root cause / deviation

| # | Finding | Class | Citation |
|---|---|---|---|
| D1 | Task 19 registers "the commands of Tasks 17, 20 and 21" but depends only on Task 18, and Tasks 20 and 21 depend on Task 19. A forward reference: when Task 19 runs, `answer` and `decided` do not exist. Task 17 says its `asks repair` wrapper "is registered in Task 19", yet Task 19 does not depend on Task 17. | Necessary deviation to fix (ordering) | plan:237, plan:265, plan:276, plan:289 |
| D2 | The pinned test `test_the_asks_group_has_the_relay_retire_and_status_commands_only` (tests/asks/test_asks.py:747) is updated in Task 19 only. If Tasks 20 and 21 add their own command, the list changes three times. | Drift risk | plan:265 |
| D3 | Task 15 omits the time check and the `mirror_pending` token that design section 12 requires. | Drift | plan:211, source.md:215 |
| D4 | Task 8 builds the static "allowed site" test before `decision_ingest.py` and `decision_commands.py` exist, so the list starts empty and two later tasks add to it. The plan says so openly. | Authorized expansion | plan:118 |

#### Risk surface

- Blast radius: Task 12 edits `AsksRelayModule.output` (asks/module.py:108 to 148), the one relay path for every ask. A fault there delays or drops an owner notice. The plan guards it with decision D-2 (a failed append never blocks the relay) and a test (plan:176 to 179).
- Task 13 changes `store.observe` (one production caller, relay.py:391) and many tests call it directly. Plan names the existing tests that must keep passing.
- Task 5 renames two sweep detector names (`detect_asks` reaches 36 symbols); aliases keep behavior.
- UNVERIFIED items the plan marks itself: the Orca notice header text (Task 6), the `AskUserQuestion` result shape (Task 10), the sweep join field (Task 9), the read cap value (Task 11), the engine folder name (Task 11). Each has a "read first" instruction.
- Held, not delivered: WORKER-CONTRACT.md edits, live checks of requirements section 14.4, release flags (all stay False). The plan states this and prepares a patch artifact only (Task 25).
- No regression candidates (UC-1: no completed work).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T20:41:19Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-989 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-989

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:207-218

````markdown
## Task 15: Copy each grown source to its mirror every tick

Depends on: Task 3, Task 12

In `src/superclaude/cli/asks/decision_store.py` add `copy_mirror(source, coordinator)` and call it from `AsksRelayModule.output` after the forward reader (requirements section 6.7 steps 1, 2 and 5, section 6.4). Read the source up to its last LF under the source lock, release it, then take the destination folder's lock and replace the mirror (temporary file plus `os.replace`) only when the current mirror is a byte prefix of the source; no operation holds two locks. A mirror that is not a byte prefix is kept and reported with reason token `mirror_diverged`; when the source holds a newer `repaired` event the old mirror is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written. A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`. Each mirror carries its source's size cap; the Coordinator folder total only warns at 75 percent of `MAX_FOLDER_BYTES` and never refuses a copy. When the Coordinator lookup of Task 3 fails, copy nothing and record the reason token. Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes with check O fixtures: a grown source reaches its mirror within one tick; a non-prefix mirror is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed and a fresh copy written; a reused worktree name gets a hash-suffixed mirror; the folder total only warns.
- A crash between the temporary file and `os.replace` leaves the old mirror intact and the next tick completes the copy; resolved events (answers) remain in the mirror (the roll-up on the Coordinator branch keeps resolved history).
- `Coordinator.jsonl` is never copied over itself and is read as a registered source.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:233-244

````markdown
## Task 17: Add the operator repair command

Depends on: Task 3

In `src/superclaude/cli/asks/decision_store.py` add `repair(source, *, original_copy_dir)` following requirements section 6.8: preserve the original as a private evidence copy, validate a replacement holding the valid prefix, atomically replace the source under the same lock, replay the original input with its unchanged `event_id`, then append a `repaired` event (written by `repair`) naming the evidence copy and the valid byte count. Never run it automatically. The command wrapper `asks repair` is registered in Task 19; flags beyond the source path and the evidence-copy directory are not fixed by the requirements (design section 13, decision D-1). Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes: a source with a damaged interior line is repaired to its valid prefix, the evidence copy keeps the original bytes, the `repaired` event is last, and the fold afterwards lists the same open ask ids as before the damage.
- A repair never runs on a source that is not damaged and never deletes the evidence copy.
- A mirror that is no longer a byte prefix after a repair is handled by the mirror rules of Task 15.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:261-272

````markdown
## Task 19: Add the outstanding command and register the new subcommands

Depends on: Task 18

Create `src/superclaude/cli/asks/decision_commands.py` with the Click command `outstanding [--if-changed] [--json] [--all] [--with-decide]` and register it, plus the commands of Tasks 17, 20 and 21, on the existing `asks_group` (`src/superclaude/cli/asks/commands.py:72`; existing commands `relay_command` line 95, `retire_net_command` line 139, `net_status_command` line 152 keep their exit codes). Exit codes (requirements section 8.1): `--if-changed` exits 0 only when it prints a changed nonempty list and then stores the fingerprint, prints exactly `outstanding: unchanged <first 8 hex>`, or prints exactly `outstanding: empty <first 8 hex>` for an empty list that became empty or is empty on the first run and stores it; every other outcome exits 3 with one line `outstanding: failed <reason token>` (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); exit 1 is never produced on purpose, and an uncaught exception or signal prints no sentinel. Without `--if-changed` the command prints the current list or `No outstanding decisions.`, never reads or writes the last-shown state, and exits 3 on damage after printing `ledger damaged: <n> unreadable lines in <path>` first. The existing test `test_the_asks_group_has_the_relay_retire_and_status_commands_only` at `tests/asks/test_asks.py:747` pins the command list and must be updated to the new list. Extend `tests/asks/test_decision_view.py` and `tests/engine/test_cli.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including the updated command-list test; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
- Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
- A process killed by a signal prints no sentinel (test with a subprocess).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:274-285

````markdown
## Task 20: Add the answer command for the owner's chat words

Depends on: Task 19, Task 6, Task 7

In `src/superclaude/cli/asks/decision_commands.py` add `answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event_id>]` following requirements sections 7.1, 7.5, 7.8, 7.9 and 10.1. The command reads the owner's record from the transcript itself (the answer text is never an argument), refuses a record the machine-marker constant matches (exit 2 `machine_record`), requires a bound code equal to the argument (else exit 2 `pointer_mismatch`) or, when the record names no code, closes the named entry only if it is the only open entry in the whole fold (`match: named_by_cli`, else exit 2 `ambiguous`), checks the saved `payload_hash` (exit 2 `hash_mismatch` and a `flagged hash_mismatch` line), and appends `answered`, `withdrawn` or `corrected` with `by: coordinator:<name>`, `channel: chat`, `evidence_at`, `evidence` and the verbatim answer to the source of the checkout it runs in (`Coordinator.jsonl`). `--channel relay` exits 2 `relay_deferred` and `--channel dashboard` exits 2 `dashboard_not_released` while the flag constant is False; worker-session free text is never accepted here. Exit 0 applied or duplicate, 2 refused (tokens of requirements section 8.1 including `unmatched`, `context_request`, `event_conflict`, `oversized`), 3 failure. Extend `tests/asks/test_decision_authority.py` and `tests/asks/test_decision_matching.py`, and add the `answer` command's closing site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py -v` passes with checks B, G, K and L: one closure per answered ask with the exact answer bytes, evidence location and channel in separate resolved history, identical results after a restart; a withdrawal is recorded as `withdrawn` and never counted as an answer; a chat record naming no code while two entries are open exits 2 `ambiguous` and writes nothing.
- An owner answer typed in the coordinator's chat closes exactly the matched entry; the relay and dashboard channels exit 2 and write nothing; an answer typed in a worker session is not accepted by this command and is not a closing path (the closers and the matching of worker-session answers are fixed in version 1 as documented).
- The command writes only the one line and the ledger answer path never sends or edits anything else (no Orca call, no git call).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:287-298

````markdown
## Task 21: Add the decided command and the Decide consumer tests

Depends on: Task 19

In `src/superclaude/cli/asks/decision_commands.py` add `decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` appending one idempotent `decided` annotation (event id `decided:<ask_id>:<pipeline>:<config>:<attempt>`; missing values are null, never zero; exit 0, 2 for `event_conflict` or `oversized`, 3). A `decided` event never closes an ask and never enters the fingerprint; results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given. Create `tests/asks/test_decision_consumers.py`: two Decide pipelines on one ask, a failure and a late result after the human answered, independent human time to answer, byte-identical mirrors, and Decide results hidden without `--with-decide`. The `decide-request/1`, `decide-card/1` and `decide-result/1` formats exist only in the issue 917 worktree, so make no compatibility claim beyond stable question identity, content hash and the versioned `decided` fields.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_consumers.py -v` passes: a Decide recommendation is recorded beside the human answer and never in its place, a late `decided` result never reopens or settles an entry, and the human's time to answer is computable from one record without the Decide data.
- A repeated `decided` call with the same attempt adds zero lines; one with a changed body is refused with `event_conflict`.
- `asks outstanding --json --all` returns the resolved history and the `decided` list for the scoring reader, and `asks outstanding` alone never shows them.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96-96

````markdown
| `asks/decision_commands.py` | Click subcommands `outstanding`, `answer`, `decided`, `repair` registered on the existing `asks` group | `decision_view`, `decision_store`, `decision_match` | `asks/commands.py` (registration only) |
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:145-145

````markdown
- `superclaude asks repair`: the operator repair of requirements 6.8; its flags are not fixed by the requirements, so this design fixes only that it takes the source path and a directory for the evidence copy, and writes the `repaired` event last (open item D-1, section 13).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215-215

````markdown
The asks module runs under `timeout_s=45.0` (`asks/module.py:225`, read), inside the engine's 240-second tick (`engine/registry.py:19` `TICK_BUDGET_S`, def row; `validate` at `:34`). The ledger work is bounded by NFR-006 (5 seconds for 2,000 entries). The forward reader and the mirror copy check the remaining time before each transcript and each source and stop with `cursor_behind` or a `mirror_pending` reason rather than exceed it; the relay has already run by then.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:224-224

````markdown
| `src/superclaude/cli/asks/commands.py` | `asks_group` `:72`, `relay_command` `:95`, `retire_net_command` `:139`, `net_status_command` `:152` (def rows) | register `outstanding`, `answer`, `decided`, `repair` from `decision_commands.py`; leave the existing commands and their exit codes untouched | FR-011, FR-019 |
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
