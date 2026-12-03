---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-121501
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Coordinator return contract printed last (issue 784, item C3)

Source: ./source.md
Goal: When one issue's workflow ends or the coordinator session stops early, the coordinator prints one final YAML block (issue, pr, outcome, escalations, stop) in the closeout result style, and a fixture test parses all five fields for a normal run and an early stop.

## Constraints

- The block is a separate coordinator block in the closeout style. It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- Depends on issue 782 (pull request 1124, OPEN): the coordinator skill layout, including `refs/return-contract.md`, must be on the base branch before implementation starts. If `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is absent when Task 2 begins, stop and report DECISION NEEDED; do not invent a layout.
- Use the stop code that issue 783 defines; until it lands, name the stop codes already in `src/superclaude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md` and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Never stage anything under `.claude/`; run `make sync-dev` and stage the `src/` side only.
- Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.

## Phase 1: Define the block

## Task 1: Add the return-contract template

Create `src/superclaude/skills/sc-coordinator-protocol/templates/return-contract.md`, modelled on `src/superclaude/skills/sc-closeout-protocol/templates/result.md` (a one-line stub comment, then one fenced yaml block with placeholders). Top-level key `coordinator_return:` with exactly these keys: `issue` (number), `pr` (number or null), `outcome` (`complete | partial | stopped`, the closeout status words), `escalations` (list of one-sentence strings, each saying what waits on a person and the one next step), `stop` (STOP code or null).

Acceptance criteria:
- The template file exists and its yaml block parses with `yaml.safe_load` into a mapping with the single key `coordinator_return` holding exactly the five keys above.
- The block has no `round`, `run_id`, `verdict`, `merge_commit`, `audit`, `entry` or `task` key.

## Phase 2: Write the rule

## Task 2: Write refs/return-contract.md

Depends on: Task 1

Fill `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` (the slot created by issue 782; edit, do not recreate). State: the block is printed once, last, when one issue's workflow ends and also when the session stops early; it says what was done, what is left and what waits on a person; it is filled from the template of Task 1. Define each field, citing `src/superclaude/skills/sc-closeout-protocol/refs/result.md` and `docs/designs/sc-closeout.md` section 3.3 for `escalations`. Give the `outcome` mapping: `complete` when the issue's workflow settled, `partial` when the closeout hand-back is "not done" (issue 771 feeds this) or a worker is not settled (issue 800), `stopped` when the session stopped early, with `stop` then non-null. State plainly that `round` and `Run id` are added only when issues 799 and 786 land, and that this block is separate from the FR-26 JSON verb contract and from the worker-side contract of issue 954.

Acceptance criteria:
- The ref names the five fields, the three outcome words, and the early-stop rule (block still printed, `outcome: stopped`, `stop` set).
- The ref names no `src/superclaude/` path and points to the template through `~/.claude/skills/sc-coordinator-protocol/templates/return-contract.md`.
- `tests/skills/test_coordinator_startup_contract.py` still passes with the new text.

## Phase 3: Wire the final step

## Task 3: Add the final step to the coordinator SKILL.md

Depends on: Task 2

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, add the last wave (numbered one above the highest wave heading present after issue 782's layout; the startup test requires waves to run from 0 without a gap) that says: after one issue's workflow ends, or when the session stops early, read `refs/return-contract.md` (installed `~/.claude/skills/sc-coordinator-protocol/refs/return-contract.md`; project copy `.claude/skills/sc-coordinator-protocol/refs/return-contract.md`) and print the block last. Add one line under Will: print the block last, also after a stop. Then run `make sync-dev`.

Acceptance criteria:
- The new wave heading follows the existing wave numbers with no gap and the SKILL.md names the ref by its installed path.
- `make sync-dev` then `make verify-sync` exit 0.
- `tests/skills/test_coordinator_startup_contract.py` and `tests/skills/test_coordinator_guide_load.py` pass.

## Phase 4: Fixtures and test

## Task 4: Add the two fixtures

Depends on: Task 1

Create `tests/skills/fixtures/coordinator_return/normal.md` (a short run transcript that ends with a filled block: `outcome: complete`, `pr` a number, `escalations: []`, `stop: null`) and `tests/skills/fixtures/coordinator_return/early_stop.md` (a transcript cut short that still ends with one block: `outcome: stopped`, `pr: null`, one escalation sentence, `stop` set to a STOP code named in the ref of Task 2). Each fixture has prose before the block and nothing after it.

Acceptance criteria:
- Both files exist, each holds exactly one fenced yaml block, and it is the last content in the file.

## Task 5: Add the parsing test

Depends on: Task 1, Task 4

Create `tests/skills/test_coordinator_return_contract.py` (same style as `tests/skills/test_coordinator_startup_contract.py`; uses `yaml` as `tests/skills/test_closeout_protocol.py` does). It extracts the last fenced yaml block of a file, parses it, and asserts: the single root key, exactly the five keys, `outcome` in the three words, `escalations` a list of strings, `pr` an int or null, `stop` a string or null. Cases: the normal fixture parses with `outcome: complete` and `stop: null`; the early-stop fixture parses with `outcome: stopped`, a non-null `stop` and at least one escalation; the template of Task 1 has the same five keys; a mutated copy with an extra `round` key, a missing key, or text after the block fails the check.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_return_contract.py -v` passes, including the three mutation cases failing the check as expected.
- `uv run pytest tests/skills/ -k coordinator -v` passes and `make lint` reports no new error in the new test file.
