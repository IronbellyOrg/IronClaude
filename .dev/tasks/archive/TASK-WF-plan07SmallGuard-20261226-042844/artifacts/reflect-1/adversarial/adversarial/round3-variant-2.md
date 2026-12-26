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
