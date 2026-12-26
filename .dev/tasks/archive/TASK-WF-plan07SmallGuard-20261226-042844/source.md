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
