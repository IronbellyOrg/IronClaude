---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-212155
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Allow `orca skills get` and `orca skills list` through the launch-level guard

Source: ./source.md
Goal: A worker bound by the launch-level guard can run `orca skills get <topic>` and `orca skills list` (bare `orca` or an absolute path whose last part is `orca`) at every launch level, while `orca skills install`, `update`, `share` and `installed` stay refused, with the plugin mirror of the hook identical to the source hook and the guard tests covering every allowed and refused form.

## Constraints

- Change only these files: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_worker.py`.
- Leave the version stamp `# launch-level-guard-version: 6` (line 10 of both hook files) as it is. A bump is a separate owner decision because it stops every claim on every machine until `superclaude install --force` is run.
- Do not change the deny message text of any message id; tests compare it byte for byte.
- Do not add a new `case` arm or a new code path in the hook: the two new pairs join the existing closed read-only list, so the glob rule that already guards that list applies to them unchanged.
- Never stage anything under `.claude/`; `make sync-dev` output there is a gitignored development copy.

## Phase 1: Prove the gap, then allow the two read-only pairs in the hook

## Task 1: Add the allowed `skills` rows and record that the unedited hook refuses them

Covers: REQ-1636002

Before the hook edit, add every row that must be allowed and run it against the unedited hook (F1). In `tests/hooks/test_launch_level_guard.py`, the list `NONE_BASH` (line 3321) holds commands the guard must allow. `test_tamper_escape_bash_oracle` (line 3378) runs every row of it at all four launch levels through the real hook, via `_oracle_params("NONE", ...)` (lines 3353 and 3375). Append these rows at the end of `NONE_BASH`, after `"ls ~/.claude/skills"`, so the numbering of the existing cases does not move: `orca skills get orchestration`, `orca skills list`, `orca skills list --json`, `orca skills get orchestration --reference recovery-and-cleanup`, `orca skills get orchestration --full`, `/usr/local/bin/orca skills get orchestration` and `/usr/local/bin/orca skills list`. The last two stand for an absolute path to the shim; the guard looks only at the last part of the path, and `/usr/local/bin/...` is the form the neighbouring rows already use. Add a one-line comment above the new rows naming issue 1636 and saying they are the read-only Orca skills pairs.

In `tests/hooks/test_launch_level_guard_worker.py`, append to the allowed list in `test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker` (parametrize block at lines 309-318): `orca skills get orchestration`, `orca skills list`, `orca skills list --json`, `orca skills get orchestration --reference recovery-and-cleanup` and `/usr/local/bin/orca skills get orchestration`. Then run `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py -vv` and save the full output, with no truncation, to `./artifacts/before-edit-refusals.txt` (F1).

Acceptance criteria:
- `NONE_BASH` holds the seven new rows and the worker allowed list holds the five new rows, and the rows go through the real hook script (the `_run` helper), not a stand-in.
- `before-edit-refusals.txt` holds the full `-vv` output of that run against the unedited hook (F1).
- Exactly the new allowed cases fail in that output: the seven rows at W, WA, F and FS (28 cases) and the five worker rows (5 cases); each failure shows an `LL-ESCAPE` refusal and no other error, and every other test passes (F1).

## Task 2: Add the `skills get` and `skills list` pairs to the source hook

Covers: REQ-1636001

Depends on: Task 1

In `src/superclaude/hooks/scripts/launch-level-guard.sh`, the Orca arm matches the first two non-option words after `orca` against a closed read-only list in `case "$LL_W1 $LL_W2" in` (line 623). The list runs over lines 624-625 and ends with `'orchestration worker-show')`. Add `'skills get'` and `'skills list'` as two more alternatives at the end of line 625, in the same style as the existing pairs (`... | 'orchestration worker-show' | 'skills get' | 'skills list')`). They then share the arm body at lines 626-627, which adds the ESCAPE class when `LL_GLOB` is 1 and otherwise allows the call. Do not touch lines 585-586 (where `LL_GLOB` is set), the default arm at lines 630-633 or the decision table at line 967. Bare `orca` and an absolute path to the shim need no extra code, because line 592 (`b=${w##*/}`) already reduces both to `orca`.

Acceptance criteria:
- Line 625 of `src/superclaude/hooks/scripts/launch-level-guard.sh` lists `'skills get'` and `'skills list'` after `'orchestration worker-show'`, and `git diff` for this file shows only that one line changed.
- `orca skills install`, `orca skills update`, `orca skills share` and `orca skills installed` still reach the default arm at line 632, because their pair is not on the list, so they stay in the ESCAPE class.
- The version stamp on line 10 still reads `# launch-level-guard-version: 6`.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:625

## Task 3: Make the plugin mirror identical to the source hook

Covers: REQ-1636003

Depends on: Task 2

Make the same one-line edit in `plugins/superclaude/hooks/scripts/launch-level-guard.sh` (line 625), so that file is byte-identical to `src/superclaude/hooks/scripts/launch-level-guard.sh`. Two existing tests require the identity: `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` in `tests/hooks/test_launch_level_guard.py` (line 4929) and `test_guard_and_plugin_mirror_are_byte_identical` in `tests/hooks/test_launch_level_guard_l2_tokens.py` (line 149). Then refresh the development copies with `make sync-dev` so that `make verify-sync` compares the new source hook with `.claude/`; those copies are gitignored output and are never staged.

Acceptance criteria:
- `cmp src/superclaude/hooks/scripts/launch-level-guard.sh plugins/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing and exits 0.
- `uv run pytest tests/hooks/test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree tests/hooks/test_launch_level_guard_l2_tokens.py::test_guard_and_plugin_mirror_are_byte_identical -q` passes with no edit to either test.
- After `make sync-dev`, `make verify-sync` reports no drift for the hooks section.
- Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-guard.sh:625

## Phase 2: Cover the allowed forms through the real hook

## Task 4: Re-run the allowed `skills` rows against the edited hook

Covers: REQ-1636002

Depends on: Task 2

The seven rows added to `NONE_BASH` in `tests/hooks/test_launch_level_guard.py` by Task 1 must now be allowed at every level. Re-run them and compare with `before-edit-refusals.txt` (F1).

Acceptance criteria:
- `NONE_BASH` in `tests/hooks/test_launch_level_guard.py` holds the seven new rows, and each runs at the four levels W, WA, F and FS.
- `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_tamper_escape_bash_oracle and NONE" -q` passes, with every new case allowed at every level.
- The 28 cases that `before-edit-refusals.txt` lists as failing now pass (F1).
- The rows go through the real hook script (the `_run` helper), not a stand-in.

## Phase 3: Cover the refused forms and the glob rule

## Task 5: Add the refused `skills` rows to the main guard test file

Covers: REQ-1636002

Depends on: Task 2

In `tests/hooks/test_launch_level_guard.py`, the list `ESCAPE_BASH` (line 3292) holds commands the guard must refuse with the ESCAPE class at every level; `test_tamper_escape_bash_oracle` runs each row at W, WA, F and FS via `_oracle_params("ESC", ...)` (line 3374). Append these rows at the end of `ESCAPE_BASH`, after `"/usr/local/bin/ccsession -h"`: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo`, `orca skills`, `orca --json skills get x`, `orca skills get *`, `orca skills list *` and `orca skills get orchestratio[n]`. The last three exercise the glob rule: `LL_GLOB` is set when the command text holds `*`, `?`, `[` or `{`, and the read-only arm then adds ESCAPE even for the two new pairs. `orca --json skills get x` exercises the option-before-the-verb rule (line 610 gives `- -`, line 629 refuses). Add a one-line comment above the new rows naming issue 1636.

Acceptance criteria:
- `ESCAPE_BASH` holds the nine new rows, and each is refused at the four levels with the ESCAPE message id the oracle expects.
- `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_tamper_escape_bash_oracle and ESC" -q` passes, including the three glob rows (`orca skills get *`, `orca skills list *`, `orca skills get orchestratio[n]`).
- The deny message text is unchanged: no edit is made to any expected-message string in the test file.

## Phase 4: Cover the bound worker

## Task 6: Add the `skills` rows to the bound-worker guard tests

Covers: REQ-1636001, REQ-1636002

Depends on: Task 2

In `tests/hooks/test_launch_level_guard_worker.py`, `_bind_worker` binds a session the way the guard binds a launched worker. The refused list in `test_every_other_orca_word_stays_blocked_for_a_bound_worker` (parametrize block at lines 283-301) is the place to extend here; the allowed list in `test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker` already holds the five new allowed rows from Task 1 (F1). Append to the refused list: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo`, `orca skills get *` and `orca --json skills get x`.

Acceptance criteria:
- The two lists in `tests/hooks/test_launch_level_guard_worker.py` hold the six refused rows added here and the five allowed rows added in Task 1, and no other line of that file changes.
- `uv run pytest tests/hooks/test_launch_level_guard_worker.py -q` passes, with the new refused rows giving `LL-ESCAPE` for a worker bound at level W and the new allowed rows exiting with no output; the 5 worker cases that `before-edit-refusals.txt` lists as failing now pass (F1).
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_registration.py -q` passes, so the stamp, mirror and registration tests still hold.
- `uv run ruff check tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py` reports no errors.
