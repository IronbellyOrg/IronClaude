# Round 2 rebuttal: advocate for variant 1 (reviewer-1-card, analyzer)

## Response to criticisms
1. **Missed the criterion that cannot pass (plan line 52).** Conceded. The kept-file tests read shipped package files, and `test_install_codegraph.py:132-139` reads repository files under `.dev/`.
2. **Counted the safety rules as met.** Conceded. The per-test home rule and the seeded by-hand home are not met. My "14 fully adherent" count was wrong.
3. **Graded the dropped seeding step as form only.** Conceded: it is Medium. It does not block, because `init_lite.py` never reads the home folder (searched), so the seeded files cannot change the result.
4. **Graded the early deletion Medium.** Conceded. See C-005.
5. **Overstated the window.** Partly conceded. A plain stop reaches the reuse path only before the `~/.local/bin` link moves, or at any point up to line 353 when the user owns that link. But a crash is not the only way in: a failed link write leaves the same state (`install_codegraph.py:354-355`).
6. **Parent-folder check leaves linked `.claude/skills` open.** Conceded. One more comparison closes it (repair below).

## C-005: grade and reason
**Blocking (Decision).** The sequence on an upgrade:
1. `discover` sees only the old version (`install_codegraph.py:273`). The new folder is not listed (`:295`). The code downloads it, writes `complete=False` (`:343-346`) and renames it into place (`:350`). `fresh` is not touched, so it is still False if an earlier prune cleared it (`:377-378`).
2. The run stops, or `_flip_links` raises, before the `~/.local/bin` link moves (`:351`).
3. Next run: `discover` still sees the old version. The new reuse path sets the links and `complete=True`, and leaves `fresh=False`.
4. `install_codegraph_mcp` replaces the old registration (`install_mcp.py:984-1002`) and calls `_prune` (`:1003`).
5. `prune_old_versions` does not return early (`install_codegraph.py:375-380`). Nothing points into the old folder, so it is deleted (`:399`).

**Lost:** the previous version folder under `~/.codegraph/versions/`, which the installer owns. No user data. A session still running from it loses its files; I did not check whether that breaks the running server. Today's code downloads again, sets `fresh=True` and keeps the old folder one more run.

**What rests on it:** nothing in the source; source line 26 names only the links and `complete`. But the plan states the choice outright (line 86), and the code promises "keeps its predecessor for one run" (`:371-372`). Correcting line 86 changes a named decision and an outcome. A small loss does not change the grade.

## Updated assessment of the other variant
It is right on C-009, and on C-006 and C-008 at Medium. It was right that C-005 blocks, a point it raised in Round 1 and not on its card. Its card missed the guard hole and all three checks that a wrong build would pass.

## New evidence
- A failed link write (for example, `~/.local/bin` not writable) leads into C-005 once the user fixes it, with no crash needed.
- `test_install_codegraph.py` never mentions `fresh`. The upgrade test (`:312-330`) covers only an uninterrupted upgrade.
- A single skill folder linked out of `.claude/skills` is a further layout that the small guard does not cover.

## Repair text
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

## Final position per open point
- **C-005:** Blocking (Decision). I withdraw Medium.
- **E-4:** Medium follow-up, not fixed in this plan: the report write can also go through a link inside `.claude/` (`init_lite.py:343`, `:354`), an older and narrow gap.

The smaller option for C-001 is to drop the `.claude/skills` comparison and only state that layout as not covered, which leaves a known write under `.claude/`. I ran no tests or commands; all pass and fail predictions come from reading the code.
