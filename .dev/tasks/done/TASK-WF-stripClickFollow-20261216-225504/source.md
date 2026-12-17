# Follow-up of the ClickUp strip: six Medium and Note items

Source: the coordinator's follow-up order for the strip of `sc-iteration-clickup-protocol`, with the findings of `verification-strip-clickup.md` section 7. The list of removals and changes is already written in section 9.1 of `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`. Priority: Medium.

Goal: correct the listed items and nothing else. No size number is a limit anywhere. The driver (`scripts/iterclick.py`, `scripts/lib/`), the data files and the templates are not changed. Nothing under `.claude/` is edited by hand; `make sync-dev` copies it.

## Constraints

- Delete, do not move. Add no new file, section or rule beyond the wording named below.
- No em dash and no en dash in any text written.
- Do not touch `docs/user-guide/commands.md` line 492 ("on `master` after the `v6.1.0` tag"): it is not part of the strip.
- Do not edit `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`.

## What to do

M-1, in `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, two sentences restored.
(a) In "The three waits", the bullet for `stop` is `E-CLK-ITERATION-KEY` ends with "When the clash comes from an iteration named in `receipt_imports`, no ruling is taken (`refs/intake.md`)." Replace that sentence by: when the clash comes from an iteration named in `receipt_imports`, do not offer the ruling line and do not relay the block's `next`; tell the person to correct that entry in the team file and start again (`refs/intake.md`). The earlier words of the bullet ("relay the `escalations` ruling line") stay for the other case.
(b) In the Error handling table, the row "Approvals and writes (not built in this version), and a task that no mapping holds": its last cell says a stop with one of these codes is relayed like any other. Add that `E-CLK-UNMAPPED-MATCH` arrives as a finding in the block's `escalations`, so the session also prints its `told` sentence from `data/error-codes.json` (add the receipt to the receipt imports and start a new run).

N-4, in `src/superclaude/commands/iteration-clickup.md` and its test. The forms table cell for `--resume` and the `--resume` line of the Usage block write `--take-over` with the four flags the driver requires with it (`iterclick.py` refuses `--take-over` without them): `[--take-over --source "<quoted words>" --by <person id> --channel chat|relay [--relayed-by <name>] --at <time>]`; inside the table the pipe is written `\|`. `tests/commands/test_iteration_clickup_command.py` holds the exact form text (`TABLE_FORMS`) and the set of flags of the Usage section (`USAGE_FLAGS`): both change with it, and the other checks in that file must still pass. The user guide Syntax block in `docs/user-guide/commands.md` gets the same `--resume` line.

M-5, in `docs/user-guide/commands.md` line 46 (the table row of `/sc:iteration-clickup`): "Writes only its run folder and one return contract file" becomes "Writes only its run folder, the iteration records under `state_root` and one return contract file".

M-6, in `docs/designs/sc-iteration-clickup.md`. In the paragraph "The protocol file" of section 4 delete or correct the three statements that describe `SKILL.md` as it was before the strip: "every class A file is a stub before any content" in the Rules list, "the step table S0 to S9" (the table has the rows S0 to S4 and S9) and "a row says where a code's kind differs on a `--plan-run` start, at S2 or at S9". In the R13 row of section 17 correct the witness "protocol test (every step row has its check)". Keep every section number and heading.

M-2, in `tests/skills/test_iteration_clickup_protocol.py`. Delete the 3 negative tests of the codes check and every negative test of a scanner (literals, `orca`, dash and write verb, source path, evidence string, owner-file read, imports, token name, planning names, git ignore), together with their paired passing tests on a copy and the `repo_copy` fixture. Keep every `check_*` function, every positive test on the real skill folder, and every class A, P and B template negative. Remove imports and constants that nothing uses any more so ruff is clean.

## Revision 1

- Replaces package: TASK-WF-stripClickFollow-20261216-225026 (archived under .dev/tasks/archive/TASK-WF-stripClickFollow-20261216-225026/)
- Review report: .dev/tasks/archive/TASK-WF-stripClickFollow-20261216-225026/artifacts/reflect-pre/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
