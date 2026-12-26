# Diff Analysis: reviewer card comparison (plan review for issue 1766, part 07)

## Metadata

- Generated: 2026-12-26T04:50Z
- Variants compared: 2 (variant 1 = reviewer-1-card, persona analyzer; variant 2 = reviewer-2-card, persona qa)
- Total differences found: 15
- Categories: structural (1), content (9), contradictions (3), unique (5, listed for value; each is also a content row), shared assumptions (2 promoted)
- Paths: "plan" is `.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md`; "source" is `source.md` in the same folder. Code files are under `src/superclaude/cli/`.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Shape of the card | One deviation table (7 rows), then one numbered explanation with a fix per finding, an adherence summary, and notes on what was checked and what was not | A status table, an "In plain words" section, one deviation table (3 rows) whose cells hold the whole finding, an adherence summary and notes | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | The planned scaffold check (plan line 64) asks where the whole target path ends after following every link, while the write replaces the last directory entry (`init_lite.py:206`, `:233`) | F1, Blocking (Safety): a link entry inside `.claude/` that points out, or a `.claude/skills` that is itself a link, still gets written; fix: also check `path.parent`, add a test case, or state the uncovered layout in the plan and changelog | Not raised; its summary says the scaffold checks "have explicit delivery instructions" | High |
| C-002 | The reuse test (plan line 42) after a first install that already set the links and the "complete" mark | F2, Blocking (Decision): a reuse path that skips both required steps of source line 26 still passes; fix: delete `current` and set `complete` to false before the second run, assert both restored | Not raised | High |
| C-003 | Which files the new note names (plan lines 47-49, 110) | F3, Blocking (Decision): the existing test looks only for the header words and the guard test edits no file, so a note with no names, or with every kept file, passes; plan line 110 gives the guard as proof; fix: assert the list after the header holds exactly the edited file | Not raised | High |
| C-004 | "In a refused run nothing is written: no report file" (plan line 73) | F4, Blocking (Decision): no test and no by-hand listing asserts the report file is absent; a build that writes the report and then refuses passes; fix: assert `.dev/superclaude/context-audit.md` does not exist | Not raised | Medium (the first-pass card graded it Medium; its blind calibrator said it may be blocking) |
| C-005 | The receipt's `fresh` value on the reuse path (plan line 86) | F5, Medium: after an interrupted version upgrade the receipt holds `complete` false and `fresh` false; reuse leaves `fresh` false, so the previous version is deleted in the same run instead of one run later; fix: set `fresh` true when the receipt was not complete before | Not raised | Medium |
| C-006 | The by-hand check's home folder (plan lines 22, 69; source lines 69-74) | F6, Note: the home is empty, not the seeded one | F2, Blocking (Missing): a required preparation step is absent | Medium (same defect, opposite grades) |
| C-007 | Line numbers of the templates "Skipped" block (plan line 103) | F7, Note: lines 100-105, not 101-106 | Not raised | Low |
| C-008 | Home folder of each test (plan line 22; source line 61) | Not raised; its summary counts the 9 safety rules among 14 fully adherent units | F1, Blocking (Missing): the command prefix gives one shared temporary home made with `mktemp`, not a home under each test's temporary folder, and no task supplies one for the scaffold or kept-file tests | Medium |
| C-009 | "no test reads or writes outside `tmp_path`" (plan line 52) | Not raised | F3, Blocking (Decision): the kept-file tests call the real installers, which read the shipped package files, so the criterion cannot pass as written | Medium |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the unseeded by-hand home | "Note: the by-hand test home is empty, not pre-filled as the source says" | "Blocking (Missing): ... The manual evidence therefore omits a required preparation step." | Medium |
| X-002 | Are the source's safety rules for test homes delivered? | "Spec units audited: 18 (3 rules, 2 acceptance checks, 4 tests, 9 safety rules). Fully adherent: 14", with no finding on test homes | "Two source requirements remain incompletely delivered: per-test home isolation and the seeded manual-check home." | Medium |
| X-003 | Are the three product changes and their checks delivered? | Four blocking findings on the scaffold check, the reuse test, the note test and the report-file check | "The scaffold checks, verified-copy reuse, broken-copy download guard, missing notes, and changelog work otherwise have explicit delivery instructions." | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | The two folder layouts the scaffold check misses (C-001) | High |
| U-002 | 1 | The three checks that cannot fail for a required behaviour (C-002, C-003, C-004) | High |
| U-003 | 1 | The early deletion of the previous codegraph version (C-005) and the line numbers (C-007) | Medium |
| U-004 | 2 | The acceptance criterion that cannot pass as written (C-009) | Medium |
| U-005 | 2 | The per-test home reading of source line 61 (C-008) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-000 | Both cards' notes | The pass and fail predictions of plan line 53 are right although nothing was run | STATED (variant 1: "nothing was run, so the pass and fail predictions come from reading the code"; variant 2: "Nothing was edited or executed") | No |
| A-001 | C-002, C-005 (neither card questions the rule of source line 26) | A recorded version folder whose program prints the pinned version is a whole, trustworthy copy, so reusing it needs no integrity check; state: what the receipt and the folder hold after an interrupted run, and the guard that decides reuse. | UNSTATED | Yes |
| A-002 | C-002, C-003, C-004, C-009 (both cards grade such defects blocking) | A check in the plan that cannot fail for a behaviour the source requires, or cannot pass as written, is a blocking defect under the "Decision" clause of the review rule, not a Medium weakness. Boundary: where a weak check stops being a blocking defect. | UNSTATED | Yes |

| # | Assumption | Impact | Status |
|---|---|---|---|
| A-001 | "Prints the pinned version" is enough to trust a recorded folder | Decides whether the reuse rule itself needs a change and how C-005 is repaired | To debate |
| A-002 | A check that cannot fail (or cannot pass) blocks | Decides the grade of four findings and therefore the repair route | To debate |

## Extra points handed to the debate (not from either card)

From the blind calibration of the first-pass card (`artifacts/tier_decision.yaml`, `calibrator_missed`) and from the first-pass card itself (`reflection-card.yaml`):

- E-1: the grade of the missing report-file assertion: the same defect as C-004; the calibrator says it may be blocking.
- E-2: whether reusing a recorded codegraph folder skips an integrity check that a fresh download gets (the archive's SHA-256 at `install_codegraph.py:328-330`). Same subject as A-001.
- E-3: what the receipt says after a reuse, and whether steps an incomplete run missed are redone. Same subject as C-002 and C-005.
- E-4: whether the command's other write, the report file, can also lead into `.claude/` through a link.
- E-5: other link shapes: the target file itself a link, a broken link, a link into the home `.claude`; whether all targets are checked before any is written. Overlaps C-001.
- E-6: whether the new notes break tests that expect exact output.
- E-7: first-pass card F3: a `--dry-run --scaffold` run is left unchecked on purpose (plan line 64), so a dry run may report success where the real run refuses.
- E-8: first-pass card F4: a link put in place between the check and the write is not caught; the source asks only for a check before writing.

## Orchestrator observations given to both sides (read in the code at head 753b36196)

- O1: `init_lite.py:206` resolves the whole target path; `:233` (`os.replace`) replaces the last path entry itself; `:276` skips a target that exists (following links) unless `--force` is given.
- O2: `_write_report` (`init_lite.py:247-251`) already refuses a protected report path with the same helper, so it has the same limit as C-001.
- O3: the three test files: `tests/cli/test_init_lite.py` passes `--project-root <tmp_path>`; `tests/cli/test_install_codegraph.py` has the autouse fixture `box` (`:65-79`) that sets `HOME` and `PATH` to folders under `tmp_path`; `tests/cli/test_install_keep.py` passes each installer a target under `tmp_path` (`:302`, `:311`, `:322`). `install_agents.py:29`, `install_templates.py:47` and `install_core.py:53` read the home folder only when no target is given.
- O4: `install_codegraph.py`: `complete=False` is written at `:343` (download path only), `complete=True, fresh=True` at `:352`; `prune_old_versions` (`:368-399`) returns early while `fresh` is true and clears it. The existing branch for a folder that is not listed (`:296-301`) already reuses a folder on "prints the pinned version" alone.
- O5: the kept-file note of the core installer (`install_core.py:117-121`) is followed by one `   - <name>` line per differing file; in a plain install no "Saved" or "Failed" block follows it.
- Nobody ran a test.

## Summary

- Total structural differences: 1
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, X-003
- Similarity check: the cards share one finding of ten (C-006) and grade it differently, far above the 10% threshold, so the debate runs.
