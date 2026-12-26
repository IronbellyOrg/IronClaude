# Source snapshot (inline prompt with its two expanded file references)

Origin: inline prompt given to /sc:workflow on 2026-12-25, flags --depth standard --handoff none.

## Prompt

Sub-issue 1811 of issue 1765: swarm run background (--detached) runs keep every option and find relative paths. Build exactly what @.dev/issues/1765/sub-issues/02-background-runs-keep-options.md delivers (its four numbered deliverables, acceptance checks and failing-first tests); design detail: part A.2 rows D2 and part B section D2 of @.dev/issues/1765/design-spec.md ; files: src/superclaude/cli/swarm/commands.py and tests/swarm (test_tmux_detached.py, test_auto_inject_guard.py, test_swarm_run_inputs.py). Practice and mock transports only, tmux launch patched, no model call. Gate: uv run pytest tests/swarm and make lint before the single commit. No other deliverable.

## Reference 1, in full: .dev/issues/1765/sub-issues/02-background-runs-keep-options.md

# Swarm run: background runs keep every option and find relative paths

Parent: issue 1765 (swarm command line faults). Findings: C-0386, C-0387. Size: at most 2.5 hours (a ceiling from the parent's effort table, not measured). Grade: high.

## In plain words

Background: `superclaude swarm run --detached` starts the job in the background (in a tmux session) and returns at once. Today the code path for background runs has its own shorter copy of the option handling. It keeps only three options, so `--reviewers 4`, `--target-line-cap`, `--timeout-sec`, `--label` and `--auto-inject-guard` are silently dropped. The background job also starts in the output folder, so a target or prompt folder given as a relative path is not found.

What each answer does: No answer needed. This is a work item.

Risks: `--detached --reviewers 9` (too many) is now refused before launch; today it is accepted and ignored. The job record of a background run now holds the absolute target path.

## What it delivers

`--detached` gives a background job with the same settings as a normal run.

1. In `run_cmd` (`src/superclaude/cli/swarm/commands.py`), the `if detached:` branch (lines 1760-1778) moves below the last option block (lines 1861-1865), and its own copies of the option handling are deleted. All options then travel in the staged job file. This is a pure move first: run the swarm tests after the move and before any behaviour change.
2. `--auto-inject-guard` is passed to the background job as a flag, placed before the job file path, because the job file has no field for it.
3. In the background branch, a relative `target.path` and `custom_prompt_dir` are turned into absolute paths before the job file is written. The background job still starts in the output folder.
4. Before launching, the parent checks the staged job with the same checks the background job would run, and writes nothing. A job that would be refused is refused by the parent.

Full design: `.dev/issues/1765/design-spec.md`, part A.2 rows D2 and part B section D2.

## Acceptance checks

- `swarm run --lens bare-review --detached --reviewers 4 ...` gives a background job with 4 reviewers (parent criterion REQ-1765005).
- `--reviewers 9 --detached` is refused by the parent with exit 2, and nothing is launched.
- A staged job that the checks refuse is refused by the parent; nothing is launched and nothing is written.
- A background run started with a relative target succeeds, and its job record holds the absolute target path.
- A normal run with the same options produces the same job as before the move.

## Failing-first tests

Tests live in `tests/swarm/`. The tmux launch is patched; the staged job is replayed with the stub transport from the recorded folder. No tmux session and no model call.

| Test file | What it asserts |
|---|---|
| `test_tmux_detached.py` | With `--reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`, the staged job file holds all four values and the job record has `workers_requested == 4` (today 3). Options not given keep the job file's values. |
| `test_tmux_detached.py` | A relative `--target`, also with spaces in the path, ends with a success result; absolute paths are unchanged. |
| `test_tmux_detached.py` | `--reviewers 9`: exit 2, launch function not called. A staged job the checks refuse: not launched, no file written. The staged file holds no secret value. |
| `test_auto_inject_guard.py` | A background run with a relative `custom_prompt_dir` whose `system.txt` lacks the guard sentence succeeds with `--auto-inject-guard`; the child command holds the flag. |
| `test_swarm_run_inputs.py` | Every option of `run_cmd` is in exactly one of three written sets: carried in the job file, passed as a child flag, or used by the parent only. A new option fails this test until it is classified. |

Existing tests in `test_tmux_detached.py` that pin the positions of the output argument and of the last argument must keep passing.

## Gate

`uv run pytest tests/swarm` and `make lint` pass before the single commit.

## Document lines to correct

None: the documents already promise this behaviour.

## What it needs first

Deliverable 01 merged, for merge order only (both edit `commands.py`).

## Parallel work

It may run beside deliverable 06 only. It shares `commands.py` with 01, 03, 04 and 05.

## Reference 2, excerpts: .dev/issues/1765/design-spec.md

### Part A.2, the three rows for D2 (lines 46-47 and 53-55)

| Deliverable | Interface | Kind | Contract |
|---|---|---|---|
| D2 | Position of the `if detached:` branch in `run_cmd` (`commands.py:1760-1778`) | move | Below the last option block; its own copies of the overrides are deleted. |
| D2 | Child argument list (`commands.py:1348-1357`) | changed | Gains `--auto-inject-guard` when given, before the job file path. |
| D2 | Parent-side validation of the staged job | new call | Schema check and first checks, writing nothing, before `launch_detached`. |

### Part B section 2, rules that hold for every deliverable (lines 109-118)

## 2. Rules that hold for every deliverable

- **R1. Failing first.** Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows that output and the passing output.
- **R2. No paid call.** Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy.
- **R3. Gate.** `uv run pytest tests/swarm` and `make lint` pass before the single commit. `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. `make sync-dev` and `make verify-sync` run only when a skill file changed; stage only the `src/` side.
- **R4. Existing tests.** A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. Each deliverable lists the ones found under "Tests that pin the old behaviour".
- **R5. Old job records.** A manifest that lacks a new field still resumes. New fields are optional and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites the manifest.
- **R6. Documents.** This is decided. The coordinator answered Yes on 2026-12-25 (Orca message msg_e3cdd03de8f6): "Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm." Each deliverable has a "Document lines" entry. The implementer checks each line before editing, because the lists come from reading.
- **R7. Files.** No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded.
- **R8. Moves first.** Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests/swarm` after the move and before the behaviour change. Both land in the one commit.

### Part B section D2 (lines 175-219)

### D2. Background runs behave like normal runs (C-0386, C-0387)

<!-- Source: Base (variant-A), modified by P-20, P-21, P-22, P-23 -->

**Delivers.** `--detached` keeps every option, and relative target and prompt paths work.

**Design decision.**

1. Move the `if detached:` branch (`commands.py:1760-1778`) below the last option block (`:1861-1865`), and delete the branch's own copies of the overrides. The option blocks (target, output, transport, reviewers, line cap, timeout, label) then run before the branch. The child reads a complete job file.
2. Pass `--auto-inject-guard` to the child as a flag. It cannot be written into the job file, because the job schema refuses unknown fields. Insert it before the job file path, because `test_tmux_detached.py` pins the position of the output argument and the path as the last argument.
3. In the background branch only, turn a non-empty relative `target.path` and `custom_prompt_dir` into absolute paths, based on the caller's folder, before the job file is written. The recorded target path of a background run is therefore the absolute path. The pull request says so.
4. Keep starting the child in the output folder. Starting it in the caller's folder would look simpler, but the child runs as `python -m`, which puts its start folder first on Python's import path. A file named `click.py` in the reviewed project would then be imported and run.
5. Before launching, the parent validates the staged job with the schema check and the first checks, and writes nothing. A job that the child would refuse is refused by the parent. The early checks of D4 join this call when D4 lands.

**Why.** Writing options into the job file reuses the code that normal runs already use. Passing every option as a flag would be a second list to maintain. Moving the branch is simpler than a new function, because it is mostly a deletion.

**Acceptance checks.**

- `swarm run --lens bare-review --detached --reviewers 4 ...` gives a child job with 4 reviewers.
- `--reviewers 9 --detached` is refused by the parent with exit 2, and nothing is launched.
- A staged job that the first checks refuse is refused by the parent. Nothing is launched and nothing is written.
- The manifest of a background run started with a relative target holds the absolute target path.
- A normal run with the same options produces the same job as before the move.

**Failing-first tests** (launch patched as in the existing `test_detached_parent_defers_completion_to_actual_child`; the staged job is then replayed with the stub transport from the child's recorded folder).

| Test file | Asserts |
|---|---|
| `test_tmux_detached.py` | With `--reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`, the staged job file holds all four values and 4 model entries, and the child's manifest has `workers_requested == 4`. Options that were not given keep the job file's values. |
| `test_tmux_detached.py` | With a relative `--target`, the child exits 0 and the contract says `success`. The same holds for paths with spaces. Absolute paths are unchanged. The child's manifest records the absolute target path. |
| `test_tmux_detached.py` | With `--reviewers 9`, the parent exits 2 and the launch function is not called. |
| `test_tmux_detached.py` | A staged job that the first checks refuse: the parent refuses it, the launch function is not called and no file is written. |
| `test_tmux_detached.py` | The staged job file holds no secret value. |
| `test_auto_inject_guard.py` | A background run with a relative `custom_prompt_dir` whose `system.txt` lacks the guard sentence succeeds with `--auto-inject-guard`; the child command holds the flag. |
| `test_swarm_run_inputs.py` | Every option of `run_cmd` (read from its `params`) is in exactly one of three written sets: carried in the job file, passed as a child flag, or used by the parent only. A new option fails this test until someone classifies it. |

**Tests that pin the old behaviour.** None found. The tests in `test_tmux_detached.py` that pin the argument positions (item 2) must keep passing.

**Document lines.** None: the documents already promise this behaviour.

**Needs first.** D1, for merge order only.

**Parallel.** With D6 only. It shares `commands.py` with D1, D3, D4 and D5.

**Upper size.** 2.5 h. This is a ceiling from the issue's effort table, not measured.

### Stated limit for D2 (lines 514-515 and 520)

| Limit | Where |
|---|---|
| A background child that is refused for a reason only it can see leaves no state file. | D2 |

## Revision 1

- Replaces package: TASK-WF-subIssue1811OfIs-20261225-092918 (archived under .dev/tasks/archive/TASK-WF-subIssue1811OfIs-20261225-092918/)
- Review report: .dev/reflect/pre-TASK-WF-subIssue1811OfIs-20261225093546/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-subIssue1811OfIs-20261225-100805 (archived under .dev/tasks/archive/TASK-WF-subIssue1811OfIs-20261225-100805/)
- Review report: .dev/reflect/rereview-TASK-WF-subIssue1811OfIs-20261225-100805/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
