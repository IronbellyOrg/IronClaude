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
Goal: When one issue's workflow ends or the coordinator session stops early, the coordinator prints one final YAML block (issue, pr, outcome, escalations, stop) in the closeout result style, defined in the existing Wave 9 ref of the coordinator skill, and a fixture test parses all five fields for a normal run and an early stop.

## Constraints

- This branch is stacked on the branch of pull request 1124 (issue 782), which already holds the coordinator skill layout: Wave 9 is a row of the wave table in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its ref `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is a scaffold. Edit that ref and that row; add no second final wave and no new template file.
- The 782 layout test `tests/skills/test_coordinator_protocol.py` binds the layout: every template is named by a wave and listed in `WRITING_WAVES`, a scaffold ref is at most 25 lines and says "Scaffolding", a built ref is at most 60 lines (`BUILT_WAVES`, `MAX_BUILT_REF_LINES`), each ref names an owning issue (`issue NNN`), carries a `Template:` line equal to its wave-table cell, and uses no dash characters (en or em), no git or gh write verb, no `src/superclaude/` path and no `E-` token missing from the SKILL.md error table. Keep every one of those rules.
- The block is a separate coordinator block in the closeout style (`src/superclaude/skills/sc-closeout-protocol/templates/result.md`). It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- The stop code is the one issue 783 defines; until it lands, name the codes already in the SKILL.md error table (`E-COORD-NO-GUIDE`, `E-COORD-NOT-A-PERSON-SESSION`, `E-COORD-REF-MISSING`, `E-COORD-TEMPLATE-MISSING`) and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Run `make sync-dev` and stage the `src/` side only, never anything under `.claude/`. Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.

## Phase 1: Define the block

## Task 1: Write the Wave 9 ref

Rewrite `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` (at most 60 lines). Keep the first line `# Wave 9: Return contract` and the line `Template: templates/entry.md`; drop the "Scaffolding" declaration and keep naming issue 716 and now also issue 784 as owners. State: the work report entry is written first (existing Wave 9 behavior), then one result block is printed last, once per issue's workflow, also when the session stops early. Give one fenced yaml block with the single root key `coordinator_return:` and exactly these keys: `issue` (number), `pr` (number or null), `outcome` (`complete | partial | stopped`), `escalations` (list of one-sentence strings, each naming what waits on a person and the one next step, as the closeout `escalations` list in `docs/designs/sc-closeout.md` section 3.3), `stop` (STOP code or null). Give the `outcome` mapping: `complete` when the issue's workflow settled; `partial` when the closeout hand-back is "not done" (issue 771) or a worker is not settled (issue 800); `stopped` when the session stopped early, with `stop` then set. State that `round` and `Run id` are added only when issues 799 and 786 land, and that the block is separate from the FR-26 JSON verb contract and from the worker-side contract of issue 954.

Acceptance criteria:
- The ref's yaml block parses with `yaml.safe_load` into a mapping with the single key `coordinator_return` holding exactly the five keys, and contains no `round`, `run_id`, `verdict`, `merge_commit`, `audit`, `entry` or `task` key.
- The ref names the three outcome words and the early-stop rule (block still printed, `outcome: stopped`, `stop` set).

## Phase 2: Wire it into the skill and its layout test

## Task 2: Mark Wave 9 as built in SKILL.md and the 782 layout test

Depends on: Task 1

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, change the sentence "Wave 0 is built; every other wave's body is left to a later item" so it says waves 0 and 9 are built (issues 785 and 784), and update the Wave 9 row's ending check only if it no longer matches the ref. In `tests/skills/test_coordinator_protocol.py` set `BUILT_WAVES = {0, 9}` and extend its comment; the scaffold assertions then apply to the other eight refs only. Run `make sync-dev`.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_guide_load.py -v` passes.
- `make verify-sync` exits 0.

## Phase 3: Fixtures

## Task 3: Add the two fixtures

Depends on: Task 1

Create `tests/skills/fixtures/coordinator_return/normal.md` (a short run transcript ending with a filled block: `outcome: complete`, `pr` a number, `escalations: []`, `stop: null`) and `tests/skills/fixtures/coordinator_return/early_stop.md` (a transcript cut short that still ends with one block: `outcome: stopped`, `pr: null`, one escalation sentence, `stop` set to `E-COORD-NO-GUIDE`, a code of the SKILL.md error table). Each fixture has prose before the block and nothing after it.

Acceptance criteria:
- Both files exist, each holds exactly one fenced yaml block, and it is the last content in the file.

## Phase 4: Parsing test

## Task 4: Add the parsing test

Depends on: Task 1, Task 3

Create `tests/skills/test_coordinator_return_contract.py` (same style as `tests/skills/test_coordinator_protocol.py`; imports `yaml` as `tests/skills/test_closeout_protocol.py` does). It extracts the last fenced yaml block of a text, parses it, and asserts: the single root key, exactly the five keys, `outcome` in the three words, `escalations` a list of strings, `pr` an int or null, `stop` a string or null. Cases: the normal fixture parses with `outcome: complete` and `stop: null`; the early-stop fixture parses with `outcome: stopped`, a non-null `stop` found in the SKILL.md error table, and at least one escalation; the ref of Task 1 has the same five keys; a mutated copy with an extra `round` key, a missing key, or text after the block fails the check.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_return_contract.py -v` passes, including the three mutation cases failing the check as expected.
- `uv run pytest tests/skills -k coordinator -v` passes and `make lint` reports no new error in the new test file.
