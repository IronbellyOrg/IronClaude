---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planWorkPackageW-20261201-004017
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# W9 (issue 950): add the cap-reached trigger to the worker contract and pin it

Source: ./source.md
Goal: The worker contract tells a coordinator that a `cap_reached` row in the `/sc:sweep` report is a trigger for one L1 probe, repeated only after 15 minutes or a semantic change, and never proof of a stall; a new row S13 and one sentence in the coordinator-loop paragraph say so, and the contract tests pin both texts, their placement and their read-only limit.

## Constraints

- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

## Phase 1: Say it in the contract

## Task 1: Add the S13 row after the S12 row in the liveness table

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### Liveness supervision`, the state table (header `| State | Trigger | Response |`, line 119 when this plan was written) ends with the row that starts `| S12 API-error halt |` (line 133). Insert exactly one new line directly after that row, before the blank line that precedes `**Answers and acks.**`. The line is:

```
| S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first seen and again only after 15 minutes or a semantic change; then act as the state the probe shows (S3, S5, S6, S9, S12). Never L2, L3 or L4 on the row alone. The row never makes a worker stalled (WC-10) |
```

Acceptance criteria:
- The new line is the line directly after the `| S12 API-error halt |` row, with no blank line between them, so it is the last row of the same table.
- The line has three cells and exactly four `|` characters, so the table still renders.
- `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows one added line for this task and no deleted line.
- The Response cell names only read-only probes (`worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`) and contains no `orca orchestration` text.
- The lines of WC-7 and of the `Messages carry no` rule are unchanged.

## Task 2: Add the trigger sentence to the coordinator-loop paragraph

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### WC-16. Coordinator loop` (line 305 when this plan was written), the one-line paragraph that begins `The coordinator keeps watching its Run until every Task it created is settled` contains the sentence that ends `anything else it cannot prove is could not determine.` followed by the sentence `A missing heartbeat is absence, never death.` Insert one sentence between those two, separated by single spaces and without a line break:

```
A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.
```

Acceptance criteria:
- The paragraph is still one line. In `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` this task shows exactly one modified line (the WC-16 paragraph) whose only change is the inserted sentence, and no other line.
- The sentence sits after `anything else it cannot prove is could not determine.` and before `A missing heartbeat is absence, never death.`
- The existing WC-16 pins keep passing: the RULE_PHRASES key `WC-16` (phrases `WC-16. Coordinator loop`, `On every coordinator wake`, `it is never posted`, `It never stops watching on its own`).
- The paragraph still says `` `/sc:sweep` recommends nothing ``, so the report is still read-only and the sentence adds no action beyond one L1 probe.

## Phase 2: Pin the text

## Task 3: Add the `liveness-cap-row` group to RULE_PHRASES

Depends on: Task 2

In `tests/skills/test_worker_contract.py`, add one entry to the dict `RULE_PHRASES` (starts at line 25), directly after the `"liveness-sweep-and-states"` entry (lines 212 to 222). The key is `liveness-cap-row`, the identifier is the row start, and the phrases are copied from the S13 row of Task 1 and the sentence of Task 2:

```
    "liveness-cap-row": (
        "| S13 hook cap reached |",
        [
            "| S13 hook cap reached |",
            "the worker-stop hook spent its 2 blocks and the worker stopped again",
            "The row is a hint from a file, not an Orca fact",
            "once when the row is first seen and again only after 15 minutes or a semantic change",
            "Never L2, L3 or L4 on the row alone",
            "The row never makes a worker stalled (WC-10)",
            "A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.",
        ],
    ),
```

The two existing parametrized tests pick the key up with no new test function: `test_contract_states_rule` (line 1012) checks that every phrase is in the contract and that the identifier shares a line with the first phrase (function `_check_rule`, line 856), and `test_rule_check_fails_when_rule_removed` (line 1241) removes each phrase from a copy and expects an `AssertionError`.

Acceptance criteria:
- The key `liveness-cap-row` appears once in RULE_PHRASES.
- `uv run pytest tests/skills/test_worker_contract.py -k liveness-cap-row` selects exactly two tests (`test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` for this key) and both pass.
- Every phrase is a literal substring of the contract text written by Tasks 1 and 2; the same run fails if either task is reverted.
- The entries of the other keys are untouched, and the full `tests/skills/test_worker_contract.py` run passes.

## Phase 3: Pin where the text sits

## Task 4: Pin that S13 is the row directly after S12

Depends on: Task 3

In `tests/skills/test_worker_contract.py`, directly after `test_rule_check_fails_when_rule_removed` (lines 1241 to 1248), add a helper `_check_s13_placement(text)` and two tests. The helper splits the text into lines, requires exactly one line starting `| S12 API-error halt |`, requires the next line to start with `| S13 hook cap reached |` and to hold exactly four `|` characters, requires the line after it not to be a table row (so S13 closes the table), and requires the S13 row text to occur once in the whole file. Test one runs the helper on `_contract()`. Test two builds three patched copies with `_patched_copy` (line 1172) and expects `AssertionError` for each: a blank line inserted between the S12 and S13 rows, the S13 row moved to the end of the file, and the S13 row duplicated.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k s13_placement` selects the positive test and the negative test and both pass.
- The negative test fails if its helper is made to return without asserting (each of the three patched copies is rejected for its own reason).
- No existing helper or test in the file is renamed or changed.

## Task 5: Pin that the trigger sentence sits in the WC-16 paragraph

Depends on: Task 4

In `tests/skills/test_worker_contract.py`, after the tests of Task 4, add a helper `_check_cap_sentence_in_wc16(text)` and two tests. The helper takes the text from `### WC-16. Coordinator loop` up to `### Issue pipeline duties`, requires the Task 2 sentence to occur once in it, on the same single line as the text `` `/sc:sweep` recommends nothing ``, after `anything else it cannot prove is could not determine.` and before `A missing heartbeat is absence, never death.` Test one runs the helper on `_contract()`. Test two builds patched copies with `_patched_copy` and expects `AssertionError` for each: the sentence removed, the sentence moved after the heartbeat sentence, and the sentence placed on its own line.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k cap_sentence` selects the positive test and the negative test and both pass.
- All three patched copies are rejected.
- The tests read the section only between the two named headings, so a copy of the sentence elsewhere in the file does not satisfy them.

## Phase 4: Pin the read-only limit and the untouched rules

## Task 6: Pin that S13 grants only L1 and that WC-7 and the no-`--to` rule stay

Depends on: Task 5

In `tests/skills/test_worker_contract.py`, after the tests of Task 5, add a helper `_check_s13_read_only(text)` and two tests. The helper finds the S13 row, splits it into its three cells, and requires: the Trigger cell contains `not an Orca fact`; the Response cell starts with `L1 only`, contains `Never L2, L3 or L4 on the row alone`, and contains none of `orca orchestration`, `--wait-submit`, `terminal send`, `worker-start` and `worker-stop`. It then calls `_check_rule(text, "WC-7")`, `_check_rule(text, "wc7-skill-invocation")` and `_check_rule(text, "messages-carry-no-to")` so that the same run proves the S13 edit left both rules intact. Test one runs the helper on `_contract()`. Test two builds patched copies with `_patched_copy` and expects `AssertionError` for each: `L1 only` replaced by `L1, then L2`, the text `orca orchestration send` added to the Response cell, and the WC-7 phrase `Run at the top level, never inside a subagent` removed.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k s13_read_only` selects the positive test and the negative test and both pass.
- All three patched copies are rejected.
- After all six tasks, `git diff --name-only` lists exactly `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; `src/superclaude/hooks/scripts/launch-level-guard.sh` and every hook, installer and sweep file are absent from it.
- After all six tasks, `uv run pytest tests/skills/test_worker_contract.py tests/commands/test_worktrees_command.py tests/issue_pipeline/test_brief.py tests/skills/test_implement_commit_rules.py` passes (the four test files that read the contract), and `uv run ruff check tests/skills/test_worker_contract.py` reports nothing.
