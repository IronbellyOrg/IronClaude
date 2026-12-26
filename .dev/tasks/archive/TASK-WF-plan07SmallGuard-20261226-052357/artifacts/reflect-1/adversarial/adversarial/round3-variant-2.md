# Round 3 final statement: advocate for variant 2

## Final position
All nine items hold, and all can be fixed by changing only the plan text. I accept the other side's grades, but their wording for the test-run rules (plan line 29) contradicts itself and still lets the builder run tests with the real home folder.

`ID` below means `tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`, the test that starts real outside programs. The plan must spell it out in full. The C-numbers are the debate's topics, named in each block.

## Probe items

**INV-001 (builder can run the unsafe test by accident): QUALIFY the text. Part of C-006 (real browser download), Blocking (Safety).**
Their sentence "`test_install_failures.py` is run only through Task 4's command" contradicts their own full run, which also collects that file. Their temporary-home prefix also covers only runs that collect it. The executor runs tests after every task, including `make test` or bare `uv run pytest` (`src/superclaude/skills/sc-implement-protocol/SKILL.md:156,188`). On line 26, change "Each pytest command a task of this plan names" to "Each pytest run on this machine". Replace the first two sentences of line 29 with:
> While building, run only the test files a task names. The full test run happens once, before the first commit, on a tree that holds commit 704c96b49 (the repair of the nine session-settings tests), and belongs to the executor's regression gate, not to a task. Every pytest run on this machine, whoever starts it (a task, the executor's own checks, a reviewer, the full run), starts with the command prefix above and passes `--deselect ID`, because that test starts real outside programs; `make test` and a bare `uv run pytest` are not used. The full run is `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest --deselect ID`. Before it, the same command with `--collect-only -q` added reports `1 deselected`; if it does not, it is not run. A test that fails only under the temporary home is reported to the coordinator; neither the prefix nor `--deselect` is dropped to get a pass.

The command itself is right. With no path, pytest collects `tests/` (`pyproject.toml:103`), and `.venv/bin/pytest` exists.

**INV-002 (nothing proves the test was left out): ACCEPT, including their line 149 text. Part of C-006, Medium.**
The collect-only check is real protection. pytest leaves out only ids that start with the given text (`.venv/lib/python3.11/site-packages/_pytest/main.py:485-499`). The collect-only summary prints "(1 deselected)" (`_pytest/terminal.py:1531`).

**INV-003 (full run has no temporary home): ACCEPT Blocking (Safety), carried by the line 29 text above.**
`source.md:61` says "Every run and every test uses a temporary HOME". Following the plan as written breaks that rule. No test was shown to write the real home, but the rule does not depend on that.

**INV-004 (line 23 claims too much): QUALIFY. Part of C-004 (claim wider than the check), Medium.**
Their line 23 text is accurate. It says the limits are "stated wherever the check is described", yet their new letter-case limit goes only into line 23. Add to lines 15 and 161:
> On a disk that ignores letter case, a link that spells `.claude` in other letter case was not tried and may not be refused.

In the changelog (line 161), replace "a protected path" with "`CLAUDE.md`, `.mcp.json` or a file under `.claude/`" (`init_lite.py:206-216`). A user cannot know what "protected" means.

**INV-005 (departures from the source not stated): ACCEPT text and place. Part of C-001 (`.claude` is itself a link), Medium.**

**INV-006 (new cases not fully defined): QUALIFY. Part of C-001, Medium.**
Their text drops one needed line. Line 48 records `.claude/` "following no link out". When `.claude` is a link, that can record nothing and compare empty with empty. Add:
> In "linked-claude" the record is taken of `tmp_path / "real-claude"`, not of the `.claude` link.

Also add "linked-claude" to line 49's bracket about `SKILL.md` not being written before the refusal, and change "all four cases" on line 48 to "all six".

**INV-007 (link-loop sentence too broad): ACCEPT, Note, under C-001.**

**INV-008 (advice words only partly asserted): ACCEPT, Medium, part of C-003 (advice words untested).**
Their string matches `install_core.py:119-120` character for character, so the test can pass, and the existing core-files case still passes. One addition: plan line 139 says only "ends with the same hint". Quote the whole bracket there, so the builder does not learn the wording from a failing test.

**INV-009 (pull request would not mention the left-out test): ACCEPT text, Medium, part of C-006.**
"Is expected to run it" is the right strength. CI splits the test files into groups (`.github/workflows/test.yml:102,122`), and I did not check which group gets this file.

## Remaining disagreements with the other side
No grade differs. Four texts differ: which runs get the safety prefix (INV-001), where the letter-case limit goes (INV-004), the changelog's "protected path" wording (INV-004), and what "linked-claude" records (INV-006).

## Final concessions
- My Round 2 line 29 sentence covered only the full run, not runs made while building.
- I said in Round 2 that a write through a looping link fails anyway. That is wrong: `init_lite.py:233` replaces the link.
- I accept Medium instead of Note for C-004.
- The download finding stands. The earlier user-setup steps catch their write errors (`install_user_setup.py:131,208,296`), so the read-only test does reach the browser step. That step list also runs the real `claude` program if it is installed (`:450`), and leaving the test out covers that too.

Not checked: I ran nothing, including the full suite under an empty home. I did not search the rest of the suite for other tests that start outside programs.

Plan reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`
