# Refactoring Plan: merged verdict for the plan review of issue 1766, part 07

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 11. Rejected: 7. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `../merged-verdict.yaml` (one level above this folder), in the shape of the merged verdict of the previous run: `.dev/tasks/archive/TASK-WF-plan06UpdateList-20261225-233416/artifacts/reflect-1/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md`; "source" means `source.md` beside it; "init_lite" means `src/superclaude/cli/init_lite.py`; "codegraph installer" means `src/superclaude/cli/install_codegraph.py`; "keep tests" means `tests/cli/test_install_keep.py`.
- Verdict of the merged list: FAIL (six blocking findings, three Medium, two Notes). Convergence 1.0 (15 of 15 diff points; 7 of 7 probe items settled in Round 3).
- Nobody ran a test or the proposed helper: every pass and fail prediction in the fixes below comes from reading the code. The rebuilt plan must say so for the helper.

## Planned Changes

### Change 1: keep base F1 (the scaffold check can still let a write into `.claude/` through) as blocking, with a new fix and probe items INV-001, INV-002 and INV-007 in it

- Source: base F1. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Safety). Affected action: `superclaude init-lite --scaffold`, with `--force` or when the entry is a broken link, replaces an entry inside the project's `.claude/` (init_lite line 206 resolves the whole target path, line 233 replaces the last entry itself, lines 276-278 write over an existing file under `--force`). `blocking_flag_correct: true`.
- Rationale: C-001 (95%), conceded by the Variant 2 advocate in both rounds. The base card's own fix (the same check on `path.parent`) closes one of two layouts; the second rebuttal's helper closes both (judge's choice, scoring-matrix.md). Round 3, both advocates: the four test cases must hold a chain of two relative links (INV-001), an existing user file under `--force` (INV-002) and folders in the record (INV-007), or a wrong build passes.
- recommended_fix:
  - Plan line 64: a scaffold target is refused when `_is_protected_context_path` is true for it, or when a new private helper `_leads_into_claude(root, target.parent)` is true. The helper sits beside the unchanged `_is_protected_context_path`, follows the folder path one link at a time (absolute and relative links, `..` parts, at most 40 links, a loop is refused) and returns true as soon as a path on the way lies under `root/.claude`, so a path that enters `.claude/` is refused even when a later link leads out again. The helper's code is in `round2-variant-2.md` (section "C-001"); it is untested and the plan must say so.
  - Plan line 38: the test has four cases, all from `_make_project(tmp_path)`. "project-guidance": `.dev/superclaude/project-guidance` is a link to `.claude/skills`. "refs": `project-guidance/` is a real folder and `refs` in it links to `.claude/skills`. "entry-link": `project-guidance/` is real, `refs` links to `.claude/skills/x`, and `.claude/skills/x/README.md` is a link to the missing `tmp_path / "missing.md"`. "linked-skill": `project-guidance` is the relative link `../alias`, `.dev/alias` is the relative link `../.claude/skills/x`, `.claude/skills/x` links to `tmp_path / "shared-x"`, `shared-x/SKILL.md` holds user text, and the run adds `--force`. Each case records every path under `.claude/`, folders included, with the bytes of each file (`None` for anything else; follow no link out), then runs the command. It asserts: exit code 1; the output holds `Refusing to write` and `are read-only`; the record is unchanged; no output line starts with `Scaffold: `; `.dev/superclaude/context-audit.md` does not exist (Change 4). The first three cases also assert that neither `SKILL.md` nor `refs/README.md` exists under `project-guidance`; "entry-link" that `README.md` is still a link; "linked-skill" instead that `shared-x` holds only `SKILL.md`, with the same bytes.
  - Plan lines 53 and 72: "both cases" becomes "all four cases". Plan line 54: "the five failing cases" becomes "the seven failing cases".
  - Plan lines 15, 28 and 124 (Goal, Constraints, changelog bullet): state the limit: a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to, is not checked.
- Risk: Low for the review output. For the build: the helper is new code on a safety path; the four cases are its only check.

### Change 2: keep base F2 (the reuse test cannot fail for the links and the complete mark) as blocking, with probe item INV-004 in the fix

- Source: base F2. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Decision): the test of plan line 42, which Task 3's acceptance rests on, passes on a reuse path that sets no link, writes no pointer and marks nothing, against source line 26. `blocking_flag_correct: true`.
- Rationale: C-002 (95%). The first install already sets `current` and `complete` (codegraph installer lines 351-353). Second rebuttal: the pointer file is also unchecked. Round 3, both advocates: the command link `~/.local/bin/codegraph` is the user's in every call, so no call shows it is set again (INV-004); that call must be the last, because discovery returns early once the link is good (lines 273-278).
- recommended_fix: Replace the text of plan line 42 after "a first `cg.acquire(run)` succeeds with one download." with: "Then delete `~/.codegraph/current` and `cg.pointer_path()`, and rewrite the receipt with `complete` false and `fresh` false. A second `cg.acquire(run)` succeeds; `len(urls)` is still 1; the returned launcher is `(vdir(box.home) / "bin/codegraph").resolve()`; the user's link still points at the other stub; `complete` and `fresh` are true in the receipt; `current` points at the version folder again; the pointer file holds the launcher path. A third call with nothing changed leaves `fresh` true. Last, set `fresh` false in the receipt, delete `~/.local/bin/codegraph` and call a fourth time: `len(urls)` is still 1, `fresh` is still false, and that link points at the version folder's `bin/codegraph`. Keep this order: once that link exists, a later call never reaches the reuse path." (The `fresh` parts belong to Change 5.)
- Risk: Low. The test still fails on today's code: the second call downloads again and `len(urls)` is 2.

### Change 3: keep base F3 (the names under the new note are untested) as blocking, with probe item INV-003 in the fix

- Source: base F3. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Decision): plan line 110 offers the guard test as proof that unchanged files are not named, and the guard edits no file; no check reads the names (keep tests lines 432-434 look only for the header words). A build that names nothing, or every skipped file, passes, against plan line 15. `blocking_flag_correct: true`.
- Rationale: C-003 (95%). Round 3: with one edited file a build that names only the first differing file still passes, so two files are edited (INV-003). The count text is the second advocate's, which cannot match 12.
- recommended_fix:
  - Plan line 47, add: "In `test_plain_install_keeps_the_edit_and_makes_no_backup`, set `other = row.victims(target)[-1]` and call `_edit(other)` before the plain install. When `row.kept_note`, also assert (with `from itertools import takewhile`): `after = message.split("differ from this version", 1)[1].splitlines()[1:]`, `list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - {row.key(f, target)}" for f in (victim, other)]`, and `"  2 kept " in message`."
  - Plan line 49: "Nothing else in the file changes." becomes "The only other changes are that second edit, those assertions, their import and the home fixture of the Constraints section."
  - Plan line 110: "A kept file that equals the shipped one is not named: the list under the note holds exactly the two edited files in all three rows, the count says 2, and the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass."
- Risk: Low. The core row still passes on today's code; the agents and templates rows still fail.

### Change 4: keep base F4 (no check that the report file is absent after a refusal) as blocking, merged with the first-pass card F1

- Source: base F4; the first-pass card F1 and extra point E-1 are the same defect (counted once, `merged_with`).
- Grade after the debate: Blocking (Decision): plan line 73 requires "no report file" and neither the test nor the by-hand listing looks; a build that keeps today's order (report first, init_lite lines 354-359) and refuses inside the scaffold step passes everything, against source line 25. `blocking_flag_correct: true`. The base card's sentence that the review rule names such a check is dropped (no such wording; conceded).
- recommended_fix: Plan line 38: the test asserts that `.dev/superclaude/context-audit.md` does not exist (in the wording of Change 1). Plan line 69: "A listing of the files under the scratch project's `.claude/` and `.dev/superclaude/` before and after the run is added to the summary." Plan line 74: the by-hand summary shows the same file lists under both folders before and after.
- Risk: Low.

### Change 5: raise base F5 (the `fresh` mark after an interrupted upgrade) from Medium to blocking, with probe item INV-005 in the fix

- Source: base F5 (blocking false in the card).
- Grade after the debate: Blocking (Decision), raised by both Round 2 advocates: plan line 86 states the behaviour ("The receipt's `fresh` value is left as it is"), and following it deletes the previous version in the same run after an upgrade that stopped before its last receipt write (codegraph installer lines 343 and 375-380). `blocking_flag_correct: false` (the card said Medium). The window is narrow: it needs a run that stopped before the command link moved, or a link the user owns (conceded by the base card's advocate).
- recommended_fix: Plan line 86, last sentence: "When the receipt as read was not `complete` (an earlier run stopped part way), `fresh` is set to true, so the previous version is kept one more run, as after a download; otherwise `fresh` is left as it is." The test of Change 2 checks all three: not complete gives true, a true mark stays true, a false mark stays false.
- Risk: Low.

### Change 6: add reviewer-2-card F3 (the criterion of plan line 52 cannot pass) as blocking

- Source: reviewer-2-card F3. Not raised by the base card (conceded by its advocate).
- Grade after the debate: Blocking (Decision): Task 1's criterion "no test reads or writes outside `tmp_path`" cannot be met: the kept-file tests run the real installers, which read the shipped package files (`src/superclaude/cli/install_agents.py:31-39`, `:70-71`), and an existing test reads repository files. `blocking_flag_correct: true`.
- recommended_fix: Plan line 52: "no test writes outside `tmp_path` or reads the user's real home folder (reading shipped package files and repository files is allowed), and none uses the network."
- Risk: Low.

### Change 7: merge base F6 and reviewer-2-card F2 (the by-hand home is empty) as Medium

- Source: base F6 (a Note there) and reviewer-2-card F2 (Blocking (Missing) there); also the first-pass card F2. One defect, counted once.
- Grade after the debate: Medium (C-006 and X-001, 90%): source lines 69-74 name the seeded throwaway home for by-hand checks; init_lite reads no home folder, so no result changes. `blocking_flag_correct`: false for reviewer-2-card.
- recommended_fix: Plan line 69: the by-hand command's `HOME` is the seeded throwaway home of source lines 69-74 (with its `settings.json` and `hooks/mine.sh`), made before the run; the command prefix of plan line 22 keeps its other parts.
- Risk: Low.

### Change 8: add reviewer-2-card F1 (one temporary home for the whole run, not one per test) as Medium

- Source: reviewer-2-card F1 (Blocking (Missing) there).
- Grade after the debate: Medium (C-008, 88%): source line 61 asks for a home under each test's temporary folder; the installers read the home only when no target is given and the tests pass targets, so no real home is touched. `blocking_flag_correct: false`.
- recommended_fix: Plan line 22: "Every test uses a home under pytest's `tmp_path`" names how: `tests/cli/test_install_codegraph.py` has the fixture `box`; `tests/cli/test_init_lite.py` and `tests/cli/test_install_keep.py` each gain an autouse fixture that runs `monkeypatch.setenv("HOME", str(tmp_path / "home"))`. Task 1 names the fixture after plan line 34.
- Risk: Low. The fault-finder checked the fixture against the existing tests of both files and `tests/conftest.py` (probe, "Checked with no finding").

### Change 9: add probe item INV-006 (no test shows the new check stays off without `--scaffold`) as Medium

- Source: the fault-finder; accepted by both Round 3 advocates as a separate Medium.
- recommended_fix: Plan line 38, last sentence: "Last, in case "project-guidance", the same command without `--scaffold` exits 0 and writes the report."
- Risk: Low.

### Change 10: keep base F7 (line numbers of the templates block) as a Note

- Source: base F7. recommended_fix: plan line 103: `:101-106` becomes `:100-105`.

### Change 11: add the first-pass card F3 (a dry run is not checked) as a Note with no change

- Source: the first-pass card F3 (extra point E-7). Both Round 1 advocates: a Note at most; a dry run writes nothing (init_lite lines 348-352) and plan line 64 says it is unchecked. No change to the plan.

## Changes Not Being Made

1. The base card's fix for F1 (run the same check on `path.parent`): closes one of two layouts; replaced by the helper (Change 1).
2. The first rebuttal's fix for C-001 (compare the target's folder with `.claude/skills` as a special case): a single linked skill folder passes it and a user's `SKILL.md` can be replaced (second rebuttal, section "C-001").
3. reviewer-2-card's grade Blocking (Missing) for its F1 and F2: both Medium (Changes 7 and 8); conceded by its advocate.
4. The base card's grade Note for F6 and Medium for F5: Medium and Blocking (Changes 7 and 5).
5. A checksum when a recorded folder is reused (extra point E-2, shared assumption A-001): the source's rule is the version check (source line 26); folders that are not listed are already trusted the same way.
6. A check against a link put in place between the check and the write (extra point E-8, first-pass card F4): source line 25 asks only for a check before writing.
7. Extra point E-4 (the report write can also lead into `.claude/` through a link): real, Medium, older than this plan and outside it. It is not a finding on the plan; it goes on the follow-up list for the coordinator.

## Probe follow-ups

- INV-001 to INV-007: in Changes 1, 2, 3, 5 and 9 as named there. INV-008 to INV-013 were returned as addressed; no change.
- INV-008: on Python 3.10 to 3.12 a link loop makes the older check raise before the helper runs, so the user sees a traceback instead of the refusal; nothing is written. No change; listed for the builder.
