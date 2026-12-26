# Round 1 statement: advocate for variant 2 (reviewer-2-card, persona qa)

"Plan" is `TASK-WF-plan06UpdateList-20261225-233416.md`, "source" is `source.md`. `-k` is pytest's option that picks tests by name.

## Position summary

Variant 2 is right on the two defects both cards found, and names the better rule for the second one (the unreadable-file test). It is not the more complete card: variant 1 found two more blocking defects (the hidden doctor line, the false reason for the coordinator tests) that variant 2 missed. The merged result should take variant 1's extra findings and keep variant 2's grading of the unreadable-file gap.

## Steelman of the other variant

Variant 1's strongest case: it followed the plan's promises into the running code. It did not stop at "a task exists for each source item" but asked what a user sees and what each check can detect. That exposed that `superclaude doctor` prints a check's details only with `--verbose` (`main.py:540-548`), so the plan's promise to name the file is false for a plain run, and that the coordinator tests load a fake package with an empty `main.py`, so they cannot fail because of this change. It also says why `-k` selects the whole file (the file name contains "update") and gives a ready-to-paste filter. All of this holds when checked.

## Strengths claimed

1. Unreadable-file gap, right rule. The required behaviour is in the plan (line 99: "the check returns `passed` as `False`"). What is wrong is the check at line 104, which cannot tell a correct build from a broken one because every case at line 48 also holds a missing skill. Correcting it changes an acceptance check: that is the Decision rule, not the Missing rule.
2. Same finding, better failure story: it names the wrong build that would pass (success computed only from missing skills) and keeps the mixed case while adding the file-only case.
3. Test-filter finding: it offers two repairs and says "Keep the full-file passing check in Task 5", so the narrower Task 2 check loses no final coverage.
4. Coverage pass: it compared the source body with all 42 coverage rows and says how it treated the 16 unmatched ones. Variant 1 counts only 12 source units (required changes, special case, checks, tests), with no safety or process rules among them.
5. It states that nothing was run, and reports its one failed file lookup.

## Weaknesses identified in the other variant

1. Wrong rule for the unreadable-file gap: "Blocking (Missing)". No deliverable or behaviour is absent: the plan has both source test cases (source line 69) and the required behaviour (line 99).
2. Its table marks two "Blocking" rows as MEDIUM (rows 3 and 4) while its findings block says MAJOR, blocking true. Medium never blocks under the grading rule, so a reader of the table is misled.
3. Its source audit is narrow (12 units). It never examines the source's safety rules or changelog rule, where extra points E-2 and E-3 sit. Variant 2 also missed both.

## Concessions

1. Variant 2 missed the hidden doctor line. It is real: `main.py:545-547` prints details only under `--verbose`, and plan line 99 puts the paths only in details. It contradicts the Goal (line 15), the changelog text (line 140) and source line 15. Following the habit of the existing "Missing skill" line does not excuse it.
2. Variant 2 missed the false reason at plan line 126. Checked: `tests/cli/test_coordinator_standing_branch.py:298-307` gives the stand-in an empty `main.py`; the default start check is exercised on that stand-in (lines 737-755), and other updates default to a no-op command (line 327).
3. Variant 2 missed the cross-mark gap and the stand-in function name.
4. Its omitted-condition finding (audit-status condition) is about a review input, not the plan. It should be a Note, and "Drift" is the wrong category for it.
5. It files the unreadable-file gap as category "other", which tells a reader nothing.
6. It says "most" of the 16 unmatched rows have matching text, without showing which do not.

## Positions per diff point

| Point | Superior | Final grade | Reason |
|---|---|---|---|
| S-001 card shape | Variant 2, slightly | Note | Each finding carries its own consequence and correction; variant 1 is denser but mixes grade labels |
| C-001 test filter | Equal | Blocking (Decision) | Same defect; variant 1 states the cause better, variant 2 protects the final full-file check |
| C-002 unreadable-file test | Variant 2 | Blocking (Decision) | The acceptance check must change; a correct line 99 does not make the line 104 check catch a wrong build |
| C-003 hidden doctor line | Variant 1 | Blocking (Decision) | A named required behaviour is false for a plain `doctor` run |
| C-004 coordinator tests | Variant 1 | Blocking (Decision) | The stated reason for an acceptance check is false: the fake `main.py` cannot fail from this change |
| C-005 cross mark | Variant 1 | Medium | `main.py:510` also prints "not found" and "already installed" (`install_skill.py:33,57`); no check guards that mark |
| C-006 stand-in name | Variant 1 | Medium | Real under-specification, but it fails loudly on the first run |
| C-007 omitted coverage row | Variant 2 found it | Note | Changes nothing in the plan |
| X-001 is the doctor change delivered | Variant 1 | Blocking (Decision) | Not delivered for a plain run; same finding as C-003 |
| X-002 Missing or Decision | Variant 2 | Blocking (Decision) | Nothing is absent in substance; a check is too weak |

## Shared assumptions

- A-001: QUALIFY. Task 1 adds four tests to the update file (plan lines 41-44): two are fixed in Task 2, the list test in Task 3, the import-path test in Task 5. So excluding those two names is right for the new tests. It also assumes every existing test in that file passes today and after the stub change; `checks.out` only counts them (32 collected) and neither card ran them.
- A-002: QUALIFY. Line 99 does require `passed` False for any unreadable file, so adding a file-only case closes the pass/fail gap. But line 99 is still wrong about where the message goes (details only, see C-003), so the new case must also assert that the message is in the warnings, which print without `--verbose`.

## Extra points

- E-1: Blocking (Decision). Same defect as C-003; count it once.
- E-2: Blocking (Decision). Source line 76 says "Every run and every test uses a temporary HOME"; plan line 22 exempts the full run. No write to the real home was shown, so not Safety; a search of the `conftest.py` files under `tests/` showed no suite-wide HOME setting.
- E-3: Medium. Source line 82 wants the changelog entry as its own last commit; plan line 29 only says it is written last, after taking in the development branch.
- E-4: Note. Plan line 22 defines how the prefix and the command combine; only the layout is in two places.
- E-5: Note. `install --list` does run the found `codegraph` binary for its version (`install_mcp.py:1061`), so plan line 36 "no real program" is worded too widely, but the source bans only `claude`. The unexplained use of existing test files is form only.
