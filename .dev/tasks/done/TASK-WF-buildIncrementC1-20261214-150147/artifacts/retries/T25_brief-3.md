pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 25: Write the router `SKILL.md`

Acceptance criteria:
T25.AC1: The file has at most 127 lines, the frontmatter above and the section order above; `Will Do` and `Will Not Do` equal the design's bullets word for word.
T25.AC2: All 32 codes of `SB/data/error-codes.json` appear by name in the file and no other code does.
T25.AC3: The text holds no `src/superclaude` path, no `orca ` command start (by `ORCA_START_RE` of `tests/skills/test_coordinator_protocol.py`), no em dash or en dash, none of the words `gh api` or `gh pr`, and no person, login, list id, workspace id or iteration title (the I-1 deny lists, imported in task 29).
T25.AC4: Every phrase that pauses for the person (for example "waits for") has a `DECISION NEEDED:` line within the next 8 non-blank lines: `E0 uv run pytest tests/skills/test_turn_end_marker.py -q` passes with the new file present.

Steps:
1. Start from attempt-2.diff:7-56 and :68-104. Change only line 25 (the run folder), line 42 (`next=intake`) and the waits section (:58-66).
2. Line 25 becomes: a verb with `--run` takes the one folder `<state root>/*/runs/<run id>` that holds `state.json`. The state root is the team file's `state_root`. Take the run id from `run=` of the first line that prints it.
3. Line 42 becomes: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it, with the arguments that verb's ref gives.
4. Waits section, first paragraph: a wait is a printed block whose `waits` list is not empty or whose `stop` is a code of kind `wait` in `data/error-codes.json`. The message ends with one line that starts exactly `DECISION NEEDED:`, then the question, the file or sentence to read, and the block's `next` unchanged.
5. Three bullets, each opened by its `stop` test from the T25.AC4 row and each holding its own `DECISION NEEDED:` sentence. Preview approval: relay the `preview` path and the `escalations` sentences (they already say approvals are not built, iterclick.py:2921-2923 and :3665). Iteration key: relay the `escalations` ruling line. Ambiguity: relay the tasks named in `escalations`. Do not write `preview approval`, `push approval`, an exit number or a verb name inside a bullet.
6. Keep the wave-13 sentence (attempt-2.diff:66). Keep the not-built sentence for S5 to S8 (attempt-2.diff:37, :52-55) unchanged.
7. Add one line pointing to `refs/return-contract.md` for which verb prints which `waits` values under which start form. That ref is Task 26's to write from the driver.
8. Check: at most 127 lines; `E0 uv run pytest tests/skills/test_turn_end_marker.py -q`; a grep for `E-CLK-` gives exactly the 32 codes; a grep for `approval"` and `exit 5` inside the waits section gives no hit.

differs-by: the router never quotes a value of the `waits` list, an exit code, a verb name or a start form as the trigger of a wait. Each wait is picked out by the block's `stop` field alone, all three use one `DECISION NEEDED:` form filled from fields of the block, and every per-verb or per-start-form output detail moves to `refs/return-contract.md` (Task 26).
