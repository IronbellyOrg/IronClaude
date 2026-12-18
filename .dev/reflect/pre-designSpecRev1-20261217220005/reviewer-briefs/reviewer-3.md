# Reviewer 3 brief

## T1 card excerpt

#### Structural / tech debt

- 26 tasks, 7 phases; Tasks 16 and 17 swapped from the first plan so the module that holds the first commands comes before Task 19. All Depends-on lines point to lower numbers.
- Test files shared by several tasks (`test_decision_store.py`, `test_decision_cursor.py`, `test_decision_rollup.py`, `test_asks.py`) are named in each task.
- Touches code (src/superclaude/cli, scripts), tests, docs and the output style under src/superclaude/output-styles: three domains.

#### Recommendations

1. Task 17: say that it adds `retire_copy(source, coordinator)` to `src/superclaude/cli/asks/decision_store.py` (plan line 244), with one acceptance line for its exit values.
2. Task 12: either drop `mirror_pending` from its token list or say its test lives in Task 15 (plan line 176).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T20:50:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-989 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-989

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:12-25

````markdown
# Build the outstanding-decision ledger (issue 989)

Source: ./source.md
Goal: The owner's unresolved questions persist on disk in append-only JSONL files (one per worktree plus a Coordinator roll-up), the owner's verbatim answers and where they were given are recorded in separate resolved history, only the owner's own answer closes an entry, and a coordinator command prints only the outstanding decisions when the list changed, with one shared read model for the coordinator view, the dashboard and the Decide scoring table.

## Constraints

- Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.

````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:53-64

````markdown
## Task 3: Add the streaming reader and the registered-source and Coordinator lookups

Depends on: Task 2

In `src/superclaude/cli/asks/decision_store.py` add `read_source(path) -> ReadResult(events, problems, bytes_read)` (requirements section 6.5: stream lines, a bad line becomes a problem, a problem covered by a `torn_tail` flag at the same offset or inside a `repaired` range is acknowledged, never an empty result because of a problem), `registered_sources(git_runner)` and `coordinator_checkout(git_runner)` (requirements sections 6.1 and 6.2: sources come from `git worktree list`, never from keys in `asks.json`; the Coordinator checkout is the one registered checkout on branch `Coordinator` with the same canonical origin identity as `origin_repo_name` in `src/superclaude/cli/asks/relay.py:209`; zero or two matches return `coordinator_checkout_missing` or `coordinator_checkout_ambiguous`). Git reads need a new fixed read-only template: read `src/superclaude/cli/asks/policy.py` (Policy objects at lines 22 to 70, `checked_runner` at line 75), add the template `("-C", "<root>", "worktree", "list", "--porcelain")` with the `<root>` pattern `/[^\x00]*` as a new Policy (a tick runs in `/`, so the checkout is named with `-C`, `policy.py:24-26`; leave `ASK_ROOT_GIT` alone, a test keeps it equal to the watcher's template), include it in the `ASK_GIT` composition at `src/superclaude/cli/asks/module.py:216-218`, and update the engine pin tests (M-9): `tests/engine/test_callsite_static.py` (lines 101 to 111 pin the git literals of `asks/*.py` to two calls, so add the third with its reason), `tests/engine/test_callsite_inventory.py` (line 38 reads `ASK_READ_GIT`), `tests/engine/test_registry_modules.py` (lines 56 to 59 pin the git allowlist to `ASK_READ_GIT` plus `ASK_ROOT_GIT`), `tests/engine/test_allowlist_asks.py` and, if it pins the template list, `tests/engine/test_allowlist_isolation.py`. The git allowlist grows by exactly one read-only template. Create `tests/asks/test_decision_rollup.py` with the lookup and reader tests.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/engine/test_allowlist_asks.py tests/engine/test_allowlist_isolation.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py tests/engine/test_registry_modules.py -v` passes: lookup with zero, one and two Coordinator checkouts, a branch mismatch and a wrong project each give the documented result; a malformed terminated line is a problem that makes the reader report damage, not an empty list.
- A source whose file was never created reads as an empty ledger; a source whose mirror exists but whose file is gone is reported as missing evidence, never as empty.
- The git allowlist contains exactly one new template, in the `-C <root>` form, and no wildcard; `uv run pytest tests/engine -q` still passes, including `tests/engine/test_registry_modules.py` (no new engine module).
````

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

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:298-310

````markdown
## Task 21: Add the decided command and the Decide consumer tests

Depends on: Task 15, Task 19, Task 20

In `src/superclaude/cli/asks/decision_commands.py` add `decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` registered on `asks_group` with both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the final list is relay, retire-net, net-status, repair, retire-copy, outstanding, answer, decided) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) updated, appending one idempotent `decided` annotation (event id `decided:<ask_id>:<pipeline>:<config>:<attempt>`; missing values are null, never zero; exit 0, 2 for `event_conflict` or `oversized`, 3). A `decided` event never closes an ask and never enters the fingerprint; results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given. Create `tests/asks/test_decision_consumers.py`: two Decide pipelines on one ask, a failure and a late result after the human answered, independent human time to answer, byte-identical mirrors, and Decide results hidden without `--with-decide`. The `decide-request/1`, `decide-card/1` and `decide-result/1` formats exist only in the issue 917 worktree, so make no compatibility claim beyond stable question identity, content hash and the versioned `decided` fields.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_consumers.py tests/asks/test_asks.py -v` passes: a Decide recommendation is recorded beside the human answer and never in its place, a late `decided` result never reopens or settles an entry, and the human's time to answer is computable from one record without the Decide data.
- A repeated `decided` call with the same attempt adds zero lines; one with a changed body is refused with `event_conflict`.
- `asks outstanding --json --all` returns the resolved history and the `decided` list for the scoring reader, and `asks outstanding` alone never shows them.
- Package gate (package 5, Tasks 18 to 21): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
````

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:268-284

````markdown
## 11. Implementation work packages

Regression gate for every package and the last one: `make test`, `make lint`, `make verify-sync` (the commands `CLAUDE.md` names). Tests use temporary worktrees and private state directories and never real owner approvals.

| WP | Content | Depends on | Tests (new or extended) | Proves |
|---|---|---|---|---|
| WP1 | `decision_record.py`; `decision_store.py` append, read, limits, torn tail, modes, symlink refusal; `docs/reference/decision-ledger.md` with the example records | none | `test_decision_store.py`, `test_decision_append.py`, `test_decision_limits.py`, `test_spec_examples.py` | FR-003, NFR-001 to NFR-005, NFR-007; checks E |
| WP2 | `decision_fold.py`; `decision_match.py`; promote the two lists in `sweep/asks.py` | WP1 | `test_decision_matching.py`, `test_decision_authority.py`; extend `tests/sweep/test_asks.py` | FR-005 to FR-009, FR-020 to FR-024; checks B, C, K, L, M, N; the property test of requirements 14.2 |
| WP3 | `decision_ingest.py` (`record_scan`, selection path, forward reader and cursor); hook in `asks/module.py`; `asks.json` quarantine in `store.py`; relay code line in `relay.py` | WP2 | `test_decision_cursor.py`; extend `tests/asks/test_asks.py`, `test_module_relay.py`, `tests/engine/test_allowlist_asks.py` | FR-001 to FR-004, FR-022, FR-029, NFR-006; checks A, J, H |
| WP4 | registered-source discovery and Coordinator lookup (git allowlist entry), mirror copy, retire copy and refusal in `worktree_cleanup.py`, repair, `source_retired` | WP1 | `test_decision_rollup.py` | FR-010, FR-018, FR-025, NFR-009; checks I, O |
| WP5 | `decision_view.py`; `decision_commands.py`; registration in `commands.py`; last-shown state | WP2 | `test_decision_view.py`; extend `tests/engine/test_cli.py` | FR-011 to FR-014, FR-019, FR-026; check D |
| WP6 | `pragmatic.md` edits and pins; `coord_watch` decision-kind mute; `sweep-engine.md` table; `make sync-dev`, `make verify-sync` | WP5 | extend `tests/commands/test_sweep_command.py`, `tests/coord_watch/test_changes.py` | FR-017, FR-027; check P |
| WP7 | `observe/decision_adapter.py`; Decide reader fixtures | WP5 | `tests/observe/test_decision_adapter.py`, `test_decision_consumers.py` | FR-014, FR-016; check G (gated refusal only) |
| HELD | `WORKER-CONTRACT.md` edits (FR-028); the live checks of requirements 14.4; the flags `DASHBOARD_ANSWERS_RELEASED` and `WORKER_SESSION_CLOSURE_RELEASED` stay False | the owner's go | none | not delivered by this work |

Order: WP1, WP2, then WP3, WP4 and WP5 in any order (each touches different files; WP3 and WP4 both touch `asks/module.py`, so they run one after the other), then WP6 and WP7. Work packages that touch `asks/module.py` or `asks/commands.py` must not run in parallel.

````

## Coverage slice

Parsed rows with their task ids (the shared-structure view).

Totals: parsed 6 of 6 matched; inferred valid 131 (raw 131, dropped 0), matched 101; coverage_pct 1.0, coverage_pct_union 0.781, S_dev_density 0.219, coverage_degraded parsed-sparse, tasks 26.

| Requirement | Source | Matched tasks | Method | Ratio | Citation |
|---|---|---|---|---|---|
| REQ-989001 | parsed | 1, 2, 3, 4, 9, 11, 12, 15, 16, 17, 18 | exact |  |  |
| REQ-989006 | parsed | 6, 7, 14, 20, 26 | exact |  |  |
| REQ-989002 | parsed | 1, 2, 9, 11, 12, 13 | exact |  |  |
| REQ-989003 | parsed | 6, 7, 10, 11, 14, 15, 20, 26 | exact |  |  |
| REQ-989004 | parsed | 6, 7, 8, 10, 20, 21 | exact |  |  |
| REQ-989005 | parsed | 18, 19, 22, 23, 25 | exact |  |  |
