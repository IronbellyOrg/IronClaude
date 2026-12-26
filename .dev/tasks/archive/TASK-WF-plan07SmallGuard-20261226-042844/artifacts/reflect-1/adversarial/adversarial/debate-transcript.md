# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe) and one more round (Round 3) for the probe's unaddressed items
- Convergence achieved: 100% of diff points (15 of 15) and 7 of 7 probe items settled, status CONVERGED (no HIGH unaddressed item left)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). Every helper session's record shows claude-sonnet-5-6.
- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up message to a helper session is refused by the launch-level guard).
- Nobody ran a test or the proposed helper; every pass and fail prediction comes from reading the code.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)

### Round 1 statement: advocate for variant 1 (reviewer-1-card, analyzer)

Short names: "plan" and "source" are the two files in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/`. Code files are in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/`, test files in `.../issue-1766/tests/cli/`.

#### Position summary
Variant 1 found the defects that change what gets built or what gets accepted: one hole in the scaffold guard and three checks that pass a wrong build. Variant 2 missed all four, but it is right on one criterion that cannot pass and on two setup gaps.

#### Steelman of the other variant
An executor follows the plan's steps and is judged on its criteria. A criterion that cannot pass, or a setup step the source names and the plan drops, is a defect even when the product code is right. Variant 2 checked the source's safety rules literally and caught gaps that my card counted as met.

#### Strengths claimed
1. **The guard has a real hole.** The check follows the last link (`init_lite.py:206`). The write replaces that entry instead (`:233`). If `refs` links into `.claude/skills/x` and `README.md` there links outside, the check passes. With `--force`, or with a broken link, the file inside `.claude/` is replaced.
2. **A second layout also gets through.** If `.claude/skills` is itself a link to a shared folder, the target resolves outside `.claude/` and is allowed (`:213-218`). So plan line 124 and source line 15 would claim more than is true.
3. **The reuse test cannot fail on two required steps.** The first install already sets `current` and `complete` (`install_codegraph.py:351-353`). A reuse path that only returns success passes every assertion on plan line 42. Source line 26 requires both steps.
4. **The note's file names are untested.** `test_install_keep.py:432` looks only for the header words. A build that names nothing, or every skipped file once one differs, passes. So the proof given on plan line 110 is false.
5. **"No report file" is unchecked.** Plan line 73 requires it. Neither the test (line 38) nor the by-hand listing looks. Writing the report and then refusing passes everything.

#### Weaknesses identified in the other variant
1. It says the scaffold checks have "explicit delivery instructions". That shows a task exists, not that the check is correct.
2. It says every source test has a task. It never asks whether those tests can fail.
3. It misses the early deletion of the old codegraph version.
4. Its two "Blocking (Missing)" findings overgrade. The real home is protected by the command prefix (plan line 22) and explicit targets (`test_install_keep.py:302-322`). `init_lite.py` never reads the home folder (searched).

#### Concessions
- Variant 2 is right that "no test reads outside `tmp_path`" (plan line 52) cannot pass. My card missed it. An existing test also reads `.dev/` files in the repo (`test_install_codegraph.py:132-138`).
- My Note for the empty by-hand home was too low. A dropped step is more than a form defect.
- My card counted all safety rules as met. The per-test home rule (source line 61) is not met to the letter.
- My early-deletion scenario was too wide. If `~/.local/bin/codegraph` already points at the new folder, the code returns early (`install_codegraph.py:273-278`). It holds only if the run stopped before that link moved, or the user owns the link.
- The path check I proposed (`path.parent`) fixes only the first layout.
- My card said the review rule names a missing "no output written" check as blocking. I found no such wording in the rule or brief. The grade stands on the acceptance-check clause.
- Nobody ran a test.

#### Position per diff point
- S-001 (card shape): variant 1 is clearer; no finding about the plan.
- C-001 (guard hole): variant 1; Blocking (Safety).
- C-002 (reuse test): variant 1; Blocking (Decision).
- C-003 (names in the note): variant 1; Blocking (Decision).
- C-004 (report file check): variant 1; Blocking (Decision).
- C-005 (early deletion): variant 1; Medium. A strict reading of "changes a named decision" (plan line 86) would block. I hold Medium: no source rule rests on it and the loss is one re-downloadable folder, one run early.
- C-006 (by-hand home): neither; Medium.
- C-007 (line numbers, really 100-105): variant 1; Note.
- C-008 (per-test home): variant 2 finds it; Medium, not Blocking.
- C-009 (criterion cannot pass): variant 2; Blocking (Decision).
- X-001 (grade of by-hand home): neither; Medium.
- X-002 (safety rules delivered): variant 2 is right that two are not met to the letter; both Medium.
- X-003 (changes and checks delivered): variant 1; the findings above stand.

#### Shared assumptions
- A-001: QUALIFY. A folder the installer renamed into place after the version check (`install_codegraph.py:328-350`) was whole at install time. This does not cover later damage. Source line 26 chooses the version check as the test.
- A-002: QUALIFY. A weak or impossible check blocks when the plan relies on it for a required behaviour, and a wrong build would pass or a right build would fail. Checks of wording or of unrequired behaviour do not block.

#### Extra points
- E-1 (grade of report check): real, same as C-004; Blocking (Decision), count once.
- E-2 (no checksum on reuse): no finding. The checksum covers the archive, which is deleted (`:357`). The source asks for the version check.
- E-3 (receipt after reuse): no separate finding; covered by C-002 and C-005.
- E-4 (report path into `.claude/`): real, older limit; Medium. Linked folders are already refused; only the linked-file case of C-001 remains.
- E-5 (other link shapes): no new project `.claude/` defect beyond C-001. Both targets are checked first (plan line 64). The home `.claude` is outside the source's scope.
- E-6 (exact-output tests): no finding. A search of the tests found none that the new note would break.
- E-7 (dry run): Note at most. It writes nothing (`init_lite.py:348-352`) and the plan says it is unchecked.
- E-8 (link added between check and write): no finding. Source line 25 asks only for a check before writing.

### Variant 2 Advocate (reviewer-2-card, sonnet)

### Round 1 statement: advocate for variant 2 (reviewer-2-card, qa)

#### Position summary
Variant 2 found two things the other card missed: a pass condition that no build can literally meet, and test homes that are not set up per test. It also missed the more serious faults: a gap in the scaffold safety check and three checks that a wrong build would pass, so variant 1 is the stronger card and variant 2's verdict of FAIL stands for partly the wrong reasons.

#### Steelman of the other variant
- Variant 1 compared the check with the write. The check follows the final link (`init_lite.py:206`), but the write replaces the link itself (`:233`).
- It asked of each test whether a wrong build could still pass it, and found three where it could.
- These faults could let a broken product ship. None of variant 2's findings could.

#### Strengths claimed
1. The pass condition "no test reads or writes outside `tmp_path`" (plan:52) cannot be met. The required tests run the real installer, which reads and copies the shipped files (`install_agents.py:31`, `:71`; `test_install_keep.py:384-388`). Only variant 2 saw this.
2. The plan says "Every test uses a home under pytest's `tmp_path`" (plan:22), then supplies one shared `mktemp` home. `test_install_keep.py` sets no home, and `tests/conftest.py:175-210` redirects only a memory folder. The source asks for a per-test home (source.md:61).
3. Variant 2 saw that the by-hand home lacks the seeded files (source.md:69-74) and that the coverage matrix records only the introductory sentence.

#### Weaknesses identified in the other variant
1. It missed the impossible pass condition (plan:52).
2. It counted the safety rules as met and raised nothing on per-test homes.
3. It graded the dropped seeding step as form only. A named setup step is substance, though minor.
4. It graded the early deletion of the old codegraph version Medium, although fixing it changes a decision the plan states outright (plan:86).
5. It overstates the window for that deletion. After the first link change (`install_codegraph.py:351`), discovery normally finds the new copy and the reuse path is not reached. The full span to line 353 applies only when the user owns that link.
6. Its proposed parent-folder check leaves the linked `.claude/skills` layout open, as it admits itself.

#### Concessions
- Variant 2 missed the scaffold gap, both weak note and reuse tests, the missing report-file check and the early deletion.
- Its sentence that the scaffold, reuse and note work "have explicit delivery instructions" was too generous.
- Its by-hand home finding is overgraded. `init_lite.py` never reads the home folder, so the seeded files cannot change the result.
- Its per-test home finding is overgraded, and it applies only to the scaffold and kept-file tests. The codegraph tests already get a per-test home (`test_install_codegraph.py:64-70`).
- Its card says "Blocking" in the text and "MEDIUM" in the severity column of the same rows.
- I ran nothing. All pass and fail predictions come from reading the code.

#### Position per diff point
- S-001 (card shape): no finding.
- C-001 (scaffold link gap): variant 1 is right. Blocking (Safety): the command can still write inside `.claude/`, against source.md:15.
- C-002 (reuse test): variant 1 is right. Blocking (Decision): the first install already set `current` and "complete", so those assertions cannot fail.
- C-003 (names in the new note): variant 1 is right. Blocking (Decision): plan:110 cites a test that edits nothing as proof that unchanged files are not named.
- C-004 (no report file when refused): variant 1 is right. Blocking (Decision): a build that writes the report and then refuses passes plan:38.
- C-005 (old version deleted a run early): variant 1 is right on substance. Blocking (Decision), not Medium: plan:86 names the choice. The window is narrow.
- C-006 (unseeded by-hand home): neither grade is right. Medium.
- C-007 (line numbers): variant 1 is right. Note: the block is `install_templates.py:100-105`.
- C-008 (per-test home): variant 2 is right that it is real. Medium, not Blocking: the real home is still protected.
- C-009 (impossible pass condition): variant 2 is right. Blocking (Decision): a literal per-task check would fail Task 1. The fix is one sentence.
- X-001 (grade of the unseeded home): Medium.
- X-002 (are the test-home rules delivered): variant 2 is right that they are not fully delivered. Medium.
- X-003 (are the changes and checks delivered): variant 1 is right.

#### Shared assumptions
- A-001 (a recorded folder that prints the pinned version is trustworthy): QUALIFY. It is whole when created, because a checksum-verified unpack is moved into place in one rename (`install_codegraph.py:328-350`). Later damage that still prints the version is not detected, which the source accepts (source.md:26).
- A-002 (a check that cannot fail or pass is blocking): QUALIFY. It blocks when the plan offers it as acceptance or proof of a stated behaviour, and a wrong build would pass or a right build would fail. A wish for extra coverage does not block.

#### Extra points
- E-1 (grade of the report-file check): real, same defect as C-004, Blocking (Decision). Count it once.
- E-2 (reuse skips the checksum): not a plan defect. The source asks for the version check, and unlisted folders are already trusted the same way (`:296-301`).
- E-3 (receipt after reuse): no separate defect. The missed flag is C-005 and the weak test is C-002.
- E-4 (report file through a link): real but narrow. It needs a link inside `.claude/` pointing out that is also broken or carries the report marker. Medium, follow-up: the behavior predates this plan.
- E-5 (other link shapes): no further defect beyond C-001. Links into `.claude/` are refused, and plan:64 checks all targets before writing. The home `.claude` is out of scope.
- E-6 (new notes break exact output): no defect found. Notes appear only for differing files, and I saw no exact-message assertion in the installer tests I searched.
- E-7 (dry run unchecked): not a plan defect. A dry run writes nothing.
- E-8 (link swapped between check and write): not a plan defect. The source asks only for a check before writing.

Files are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`; the plan is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md`.

## Round 2: Rebuttals

### Variant 1 Rebuttal (fresh advocate, sonnet)

### Round 2 rebuttal: advocate for variant 1 (reviewer-1-card, analyzer)

#### Response to criticisms
1. **Missed the criterion that cannot pass (plan line 52).** Conceded. The kept-file tests read shipped package files, and `test_install_codegraph.py:132-139` reads repository files under `.dev/`.
2. **Counted the safety rules as met.** Conceded. The per-test home rule and the seeded by-hand home are not met. My "14 fully adherent" count was wrong.
3. **Graded the dropped seeding step as form only.** Conceded: it is Medium. It does not block, because `init_lite.py` never reads the home folder (searched), so the seeded files cannot change the result.
4. **Graded the early deletion Medium.** Conceded. See C-005.
5. **Overstated the window.** Partly conceded. A plain stop reaches the reuse path only before the `~/.local/bin` link moves, or at any point up to line 353 when the user owns that link. But a crash is not the only way in: a failed link write leaves the same state (`install_codegraph.py:354-355`).
6. **Parent-folder check leaves linked `.claude/skills` open.** Conceded. One more comparison closes it (repair below).

#### C-005: grade and reason
**Blocking (Decision).** The sequence on an upgrade:
1. `discover` sees only the old version (`install_codegraph.py:273`). The new folder is not listed (`:295`). The code downloads it, writes `complete=False` (`:343-346`) and renames it into place (`:350`). `fresh` is not touched, so it is still False if an earlier prune cleared it (`:377-378`).
2. The run stops, or `_flip_links` raises, before the `~/.local/bin` link moves (`:351`).
3. Next run: `discover` still sees the old version. The new reuse path sets the links and `complete=True`, and leaves `fresh=False`.
4. `install_codegraph_mcp` replaces the old registration (`install_mcp.py:984-1002`) and calls `_prune` (`:1003`).
5. `prune_old_versions` does not return early (`install_codegraph.py:375-380`). Nothing points into the old folder, so it is deleted (`:399`).

**Lost:** the previous version folder under `~/.codegraph/versions/`, which the installer owns. No user data. A session still running from it loses its files; I did not check whether that breaks the running server. Today's code downloads again, sets `fresh=True` and keeps the old folder one more run.

**What rests on it:** nothing in the source; source line 26 names only the links and `complete`. But the plan states the choice outright (line 86), and the code promises "keeps its predecessor for one run" (`:371-372`). Correcting line 86 changes a named decision and an outcome. A small loss does not change the grade.

#### Updated assessment of the other variant
It is right on C-009, and on C-006 and C-008 at Medium. It was right that C-005 blocks, a point it raised in Round 1 and not on its card. Its card missed the guard hole and all three checks that a wrong build would pass.

#### New evidence
- A failed link write (for example, `~/.local/bin` not writable) leads into C-005 once the user fixes it, with no crash needed.
- `test_install_codegraph.py` never mentions `fresh`. The upgrade test (`:312-330`) covers only an uninterrupted upgrade.
- A single skill folder linked out of `.claude/skills` is a further layout that the small guard does not cover.

#### Repair text
**C-001, line 64.** Replace "are checked with `_is_protected_context_path` (`:200-218`), which resolves links. When one is protected," with:
> are checked. A target is refused when `_is_protected_context_path` (`:200-218`, which resolves links) is true for the target or for `target.parent` (the folder `_atomic_write`, `:229-233`, really writes in), or when `target.parent.resolve()` lies inside `(root / ".claude" / "skills").resolve()` (this covers `.claude/skills` being itself a link out of the project). Not covered: a link deeper in `.claude/` (one linked skill folder, or a linked `.claude/commands` or `.claude/agents`) that leads outside it. When a target is refused,

**Line 38.** Change "two cases" to "four cases" and add:
> Case "entry-link": `project-guidance` is a real folder, `refs` links to `.claude/skills/x`, and `.claude/skills/x/README.md` is a link to `tmp_path / "missing.md"`, which does not exist; it also asserts that `README.md` is still a link. Case "linked-skills": `.claude/skills` is moved to `tmp_path / "shared"` and replaced by a link to it, and `project-guidance` links to `.claude/skills`; it also asserts that `shared/` gained no `SKILL.md` and no `refs`.

**Lines 53 and 72:** change "both cases" to "all four cases". **Lines 15 and 124:** add "Links deeper inside `.claude/` that point out of it are not checked." **Line 28:** add the same to "what was not checked", because source line 15 reads wider than this.

**C-002 and C-005, line 42.** After "succeeds with one download." add:
> Then delete `~/.codegraph/current` and rewrite the receipt with `complete` false and `fresh` false.

In the same line change "still points at the version folder" to "points at the version folder again, and `cg.read_receipt()["fresh"]` is true".

**C-005, line 86.** Replace "The receipt's `fresh` value is left as it is." with:
> When the receipt as read was not `complete` (an earlier run stopped part way), `fresh` is set to true, so the previous version is kept one more run, as after a download; otherwise `fresh` is left as it is.

**C-003, line 47.** Add:
> In `test_plain_install_keeps_the_edit_and_makes_no_backup`, when `row.kept_note` is true, also assert (with `from itertools import takewhile`): `after = message.split("differ from this version", 1)[1].splitlines()[1:]` and `assert list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - {row.key(victim, target)}"]`.

**Line 49:** replace "Nothing else in the file changes." with "The only other changes are that assertion, its import and the home fixture of the Constraints section." **Line 110:** replace the text after the colon with "the list under the note holds exactly the edited file in all three cases, and the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass."

**C-004, line 38,** add to the assertions: "`.dev/superclaude/context-audit.md` does not exist". **Lines 69 and 74:** add "and the summary shows that no `context-audit.md` was written".

**C-009, line 52.** Replace "no test reads or writes outside `tmp_path` and none uses the network" with:
> no test writes outside `tmp_path` or reads the user's real home folder (reading shipped package files and repository files is allowed), and none uses the network.

**C-006, line 69.** Add:
> The command's `HOME` is not the empty `$(mktemp -d)` of the prefix but the throwaway home of `source.md:69-74`, built first with those commands.

**C-008, line 22.** Add:
> `tests/cli/test_init_lite.py` and `tests/cli/test_install_keep.py` each gain an autouse fixture that runs `monkeypatch.setenv("HOME", str(tmp_path / "home"))`; the codegraph tests already have `box`.

#### Final position per open point
- **C-005:** Blocking (Decision). I withdraw Medium.
- **E-4:** Medium follow-up, not fixed in this plan: the report write can also go through a link inside `.claude/` (`init_lite.py:343`, `:354`), an older and narrow gap.

The smaller option for C-001 is to drop the `.claude/skills` comparison and only state that layout as not covered, which leaves a known write under `.claude/`. I ran no tests or commands; all pass and fail predictions come from reading the code.

### Variant 2 Rebuttal (fresh advocate, sonnet)

### Round 2 rebuttal: advocate for variant 2 (reviewer-2-card, qa)

#### Response to criticisms
1. **Missed four defects.** Conceded: the scaffold gap, the weak reuse and note tests, the missing report-file check and the early deletion.
2. **"Explicit delivery instructions".** Conceded. It showed only that tasks exist, not that their checks can fail.
3. **Two overgraded "Blocking (Missing)" findings.** Conceded, both are Medium. `init_lite.py` never reads the home folder, and the kept-file tests pass explicit targets.
4. **"Blocking" in the text, MEDIUM in the column.** Conceded, form only.

#### Updated assessment of the other variant
Variant 1 is right on C-001 to C-005. Its card's parent-folder fix is too narrow, and so is the first rebuttal's replacement.

#### Review of the first rebuttal's repair text

##### C-001, lines 64, 38, 53, 72, 15, 124, 28: reject
**(a) A wrong build passes all four proposed cases.** Take one linked skill folder: `.claude/skills/x` links to `shared-x`, and `project-guidance` links to `.claude/skills/x`. The full target and its parent both resolve to `shared-x`, which is not under `.claude/skills`, so the write is allowed. With `--force`, the user's `.claude/skills/x/SKILL.md` is replaced by scaffold text with no backup (`init_lite.py:276-278`, `:233`). That is data loss, so "state it as uncovered" is not enough.

Use one small helper beside the unchanged `_is_protected_context_path`:

```python
def _leads_into_claude(root: Path, folder: Path) -> bool:
    """True when following ``folder`` one link at a time touches ``root/.claude``."""
    claude = root / ".claude"
    here, todo, hops = Path(folder.anchor), list(folder.parts[1:]), 0
    while todo:
        part = todo.pop(0)
        here = here.parent if part == ".." else here / part
        if here.is_relative_to(claude):
            return True
        if here.is_symlink():
            hops += 1
            if hops > 40:  # link loop: refuse
                return True
            link = Path(os.readlink(here))
            todo = list(link.parts[1:] if link.is_absolute() else link.parts) + todo
            here = Path(link.anchor) if link.is_absolute() else here.parent
    return False
```

- **Line 64:** "A target is refused when `_is_protected_context_path` is true for it, or when `_leads_into_claude(root, target.parent)` is true. The helper follows the folder path one link at a time, so a path that enters `.claude/` is refused even when a later link leads out again."
- **Line 38, four cases:** "project-guidance", "refs", the rebuttal's "entry-link", and "linked-skill": "`.claude/skills/x` is a link to the empty folder `tmp_path / "shared-x"`, and `project-guidance` links to `.claude/skills/x`; it also asserts that `shared-x` stays empty."
- **Today's code:** all four fail. No target exists beforehand (the entry-link README points at a missing file), so `:276` skips nothing and a write happens.
- **Guards:** `test_scaffold_partial_failure_prints_written_file` still passes, since a plain-file `refs` is no link. The other scaffold tests have no links.
- **Lines 53 and 72:** "all four cases".
- **Line 54:** "five failing cases" must become "seven". The rebuttal missed this, so a right build would fail that check.
- **Lines 15, 124, 28:** "A link that points straight at an outside folder, which a link inside `.claude/` also points to, is not checked." The rebuttal's third comparison catches this for the whole skills folder and mine does not. It is not a link into `.claude/`.

##### C-002 and C-005, lines 42 and 86: accept, with two additions
**(b) The test still fails on today's code.** The user's link prints 1.5.0, so discovery finds nothing and the listed folder is downloaded again. `serve` accepts a second download, so `box` does not fail it. `len(urls)` becomes 2, which fails the test. `fresh` is true and `current` is restored, so the download count is what catches it. A right build passes: `current` is missing, so `_flip_links` recreates it.

- **A wrong build still passes:** one that sets `fresh` true on every reuse. Each prune then only clears the flag (`install_codegraph.py:377-380`), so old versions are never deleted on this setup. Add to line 42: "Then set `fresh` to false in the receipt and call `cg.acquire(run)` a third time: `len(urls)` is still 1 and `fresh` is still false."
- **So does a build that skips the pointer file,** which line 86 requires. The first install already wrote it. Add: "Delete `cg.pointer_path()` with `current`; after the second call it holds the launcher path."

##### C-003, lines 47, 49, 110: accept as written
The header is one line in `install_core.py:117-121`, and the blank line before the folder line ends the list. It still fails today on the first assertion for agents and templates, and core still passes.

##### C-004, lines 38, 69, 74: accept the test line, fix the by-hand line
The by-hand listing covers only `.claude/`, so it cannot show the report is absent. On line 69 use: "A listing of the files under the scratch project's `.claude/` and `.dev/superclaude/` before and after the run is added to the summary."

##### C-009, line 52, and C-006, line 69: accept as written
The bracket allowing repository reads matters, because this checkout sits under the real home.

##### C-008, lines 22 and 49: accept, but also name it in Task 1
**(c) The fixture is safe.** `init_lite.py` reads no home folder. The installers read `Path.home()` only inside functions (for example `install_agents.py:29`). `test_listings_ignore_backups` patches `Path.home` itself (`test_install_keep.py:569`). No existing test in these two files needs the real home. Setting the variable creates no folder, so no file listing changes.

A truthful sentence instead would be smaller, but would not meet source line 61 ("every test uses a temporary HOME under the test's temporary folder").

Line 52 says "no other change", and line 49's exception covers only the kept-file tests. Add after line 34: "`test_init_lite.py` and `test_install_keep.py` each gain the autouse HOME fixture of the Constraints section."

#### New evidence
- The single linked skill folder passes the rebuttal's check and can overwrite a user's `SKILL.md`.
- Line 54's failing count goes stale when cases are added.
- An always-true `fresh` passes the repaired reuse test and stops pruning.
- The pointer write on reuse is untested.

#### Final position per diff point
- **C-001:** Blocking (Safety). Agree on grade, disagree on repair.
- **C-002:** Blocking (Decision). Agree.
- **C-003:** Blocking (Decision). Agree.
- **C-004:** Blocking (Decision). Agree, count E-1 with it.
- **C-005:** Blocking (Decision). Agree.
- **C-006:** Medium. Agree.
- **C-007:** Note. Agree.
- **C-008:** Medium. Agree.
- **C-009:** Blocking (Decision). Agree.
- **E-4:** Medium follow-up outside this plan. Agree.

I ran no tests or commands. All pass and fail predictions come from reading the code, and the helper is untested.

## Round 2.5: Invariant Probe

13 items probed: 7 UNADDRESSED (3 HIGH, 2 MEDIUM, 2 LOW) and 6 ADDRESSED as the fault-finder returned them. Table in invariant-probe.md.

CONVERGENCE BLOCKED: 3 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002, INV-003
These invariant violations must be resolved before convergence can be declared.
Action taken: a further debate round (Round 3) on the seven unaddressed items.

## Round 3: The probe's unaddressed items

### Variant 1 Advocate (fresh advocate, sonnet)

I ran nothing, edited no file and sent no message. Everything below comes from reading. D and A are the two folders named in the brief. A "wrong build" means a faulty implementation that still passes the planned tests. All seven claims are true.

#### INV-001: ACCEPT
- All four agreed cases enter `.claude/` on the first link. A helper that reads each link only once passes them all, then writes through a two-link chain.
- The round 2 helper handles `..` correctly. It takes the parent of a folder whose earlier links are already followed.
- `.dev/alias` must sit at `<project>/.dev/alias`. `project-guidance -> ../alias` reaches it from `.dev/superclaude/`. `../.claude/skills/x` then reaches the skill from `.dev/`.
- No new case is needed. Change only "linked-skill". The other three keep full paths, so both link styles stay tested. Failing count stays seven.
- Grade: part of the scaffold-check blocker (C-001, safety).

#### INV-002: ACCEPT
- With `--force`, `init_lite.py:276` no longer skips an existing file, and `:278` replaces it. The test fails on today's code (exit 0, user text replaced) and passes on a right build.
- The proposed wording is right. "`shared-x` stays empty" and "`SKILL.md` does not exist" must be dropped for this case, or a right build fails.
- Grade: part of C-001 (safety).

#### INV-003: ACCEPT
- All three installers list skipped files in sorted order (`install_core.py:62`, `install_agents.py:38-55`, `install_templates.py:61-75`).
- The first and last files differ in all three rows. `templates/workflow` has 11 files, and core and agents have many.
- The count text `⚠️  2 kept` is safe: core prints it today (`install_core.py:117-121`), and plan lines 102-103 give the same start for agents and templates.
- The core row still passes on today's code. The agents and templates rows still fail.
- Grade: part of the note-names blocker (C-003).

#### INV-004: ACCEPT
- With `~/.local/bin/codegraph` deleted and `PATH` empty, discovery finds nothing (`install_codegraph.py:104-122`), so the call reaches the reuse path. `_flip_links` creates an absent link (`:255-263`).
- The order matters. Once that link exists, later calls find the copy through it and never reach the reuse path. So this step must be last.
- Grade: part of the weak-reuse-test blocker (C-002).

#### INV-005: ACCEPT, but move the step
- `fresh = not complete_as_read` passes the three agreed calls and clears a true mark.
- The proposed step is unsafe if it follows INV-004's "Last" step. The call returns at `:273-278` without touching the receipt, so it passes whatever the reuse code does.
- Simpler: right after the second call, call again with nothing changed. `fresh` is already true and must stay true.
- Grade: part of the `fresh` flag blocker (C-005).

#### INV-006: ACCEPT
- No test runs without `--scaffold` on a linked project. A build that checks on every run would block the plain audit.
- The added run passes every gate: the report path has no link in it.
- Grade: separate Medium. It over-refuses and loses nothing.

#### INV-007: ACCEPT
- In "project-guidance", a build that creates folders before refusing leaves an empty `.claude/skills/refs`. A files-only record misses it.
- Grade: a small addition inside C-001, no separate finding.

#### Final wording

**Line 38** (replace; includes the round 2 cases and report check):
> - `test_scaffold_refuses_a_link_into_the_claude_folder`, parametrized over four cases. All start from `_make_project(tmp_path)` (`:38`) and create `.dev/superclaude/`. Links use full paths unless said otherwise. "project-guidance": `.dev/superclaude/project-guidance` links to `.claude/skills`. "refs": `project-guidance/` is a real folder and `refs` in it links to `.claude/skills`. "entry-link": `project-guidance/` is a real folder, `.claude/skills/x/` is created, `refs` links to it, and `.claude/skills/x/README.md` links to the missing file `tmp_path / "missing.md"`. "linked-skill": `.claude/skills/x` links to `tmp_path / "shared-x"`, which holds a `SKILL.md` with user text; `project-guidance` is the relative link `../alias`; `.dev/alias` is the relative link `../.claude/skills/x`; this case adds `--force`. Each case records every file and folder under `.claude/` and the bytes of each file (following no link), then calls `runner.invoke(main, ["init-lite", "--context-optimized", "--project-root", str(tmp_path), "--scaffold"])`. It asserts: exit code 1; the output holds `Refusing to write` and `are read-only`; the record is unchanged; no output line starts with `Scaffold: `; `.dev/superclaude/context-audit.md` does not exist. In the first three cases neither `SKILL.md` nor `refs/README.md` exists under `project-guidance`, and "entry-link" also asserts that `README.md` is still a link. In "linked-skill", `shared-x` holds only `SKILL.md`, with unchanged bytes. Last, in "project-guidance" only, the same call without `--scaffold` exits 0 and writes the report.

**Line 42** (replace everything after "succeeds with one download."):
> Then delete `~/.codegraph/current` and `cg.pointer_path()`, and rewrite the receipt with `complete` false and `fresh` false. A second `cg.acquire(run)` succeeds; `len(urls)` is still 1; the returned launcher is `(vdir(box.home) / "bin/codegraph").resolve()`; the user's link still points at the other stub; `complete` and `fresh` are true; `current` points at the version folder again; the pointer file holds the launcher path. A third call with nothing changed leaves `fresh` true. Last, set `fresh` false in the receipt, delete `~/.local/bin/codegraph` and call a fourth time: `len(urls)` is still 1, `fresh` is still false, and that link points at the version folder's `bin/codegraph`. Keep this order: once that link exists, a later call never reaches the reuse path.

**Line 47** (add):
> In `test_plain_install_keeps_the_edit_and_makes_no_backup`, when `row.kept_note` is true, also edit `last = row.victims(target)[-1]` before the plain install, and assert (with `from itertools import takewhile`): `assert "⚠️  2 kept" in message`, `after = message.split("differ from this version", 1)[1].splitlines()[1:]` and `assert list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - {row.key(v, target)}" for v in (victim, last)]`.

**Line 49** (replace the last sentence):
> The only other changes are that second edit, those assertions, their import and the home fixture of the Constraints section.

**Line 110** (text after the colon):
> the list under the note holds exactly the two edited files in all three rows, the count says 2, and the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass.

**Lines 15, 28, 53, 54, 72, 86, 124:** no change beyond what round 2 agreed. The case and failing counts stay at four and seven.

Not checked: the round 2 link-following helper and these tests have never been run.

### Variant 2 Advocate (fresh advocate, sonnet)

I ran nothing and edited nothing. Every pass or fail prediction below comes from reading the code.
I = /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli ; T = /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli

INV-001: ACCEPT (scaffold check, link chains)
- True. All four agreed cases point straight at the final place, so a helper that reads each link once passes them all.
- The proposed chain works. `project-guidance` sits in `.dev/superclaude/` (I/init_lite.py:29), so `../alias` is `.dev/alias`, and `../.claude/skills/x` from there is `.claude/skills/x`.
- The agreed helper handles it. It steps up for `..` from a folder whose links are already followed, then returns True on reaching `.claude`.
- A read-once helper stops at `.dev/alias` and allows the write. Today's code writes too, so the case fails on both.
- Put the chain in the "linked-skill" case. No new case is needed.
- Keep "entry-link". A build that runs the helper only on `project-guidance` passes the other three and still writes into `.claude/skills/x`.
- Grade: part of the scaffold check repair (C-001, blocking, safety).

INV-002: ACCEPT, with one correction (`--force` over a user file)
- True. A build that checks only missing targets passes all four. With `--force`, I/init_lite.py:276-278 then replaces the user's `SKILL.md`.
- The new case fails today: exit 0 and the file is replaced. A right build passes, because the check runs before the report write.
- The fault-finder's wording must also exempt this case from "neither file exists". `SKILL.md` now exists there, so a right build would fail.
- Do not drop the "nothing added" check. Replace "stays empty" with "`shared-x` holds only `SKILL.md`, same bytes".
- Grade: part of C-001.

INV-003: QUALIFY (kept-file note)
- True for core and agents: the edited file is also the first skipped file. Not true for templates, where `documents/` sorts before `workflow/`.
- In all three rows, a build that names only the first differing file passes. So the two-edit change is needed.
- Every row has more than one victim (core 15 files, templates 11, agents many), so `[-1]` differs from `[0]`. Skipped order and victim order match.
- The agreed note for agents and templates has the core header shape (I/install_core.py:117-121): warning sign, two spaces, count, "kept".
- The list is what the source asks for. The count check is cheap, but `"2 kept"` alone would also match "12 kept" or "62 kept". Assert `"  2 kept "` (two leading spaces). This also avoids typing the emoji.
- Grade: part of the note-names repair (C-003, blocking).

INV-004: ACCEPT (command link never restored in the test)
- True. I/install_codegraph.py:251-264 leaves the user's link alone, so a build that repoints only `current` passes.
- After the link is deleted, discovery still finds nothing (test PATH is empty, :104-108). `_flip_links` sees no link and creates it. A right build passes.
- This must be the last call. Once the link points at the good copy, discovery returns early (:273-278).
- Grade: part of the reuse test repair (C-002, blocking). Not a separate Medium.

INV-005: ACCEPT (a true `fresh` could be cleared)
- True. `fresh = not was_complete` passes all three calls and is an easy way to write the line. It breaks plan line 86.
- Cost is one receipt write and one assert. Fold it into the INV-004 call, so there is no extra call.
- Grade: part of the `fresh` repair (C-005, blocking). LOW on its own.

INV-006: ACCEPT (plain audit on a linked project)
- True. No test runs without `--scaffold` on a linked project, so a build that always checks passes.
- A right build passes the added run: the report goes to a real folder. Three lines.
- Grade: separate Medium. The plan text is already right; only the guard is missing.

INV-007: ACCEPT (empty folder left under `.claude/`)
- True in the "project-guidance" case: making parents first creates `.claude/skills/refs`, which a file-only record misses.
- A right build creates nothing, so it passes. A link or folder records as `None`.
- Grade: part of C-001. One phrase, no separate finding.

Final wording

Line 38 (replaces the agreed text):
> - `test_scaffold_refuses_a_link_into_the_claude_folder`, four cases, all from `_make_project(tmp_path)` (`:38`). "project-guidance": `.dev/superclaude/project-guidance` is a link to `.claude/skills`. "refs": `project-guidance/` is a real folder and `refs` in it links to `.claude/skills`. "entry-link": `project-guidance/` is real, `refs` links to `.claude/skills/x`, and `x/README.md` is a link to the missing `tmp_path / "missing.md"`. "linked-skill": `project-guidance` is the relative link `../alias`, `.dev/alias` is the relative link `../.claude/skills/x`, `.claude/skills/x` links to `tmp_path / "shared-x"`, `shared-x/SKILL.md` holds user text, and the run adds `--force`.
> Each case records every path under `.claude/`, folders included, with the bytes of each file (`None` for anything else; follow no link out), then runs `init-lite --context-optimized --project-root <tmp_path> --scaffold`. It asserts: exit 1; the output holds `Refusing to write` and `are read-only`; the record is unchanged; no line starts with `Scaffold: `; `.dev/superclaude/context-audit.md` does not exist. The first three also assert that neither `SKILL.md` nor `refs/README.md` exists under `project-guidance`; "entry-link" that `README.md` is still a link; "linked-skill" instead that `shared-x` holds only `SKILL.md`, with the same bytes. Last, in "project-guidance", the same command without `--scaffold` exits 0 and writes the report.

Line 42:
> - `test_verified_copy_is_reused_when_discovery_cannot_see_it`: `~/.local/bin/codegraph` under the test home links to a stub outside the installer's folders that prints `1.5.0`. `urls = serve(monkeypatch, tarball())`; a first `cg.acquire(run)` succeeds with one download. Delete `~/.codegraph/current` and `cg.pointer_path()`, and rewrite the receipt with `complete` false and `fresh` false. A second call succeeds: `len(urls)` is 1; the launcher is `(vdir(box.home) / "bin/codegraph").resolve()`; the user's link still points at the stub; receipt `complete` and `fresh` are true; `current` points at the version folder again; the pointer file holds the launcher path. Set `fresh` false and call again: `len(urls)` is 1 and `fresh` is false. Last, set `fresh` true, delete `~/.local/bin/codegraph` and call again: `len(urls)` is 1, `fresh` is true, and that link points at `str(vdir(box.home) / "bin/codegraph")`.

Line 47, the added sentence:
> In `test_plain_install_keeps_the_edit_and_makes_no_backup`, set `other = row.victims(target)[-1]` and call `_edit(other)` before the second install. When `row.kept_note`, also assert (with `from itertools import takewhile`): `after = message.split("differ from this version", 1)[1].splitlines()[1:]`, `list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - {row.key(f, target)}" for f in (victim, other)]`, and `"  2 kept " in message`.

Line 49: "The only other changes are that second edit, those assertions, their import and the home fixture."

Lines 53, 54, 72: no further change. Still four scaffold cases, 7 failing and 5 passing. Core still passes on today's code with two edits.

Lines 64 and 86: no change from these seven items.

Line 110: "exactly the edited file" becomes "exactly the two edited files".

Not checked: nothing was run, so the helper and the new test inputs are untested.

### Result of Round 3

Both advocates accept all seven items (the second qualifies one detail of INV-003) and agree on each repair. Six items go into the repairs of findings that are already blocking (INV-001, INV-002 and INV-007 into the scaffold check, INV-003 into the note names, INV-004 and INV-005 into the reuse test); INV-006 is a separate Medium. Two wording differences were settled by the judge: the count text of INV-003 (the second advocate's `"  2 kept "`) and the order of the calls for INV-005 (the first advocate's). After Round 3: 0 UNADDRESSED (0 HIGH). No HIGH-severity UNADDRESSED invariant: convergence is not blocked.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1 | 75% | Both Round 2 advocates: one numbered write-up with a fix per finding is easier to act on; Variant 2's plain-words opening is a plus. No finding. |
| C-001 | L3 | Variant 1 | 95% | Blocking (Safety). `init_lite.py:206` resolves the whole target path, `init_lite.py:233` replaces the last entry itself, so a link kept inside `.claude/` can be replaced. Only Variant 1 raised it; conceded by the Variant 2 advocate in both rounds. Repair: the one-link-at-a-time helper of round2-variant-2. |
| C-002 | L3 | Variant 1 | 95% | Blocking (Decision). The first install already sets the `current` link and the complete mark (`install_codegraph.py:351-353`), so the reuse test of plan line 42 passes on a reuse path that does neither. Only Variant 1; conceded by the Variant 2 advocate. |
| C-003 | L2 | Variant 1 | 95% | Blocking (Decision). `tests/cli/test_install_keep.py:432-434` looks only for the header words; no check reads the names under the note, against plan line 110. Only Variant 1; conceded. |
| C-004 | L2 | Variant 1 | 92% | Blocking (Decision). No check asserts that the report file is absent after a refusal (`init_lite.py:354-359` writes the report first today), against `source.md:25`. Variant 1; also the first-pass card (E-1). |
| C-005 | L3 | Variant 1, grade raised | 90% | Blocking (Decision), raised from Medium by both Round 2 advocates: plan line 86 is a stated behaviour and following it deletes the previous version one run early after an interrupted upgrade (`install_codegraph.py:343`, `:375-380`). |
| C-006 | L2 | Variant 1 (grade), Variant 2 (found it too) | 90% | Medium. The by-hand home must be the seeded home of `source.md:69-74`. Variant 2 called it Blocking (Missing), Variant 1 a Note; both Round 2 advocates settle on Medium: no acceptance check of the source rests on the by-hand run. |
| C-007 | L1 | Variant 1 | 97% | A Note: `install_templates.py:100-105`, not 101-106. |
| C-008 | L2 | Variant 2, grade lowered | 88% | Medium. The command prefix sets one temporary HOME for the whole run; `source.md:61` asks for a home under each test's temporary folder. The installers read the home only when no target is given (`install_agents.py:29`, `install_templates.py:47`, `install_core.py:53`) and the tests pass targets, so no real home is touched. Repair: an autouse fixture in the two test files. |
| C-009 | L2 | Variant 2 | 93% | Blocking (Decision). Plan line 52 forbids every read outside `tmp_path`; the kept-file tests run the real installers, which read shipped package files (`install_agents.py:31-39`, `:70-71`). The criterion cannot pass as written. Only Variant 2; conceded by the Variant 1 advocate. |
| X-001 | L2 | Variant 1 | 90% | The grade of the unseeded by-hand home: Medium (see C-006). Neither card's label stands. |
| X-002 | L2 | Variant 2 | 90% | The source's rules for test homes are not delivered to the letter (the per-test home, the seeded by-hand home); Variant 1 counted them as met. Both Round 1 advocates; both items are Medium (C-006, C-008). |
| X-003 | L3 | Variant 1 | 92% | Variant 2's sentence that the scaffold checks, the reuse and the notes "have explicit delivery instructions" does not hold: C-001 to C-005. Conceded by the Variant 2 advocate in Round 1. |
| A-001 | L3 | QUALIFY (both) | 85% | Trusting a recorded folder because its program prints the pinned version is the source's own rule (`source.md:26`); neither side asks for a checksum on reuse. The repair of C-005 covers the interrupted-run case. |
| A-002 | L3 | QUALIFY (both) | 88% | A check that cannot fail (C-002, C-003, C-004) or cannot pass (C-009) blocks only when a required behaviour or an acceptance check rests on it; that holds for all four. |

Dispositions of the extra points (both Round 1 advocates agree on every row; Round 2 confirmed E-1 and E-4): E-1 is the same defect as C-004 and is counted once. E-2 (no checksum when a recorded folder is reused) is no finding: the source's rule is the version check, and folders that are not listed are already trusted the same way (`install_codegraph.py:296-301`). E-3 (the receipt after a reuse) is no separate finding: it is C-002 and C-005. E-4 (the report write can also lead into `.claude/` through a link) is real, Medium, older than this plan and outside it: a follow-up. E-5 (other link shapes) adds nothing beyond C-001; the home `.claude` is outside the source's scope. E-6 (tests that expect exact output) is no finding. E-7 (a dry run is left unchecked) is at most a Note with no change: a dry run writes nothing (`init_lite.py:348-352`). E-8 (a link put in place between the check and the write) is no finding: `source.md:25` asks only for a check before writing.

## Convergence Assessment

- Points resolved: 15 of 15
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, C-007), L2 (C-003, C-004, C-006, C-008, C-009, X-001, X-002), L3 (C-001, C-002, C-005, X-003, A-001, A-002): all covered, no forced round
- One repair difference after Round 2, settled by the judge: for C-001 the first rebuttal compares the target's folder with `.claude/skills` as a special case; the second rebuttal follows the folder path one link at a time. The judge takes the second: it covers both layouts of the finding with one rule and leaves `_is_protected_context_path` unchanged.
- Status after Round 2: agreement reached, but BLOCKED_BY_INVARIANTS: the probe of Round 2.5 found 3 HIGH unaddressed items (INV-001, INV-002, INV-003)
- Round 3 (the seven unaddressed probe items, one fresh advocate per side): all seven accepted and settled
- Status: CONVERGED (15 of 15 diff points, 7 of 7 probe items settled, no HIGH unaddressed item left)
- Unresolved points: none
