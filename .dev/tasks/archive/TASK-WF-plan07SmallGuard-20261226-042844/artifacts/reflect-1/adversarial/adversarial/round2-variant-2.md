# Round 2 rebuttal: advocate for variant 2 (reviewer-2-card, qa)

## Response to criticisms
1. **Missed four defects.** Conceded: the scaffold gap, the weak reuse and note tests, the missing report-file check and the early deletion.
2. **"Explicit delivery instructions".** Conceded. It showed only that tasks exist, not that their checks can fail.
3. **Two overgraded "Blocking (Missing)" findings.** Conceded, both are Medium. `init_lite.py` never reads the home folder, and the kept-file tests pass explicit targets.
4. **"Blocking" in the text, MEDIUM in the column.** Conceded, form only.

## Updated assessment of the other variant
Variant 1 is right on C-001 to C-005. Its card's parent-folder fix is too narrow, and so is the first rebuttal's replacement.

## Review of the first rebuttal's repair text

### C-001, lines 64, 38, 53, 72, 15, 124, 28: reject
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

### C-002 and C-005, lines 42 and 86: accept, with two additions
**(b) The test still fails on today's code.** The user's link prints 1.5.0, so discovery finds nothing and the listed folder is downloaded again. `serve` accepts a second download, so `box` does not fail it. `len(urls)` becomes 2, which fails the test. `fresh` is true and `current` is restored, so the download count is what catches it. A right build passes: `current` is missing, so `_flip_links` recreates it.

- **A wrong build still passes:** one that sets `fresh` true on every reuse. Each prune then only clears the flag (`install_codegraph.py:377-380`), so old versions are never deleted on this setup. Add to line 42: "Then set `fresh` to false in the receipt and call `cg.acquire(run)` a third time: `len(urls)` is still 1 and `fresh` is still false."
- **So does a build that skips the pointer file,** which line 86 requires. The first install already wrote it. Add: "Delete `cg.pointer_path()` with `current`; after the second call it holds the launcher path."

### C-003, lines 47, 49, 110: accept as written
The header is one line in `install_core.py:117-121`, and the blank line before the folder line ends the list. It still fails today on the first assertion for agents and templates, and core still passes.

### C-004, lines 38, 69, 74: accept the test line, fix the by-hand line
The by-hand listing covers only `.claude/`, so it cannot show the report is absent. On line 69 use: "A listing of the files under the scratch project's `.claude/` and `.dev/superclaude/` before and after the run is added to the summary."

### C-009, line 52, and C-006, line 69: accept as written
The bracket allowing repository reads matters, because this checkout sits under the real home.

### C-008, lines 22 and 49: accept, but also name it in Task 1
**(c) The fixture is safe.** `init_lite.py` reads no home folder. The installers read `Path.home()` only inside functions (for example `install_agents.py:29`). `test_listings_ignore_backups` patches `Path.home` itself (`test_install_keep.py:569`). No existing test in these two files needs the real home. Setting the variable creates no folder, so no file listing changes.

A truthful sentence instead would be smaller, but would not meet source line 61 ("every test uses a temporary HOME under the test's temporary folder").

Line 52 says "no other change", and line 49's exception covers only the kept-file tests. Add after line 34: "`test_init_lite.py` and `test_install_keep.py` each gain the autouse HOME fixture of the Constraints section."

## New evidence
- The single linked skill folder passes the rebuttal's check and can overwrite a user's `SKILL.md`.
- Line 54's failing count goes stale when cases are added.
- An always-true `fresh` passes the repaired reuse test and stops pruning.
- The pointer write on reuse is untested.

## Final position per diff point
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
