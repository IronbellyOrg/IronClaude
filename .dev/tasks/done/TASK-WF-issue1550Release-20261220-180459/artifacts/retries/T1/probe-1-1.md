7bf689b21db6ccf2ee653e093fe3e98972bcd84b
# Family probes for review r1-1 (written before the Q5 fix pass)

## family=refusal-token-unnamed (F1.1)

Defect form: a refusal token printed by a script (`refuse <token>`) that no backtick span of the skill text names, so tests/skills/test_release_testing_protocol.py:829 fails.

Search command:
grep -n -F -e mode_conflict -- src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh src/superclaude/skills/sc-release-testing-protocol/SKILL.md tests/skills/test_release_testing_protocol.py

Before-output:
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:14:#   bad_catalogue no_steps (the row expansion), mode_conflict bad_catalogue (select_rows).
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:477:# refuses mode_conflict when a sub-issue of the running login under the parent carries the row
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:494:        refuse mode_conflict "the fast parent #$P holds issues for rows outside the safety rows ($stray): its mode line was changed after filing or an older copy filed them; drop the candidate or detach those issues; nothing was written"

Coupled sites: the only place that would clear the defect is a backtick span in a file text_files() reads (SKILL.md or refs/promote, run, fix, result, helpers, record). Hit outside the touched and AC-named files, not edited: src/superclaude/skills/sc-release-testing-protocol/SKILL.md, because the plan gives the `mode_conflict` error-table row to Task 4 ("add one error-table row for `REFUSE mode_conflict`", plan Task 4) and repeats this test as Task 4's criterion; refs/record.md is on the plan's keep-unchanged list. No in-scope edit exists in Task 1 for this family.

after: (no edit for this family in the Q5 fix pass; output unchanged)
after: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:14:#   bad_catalogue no_steps (the row expansion), mode_conflict bad_catalogue (select_rows).
after: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:477:# refuses mode_conflict when a sub-issue of the running login under the parent carries the row
after: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:494:        refuse mode_conflict "the fast parent #$P holds issues for rows outside the safety rows ($stray): its mode line was changed after filing or an older copy filed them; drop the candidate or detach those issues; nothing was written"

## family=line-keyed-baseline-drift (F1.2)

Defect form: docs/testing/release/a6-baseline.md names unscoped `gh` lines of common.sh by line number, and the Task 1 edits above them moved those lines down by 11.

Search command:
grep -n -F -e scripts/common.sh: -- docs/testing/release/a6-baseline.md

Before-output:
27:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:278
28:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:282
29:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:288

Coupled sites: the three `gh issue list` message lines of common.sh, now at 289, 293 and 299 (the test reports a joined continuation line by its first physical line). Edit allowed by the coordinator decision msg_208750bca033 (line numbers only, following the file's own rule at docs/testing/release/a6-baseline.md:11).

after: 27:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289
after: 28:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:293
after: 29:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299
after: uv run pytest tests/skills/test_release_testing_baselines.py: 32 passed
