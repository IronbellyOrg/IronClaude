I ran nothing, edited no file and sent no message. Everything below comes from reading. D and A are the two folders named in the brief. A "wrong build" means a faulty implementation that still passes the planned tests. All seven claims are true.

## INV-001: ACCEPT
- All four agreed cases enter `.claude/` on the first link. A helper that reads each link only once passes them all, then writes through a two-link chain.
- The round 2 helper handles `..` correctly. It takes the parent of a folder whose earlier links are already followed.
- `.dev/alias` must sit at `<project>/.dev/alias`. `project-guidance -> ../alias` reaches it from `.dev/superclaude/`. `../.claude/skills/x` then reaches the skill from `.dev/`.
- No new case is needed. Change only "linked-skill". The other three keep full paths, so both link styles stay tested. Failing count stays seven.
- Grade: part of the scaffold-check blocker (C-001, safety).

## INV-002: ACCEPT
- With `--force`, `init_lite.py:276` no longer skips an existing file, and `:278` replaces it. The test fails on today's code (exit 0, user text replaced) and passes on a right build.
- The proposed wording is right. "`shared-x` stays empty" and "`SKILL.md` does not exist" must be dropped for this case, or a right build fails.
- Grade: part of C-001 (safety).

## INV-003: ACCEPT
- All three installers list skipped files in sorted order (`install_core.py:62`, `install_agents.py:38-55`, `install_templates.py:61-75`).
- The first and last files differ in all three rows. `templates/workflow` has 11 files, and core and agents have many.
- The count text `⚠️  2 kept` is safe: core prints it today (`install_core.py:117-121`), and plan lines 102-103 give the same start for agents and templates.
- The core row still passes on today's code. The agents and templates rows still fail.
- Grade: part of the note-names blocker (C-003).

## INV-004: ACCEPT
- With `~/.local/bin/codegraph` deleted and `PATH` empty, discovery finds nothing (`install_codegraph.py:104-122`), so the call reaches the reuse path. `_flip_links` creates an absent link (`:255-263`).
- The order matters. Once that link exists, later calls find the copy through it and never reach the reuse path. So this step must be last.
- Grade: part of the weak-reuse-test blocker (C-002).

## INV-005: ACCEPT, but move the step
- `fresh = not complete_as_read` passes the three agreed calls and clears a true mark.
- The proposed step is unsafe if it follows INV-004's "Last" step. The call returns at `:273-278` without touching the receipt, so it passes whatever the reuse code does.
- Simpler: right after the second call, call again with nothing changed. `fresh` is already true and must stay true.
- Grade: part of the `fresh` flag blocker (C-005).

## INV-006: ACCEPT
- No test runs without `--scaffold` on a linked project. A build that checks on every run would block the plain audit.
- The added run passes every gate: the report path has no link in it.
- Grade: separate Medium. It over-refuses and loses nothing.

## INV-007: ACCEPT
- In "project-guidance", a build that creates folders before refusing leaves an empty `.claude/skills/refs`. A files-only record misses it.
- Grade: a small addition inside C-001, no separate finding.

## Final wording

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
