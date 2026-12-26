# Small guards and missing warnings in the installer

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 7 of 11. Size: about 1.5 hours (a share of an estimate, not measured). State: ready.

## In plain words

Background: An audit of the IronClaude installer found three small faults. The command `superclaude init-lite --scaffold`, which writes starter files into a project, can write into the project's `.claude/` folder through a symbolic link (a file-system entry that points to another file or folder); the installer can also download codegraph (a program it keeps in a version folder) again although a valid copy is there, and it keeps some out-of-date agent and template files without saying so.

What each answer does: No answer needed.

Risks: A wrong "this copy is good" check could keep a broken codegraph copy, so a copy that does not print the expected version must still be downloaded again (a test holds this). Three things change on purpose: the scaffold command now refuses when a link leads into `.claude/`, a valid codegraph copy is reused instead of downloaded, and a note now names kept agents and templates that are out of date.

## What it delivers

`init-lite --scaffold` can no longer write into `.claude/` through a link, a valid codegraph copy is not downloaded again on every install, and agents and templates that were kept but are out of date are named.

It settles these audit statements (the ids are listed in `.dev/issues/1766/accuracy-check.md`):

- C-0525: the scaffold write skips the check for protected paths. This matters when the scaffold folder is a link into `.claude/`.
- C-0526: a listed codegraph folder is deleted and downloaded again when the installer fails to find the program.
- C-1239: two warnings are missing. The agent and template installers do not say that a kept file differs from the shipped one. (The repeated copy code behind this is a separate statement, handled by deliverable 11.)

## The rules

- **Scaffold (`init_lite.py:267-282`):** before writing anything, check every target with `_is_protected_context_path` (`:200`) and refuse with the wording of `_write_report` (`:247-251`).
- **Codegraph (`install_codegraph.py:295-306`):** when the receipt (the installer's record of what it installed) lists the version folder and its program prints the pinned version (the one exact version that IronClaude names), reuse it. Set the links again with `_flip_links` (`:248`), mark the receipt complete and return without a download. If it does not print the pinned version, download again as today.
- **Warnings (`install_agents.py:54-56`, `install_templates.py:74-76`):** collect kept files that differ, using `same_content`, and print the note the core installer prints (`install_core.py:111-123`).

The missing warnings are a mandatory part of this deliverable, not an extra. The plan for issue 1766 counts on them when it says which faults are fixed once deliverables 1, 2, 3, 5, 6 and 7 are done.

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. Line numbers are as read at commit 62c0bbaaf.

- `init_lite.py`
- `install_codegraph.py`
- `install_agents.py`
- `install_templates.py`
- `tests/cli/test_init_lite.py`
- `tests/cli/test_install_codegraph.py`
- `tests/cli/test_install_keep.py`

## Acceptance checks

1. `uv run pytest tests/cli/test_init_lite.py tests/cli/test_install_codegraph.py tests/cli/test_install_keep.py -q` passes.
2. By hand: in a scratch project whose `.dev/superclaude/project-guidance` is a link to its `.claude/skills`, `uv run superclaude init-lite --context-optimized --scaffold --project-root <project>` refuses with exit 1 and `.claude/` is unchanged.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today.

| File | Test | Asserts |
|---|---|---|
| `tests/cli/test_init_lite.py` | `test_scaffold_refuses_a_link_into_the_claude_folder` (link at `project-guidance`, link at `refs`) | Exit is not 0, `.claude/` is unchanged and no scaffold file was written |
| `tests/cli/test_install_codegraph.py` | `test_verified_copy_is_reused_when_discovery_cannot_see_it` | `~/.local/bin/codegraph` is a link the user owns; after one install, a second run makes no download and succeeds |
| same | `test_broken_listed_copy_is_downloaded_again` (guard) | The program in the folder prints another version: one download happens |
| `tests/cli/test_install_keep.py` | `test_plain_install_keeps_the_edit_and_makes_no_backup` (existing, `:397`) | Set `kept_note=True` for agents and templates (`:287`, `:300`); it then fails until the note exists |

## Safety rules for this work

- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. Never run `superclaude install` on the shared development machine at all.
- `superclaude install`, `update` and `doctor` are never run by hand on this machine. No test uses the network, Docker or the real `claude` program.
- Failing first: run the new tests before the fix and paste the failing lines into the pull request. Tests marked "guard" pass today and only stop a later mistake.
- New tests go in new files where possible. Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name.
- When a later deliverable edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write this deliverable's own entry in `CHANGELOG.md` (at the repository root), as its last commit, after taking in the newest development branch.
- Closing evidence: this issue closes with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.
- By-hand checks use this throwaway home first:

```bash
T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
```

## Needs first

Nothing has to be finished before this starts. Issue 1785 also changes `install_templates.py`, so check whether it has a pull request open.

## May run in parallel with

This may run at the same time as every other deliverable except deliverable 11 (One copy loop):

- Deliverable 1 (Safe skill reinstall)
- Deliverable 2 (Safe settings rewrite and hook-script copy)
- Deliverable 3 (Pinned default plugin and browser install)
- Deliverable 4 (Pinned gateway files)
- Deliverable 5 (Honest and safer MCP setup)
- Deliverable 6 (`update`, `--list` and `doctor` without crashes)
- Deliverable 8 (Dangerous-mode prompt default)
- Deliverable 9 (Hand-added `codebase-memory-mcp` entry)
- Deliverable 10 (Remove unused code)

Deliverable 11 also edits `install_agents.py`, `install_templates.py` and `tests/cli/test_install_keep.py`. This deliverable goes first and deliverable 11 after it.

## Not part of this

- Merging the repeated copy steps of the installers into one (audit statement C-0688: installer copy loops repeated with drift). That is deliverable 11. Here each installer only gains its missing warning.
- Nothing was run to prepare this issue: no test, lint or installer, and none of the commands above.

## Findings of the first plan review

The first plan for this deliverable (package `TASK-WF-plan07SmallGuard-20261226-042844`) was reviewed on 2026-12-26 and failed: 6 blocking findings, 3 medium findings, 2 notes. The full review is in that package under `artifacts/reflect-1/REPORT.md`; the agreed repairs are in `artifacts/reflect-1/adversarial/adversarial/refactor-plan.md`. The new plan fixes every blocking finding below and does not repeat the medium findings. Line numbers of the code are as read at head 753b36196.

### Blocking findings the new plan must fix

**B1 (safety, labelled HIGH): the scaffold check of the first plan misses three ways into `.claude/`.** The first plan checked each scaffold target only with `_is_protected_context_path`, which follows every link to its end (`init_lite.py:206`). That misses: a scaffold file that is itself a link inside `.claude/` pointing to a place that does not exist yet (the write replaces the link, `init_lite.py:233`); a folder in `.claude/` that is a link to a folder elsewhere (with `--force` the write overwrites a user's file there, `init_lite.py:276-278`); and a chain of relative links. Repair:

- A scaffold target is refused when `_is_protected_context_path` is true for it, or when a new private helper `_leads_into_claude(root, target.parent)` is true. The helper stands beside `_is_protected_context_path`, which is not changed. The helper below was written during the review and was never run; the plan must say so, and the four test cases are its check.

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

- The test `test_scaffold_refuses_a_link_into_the_claude_folder` has four cases, each starting from `_make_project(tmp_path)`:
  - "project-guidance": `.dev/superclaude/project-guidance` is a link to `.claude/skills`.
  - "refs": `.dev/superclaude/project-guidance/` is a real folder and `refs` in it is a link to `.claude/skills`.
  - "entry-link": `project-guidance/` is a real folder, `refs` is a link to `.claude/skills/x`, and `.claude/skills/x/README.md` is a link to `tmp_path / "missing.md"`, which does not exist.
  - "linked-skill": `project-guidance` is the relative link `../alias`, `.dev/alias` is the relative link `../.claude/skills/x`, `.claude/skills/x` is a link to `tmp_path / "shared-x"`, `shared-x/SKILL.md` holds a user's text, and the run adds `--force`.
- Each case records every path under `.claude/`, folders included, with the bytes of each file (`None` for anything that is not a plain file; no link out of `.claude/` is followed), runs `init-lite --context-optimized --project-root <tmp_path> --scaffold`, and asserts: exit code 1; the output holds `Refusing to write` and `are read-only`; the record is unchanged; no output line starts with `Scaffold: `; `.dev/superclaude/context-audit.md` does not exist. In the first three cases neither `SKILL.md` nor `refs/README.md` exists under `project-guidance` (checked with `Path.exists()`, which follows links). In "entry-link", `README.md` is still a link. In "linked-skill", `shared-x` holds only `SKILL.md`, with the same bytes.
- The plan says "all four cases" wherever it counts them, and the failing-first run shows seven failing cases (four scaffold cases, the reuse test, the agents row and the templates row) and five passing ones.
- The Goal, the Constraints and the changelog entry state the limit of the check: a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to, is not checked.
- For the builder: on Python 3.10 to 3.12 a loop of links makes the older check raise first, so such a run ends with a traceback and writes nothing.

**B2 (decision): the reuse test of the first plan cannot fail for the links, the pointer file or the `complete` mark.** The first install already sets all of them, so a reuse path that sets none passes. Repair: after "a first `cg.acquire(run)` succeeds with one download." the test reads: "Then delete `~/.codegraph/current` and `cg.pointer_path()`, and rewrite the receipt with `complete` false and `fresh` false. A second `cg.acquire(run)` succeeds; `len(urls)` is still 1; the returned launcher is `(vdir(box.home) / "bin/codegraph").resolve()`; the user's link still points at the other stub; `complete` and `fresh` are true in the receipt; `current` points at the version folder again; the pointer file holds the launcher path. A third call with nothing changed leaves `fresh` true. Last, set `fresh` false in the receipt, delete `~/.local/bin/codegraph` and call a fourth time: `len(urls)` is still 1, `fresh` is still false, and that link points at the version folder's `bin/codegraph`. Keep this order: once that link exists, a later call never reaches the reuse path."

**B3 (decision): nothing checks which names the new note lists.** The existing test looks only for the header words, and the guard test edits no file, so a build that names nothing, every skipped file, or only the first differing file passes. Repair: in `test_plain_install_keeps_the_edit_and_makes_no_backup`, set `other = row.victims(target)[-1]` and call `_edit(other)` before the plain install. When `row.kept_note`, also assert (with `from itertools import takewhile`): `after = message.split("differ from this version", 1)[1].splitlines()[1:]`, `list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - {row.key(f, target)}" for f in (victim, other)]`, and `"  2 kept " in message`. The plan's sentence "Nothing else in the file changes." becomes "The only other changes are that second edit, those assertions, their import and the home fixture of the Constraints section." The acceptance line reads: "the list under the note holds exactly the two edited files in all three rows, the count says 2, and the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass."

**B4 (decision): nothing checks that a refused run writes no report file.** The first plan required it and neither the test nor the by-hand listing looked. Repair: the test asserts that `.dev/superclaude/context-audit.md` does not exist; the by-hand summary lists the scratch project's `.claude/` and `.dev/superclaude/` before and after; the acceptance line for the by-hand result names both folders.

**B5 (decision): leaving the `fresh` mark as it is can delete the previous codegraph version in the same run.** After an upgrade that stopped before its last receipt write (`install_codegraph.py:343`), the reuse path would mark the receipt complete with `fresh` false, and `prune_old_versions` (`install_codegraph.py:375-399`) would then delete the previous version at once. Repair, in the plan's rule for the reuse path: "When the receipt as read was not `complete` (an earlier run stopped part way), `fresh` is set to true, so the previous version is kept one more run, as after a download; otherwise `fresh` is left as it is." The test of B2 checks all three: not complete gives true, a true mark stays true, a false mark stays false.

**B6 (decision): an acceptance line of the first plan could not pass.** It said that no test "reads or writes outside `tmp_path`", but the tests read shipped package files. Repair: "no test writes outside `tmp_path` or reads the user's real home folder (reading shipped package files and repository files is allowed), and none uses the network."

### Medium findings the new plan must not repeat

- **M1:** the by-hand command of the first plan ran with an empty temporary home and skipped the throwaway home this source prescribes under "Safety rules for this work". The by-hand command's `HOME` is that seeded home (`settings.json` and `hooks/mine.sh`), made before the run; the summary also lists that home before and after; the Constraints sentence on the command prefix says that the by-hand command uses the seeded home in place of the empty one.
- **M2:** the first plan said every test uses a home under `tmp_path`, but only `tests/cli/test_install_codegraph.py` sets one (its fixture `box`). `tests/cli/test_init_lite.py` and `tests/cli/test_install_keep.py` each gain an autouse fixture that calls `monkeypatch.setenv("HOME", str(tmp_path / "home"))`, and the test task names it.
- **M3:** no check showed that a refusal applies only to a run with `--scaffold`. Last in case "project-guidance", the same command without `--scaffold` exits 0 and writes the report.

### Notes

- **N1:** the "Skipped" block of `install_templates.py` is at `:100-105`, not `:101-106`.
- **N2:** the first plan left a `--dry-run` run with `--scaffold` unchecked; no change is asked for.
- The rule above "New tests go in new files where possible" is not followed for this deliverable, because the table under "Failing-first tests" names the three existing test files and one of its rows changes an existing test. The plan states this reason.

### Follow-up outside this deliverable

The report write of `init-lite` (`_write_report`) can also reach `.claude/` through a link inside it, in the same way as the scaffold write. It is not part of this deliverable and goes on the follow-up list.

## Revision 1

- Replaces package: TASK-WF-plan07SmallGuard-20261226-052357 (archived under .dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-052357/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan07SmallGuard-20261226-062049 (archived under .dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-062049/)
- Review report: .dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-062049/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
