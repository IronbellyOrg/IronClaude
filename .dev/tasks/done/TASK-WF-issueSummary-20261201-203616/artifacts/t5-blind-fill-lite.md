<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->

**TL;DR.** The repo owner reports that `superclaude install --list` does not show whether the two issue template files (`ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`) are installed; the next agent must find the cause and propose a fix, and must not change code or post anything until the owner types a go in chat.

**Priority.** Medium: degraded behaviour with a workaround (the files can be checked by hand in `~/.claude/`), and no data loss, security exposure or broken gate is known.

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: Where should the fix go once the cause is known? | `D1-a` fix the listing code in `src/superclaude/cli/`; `D1-b` fix the environment or stale install only (no code change); `D1-c` leave it | `D1-a` (Agent-accepted default, to be confirmed by the owner after the cause is found) |

## What was tried
- Read `src/superclaude/core/ISSUE-HANDOFF.md` (the template for this body) and searched `src/superclaude/**/*.py` for the two file names. Both names appear only in `KNOWN_CORE_FILES` in `src/superclaude/cli/install_core.py` (lines 23 and 24). VERIFIED (Grep and Read this session).
- Read the `--list` branch of the `install` command in `src/superclaude/cli/main.py` (lines 88 to 174). It prints "Core Framework Files" from `list_core_files()` (every `*.md` in `src/superclaude/core/`) and marks each as installed using `list_installed_core_files()` (every `*.md` in `~/.claude/` whose name is in `KNOWN_CORE_FILES`). VERIFIED (Read).
- Checked that both files exist in `src/superclaude/core/` (a Glob lists 12 files including `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`). VERIFIED (Glob).
- By reading the code alone, both files should appear in the Core list with an installed or not-installed mark, which does not match the report. So the cause is not in the obvious code path, or the report comes from an environment where the code differs. INFERRED.
- Not done: the command was not run, and the reporter's exact output was not seen, so whether the two lines are missing entirely or are shown with a wrong status is not known. UNVERIFIED.
- Candidate causes, none tested: (1) the user ran an older installed `superclaude` (for example a pipx copy) that predates `KNOWN_CORE_FILES` listing these two names or predates the files; (2) the output was cut off or read as a different section (the Templates section, not Core); (3) a name or status mismatch for these two files only (for example the filter on `KNOWN_CORE_FILES` against what is in `~/.claude/`). INFERRED.
- Also noted, not investigated: the template comment points at `~/.claude/ISSUE-TIERS.md`, and no `ISSUE-TIERS.md` is in `src/superclaude/core/`. This may be a separate gap. VERIFIED that the file is absent from the core folder (Glob); whether it matters here is UNVERIFIED.

## Relevant files and links
- `src/superclaude/cli/main.py`, the `install` command and its `--list` branch (lines 88 to 174). Re-check: `grep -n "list_only\|Core Framework Files" src/superclaude/cli/main.py`
- `src/superclaude/cli/install_core.py`, `KNOWN_CORE_FILES` (lines 15 to 30), `list_core_files` (line 165) and `list_installed_core_files` (line 180). Re-check: `grep -n "ISSUE-\|def list_" src/superclaude/cli/install_core.py`
- `src/superclaude/core/ISSUE-BACKLOG.md` and `src/superclaude/core/ISSUE-HANDOFF.md`, the two files in question. Re-check: `ls src/superclaude/core/`
- `tests/cli/test_how_we_work_install.py` line 45, which pins `KNOWN_CORE_FILES` equal to the shipped core set. Re-check: `grep -n "KNOWN_CORE_FILES" tests/cli/test_how_we_work_install.py`
- Branch: `clayphi/issue-921`, in the worktree `/home/coder/workspaces/worktrees/IronClaude/issue-921`. Repo: `IronbellyOrg/IronClaude` (origin only).
- To reproduce, run `uv run superclaude install --list` from the worktree, and compare with `ls ~/.claude/ISSUE-*.md`. These are read-only.

## Done when
- [ ] The root cause is stated with evidence (a command output or a `file:line` quote), and a fix is proposed to the owner in chat; proof: `uv run superclaude install --list` run before and after shows `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md` in the Core section with the correct installed status, and `uv run pytest tests/cli/test_how_we_work_install.py tests/cli/test_issue_body_templates.py -v` passes.

## Who it is for
The next agent works for the repo owner. Before starting it must know: this is a diagnosis task first; the code paths above look correct on a read, so reproduce the problem before changing anything; use `uv run` for every Python command; edit only under `src/superclaude/` and never stage `.claude/` contents. Do not do any of these without the owner's typed go in chat: edit code, run `superclaude install` (it writes to `~/.claude/`), commit, push, open a pull request, or post to GitHub. Never pass `--issue` or `--pr` Orca link flags for this repo.

<!-- issue-template: lite -->
