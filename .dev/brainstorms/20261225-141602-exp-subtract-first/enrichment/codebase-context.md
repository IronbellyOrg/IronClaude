# Codebase context for the remove-first retry experiment (issue 1670)

Source: direct reading and one read-only count in this checkout (74166bceb) on 2026-12-25. Quality tier: fallback_1 (Grep, Read and a count script; no Augment search was run, because the facts needed are local, unpushed files under `.dev/`).
The count script is `enrichment/case-census.py`; its full output is `enrichment/case-census.json` (one row per past task).

## 1. How today's retry steps work (`src/superclaude/skills/sc-implement-protocol/refs/retry.md`)

- Attempt 1 starts from the task's start snapshot. Attempt 2 is one fix pass on top of attempt 1 (`retry.md:9-10`).
- After attempt 2 fails, one local repair may run when the faults are few and close together: at most 5 fault families and 2 files (`retry.md:153-169`). It edits in place.
- Then attempt 3: two read-only advisers read the failed change, the parent picks one answer and writes a brief, the failed change is undone back to the start snapshot, and the executor rebuilds from the brief (`retry.md:11`, `:91-151`). Attempts 4 and 5 repeat this from the start snapshot (`retry.md:12-13`). So code cannot pile up across attempts 3, 4 and 5. It can pile up across attempt 1, the fix pass and the repair.
- The adviser must name "the single decision that differs from every earlier approach" (`retry.md:94`). Nothing asks what to remove.
- Both advisers are launched on `opus` today; the second-family route is not available: "GPT spawn path: none verified; family-fallback applies" (`retry.md:203`).
- The start of a task is the snapshot on its `T<id>: start sha=` ledger line (`retry.md:27`). `q0-head` is only the commit that was checked out (`retry.md:28`).
- The failed attempt 2 (after any repair) is the snapshot on the `retry n=3 step=open checkpoint=` line (`retry.md:71`).
- Review rules already block unrequested files or behaviour (`refs/qa.md:22`); "over-engineering" alone is a note (`refs/qa.md:91`).

## 2. Count of past cases (measured, 2026-12-25)

Ledgers read: `.dev/tasks/done/*/progress.md`, `.dev/tasks/to-do/*/progress.md`, `.dev/implement/*/`.

| Item | Count |
|---|---|
| Tasks that reached a third attempt | 87, in 46 plan packages |
| of which finished (`complete` line) | 86 |
| Start snapshot still in this repository | 61 |
| Snapshot of the failed attempt 2 still here | 60 |
| "Usable": start snapshot, failed snapshot, saved `review-2.md`, saved acceptance criteria in brief 3, finished | 55 |
| Usable and the task changed a code file (`.py`, `.sh`, `.js`, `.ts`) | 42 |
| Usable, code, and the changed code is not only under `tests/` | 31 |
| Usable code cases whose accepted end state is also still here (the next task's start snapshot) | 40 |
| Usable code cases by last attempt reached | attempt 3: 34; attempt 4: 3; attempt 5: 5 |
| Usable code cases with a person's ruling or a halt on record | 2 |

So 12 usable cases exist: there are 42 code cases to choose from. This is more than the accuracy check counted (33), because this count also reads plan packages finished since.

The snapshots are loose objects that no ref holds. The repository has 7,955 loose objects and no cleanup age set, so the tool's default applies: unheld objects older than two weeks can be removed by an automatic cleanup. The oldest usable case is from 2026-12-12. 26 of 87 start snapshots are already absent here.

## 3. A free measurement from history

For 39 usable code cases both the failed attempt 2 and the accepted end state can be compared with the start, over the files the task changed. In 36 of the 39 the accepted change has more added lines than the failed attempt 2; in 2 it is equal; in 1 it is smaller. The median growth is about 15%. The failed attempt 2 has a median of 352 added lines (quartiles 168 and 873). Examples: 135 to 275, 674 to 919, 342 to 484, 4,628 to 11,005. This supports the issue's premise ("each round tends to add code") without any paid run, and gives each case a historical size for side A.

Limit: these are added lines over the task's recorded files, not a judgment of whether the extra lines were needed.

## 4. What exists to reuse

- `src/superclaude/agents/implement-retry-adviser.md`: read-only adviser (Read, Grep, Glob). The remove-first helper can use the same tool list.
- The snapshot and undo shell functions in `retry.md` from line 257.
- Review finding fields `at=` and `family=` (`refs/qa.md:136-140`): the input for "fixes to the same place".
- `src/superclaude/cli/review/decide/eval/runner_env.py`: `sha256_file`, `atomic_write`, `seeded` run order, `redact`. `freeze.py` beside it is specific to the Decide study; only its idea (a manifest of sha256 values, `freeze` then `verify`) carries over.
- `.dev/eval-workspaces/shadow-model-combos/`: layout of an earlier experiment (`PLAN.md`, `frozen/`, `runs/`, `results.jsonl`, `results.md`).
- `superclaude evidence check --range origin/integration...HEAD`: the check that long generated files stay out of the commit.

## 5. Limits that shape the design

- The repository's `make test` and `make lint` do not cover `.dev/` (`pyproject.toml:103`, `:174-176`). The runner's own tests run by path.
- Replays run code from old snapshots, so they must run in a throwaway export with no push access.
- Owner rules for every test: freeze plan, cases, compared versions, scorer and pass rule by hash before the first scored call; no GLM 5.4 seat; never two large models in one panel; size the paid run first and keep it small.
