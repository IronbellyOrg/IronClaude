# Round 3 final statement: advocate for variant 1

## Final position
All nine probe items hold, two of them with a changed repair, and none needs a change outside the plan text. The test-run items (INV-001, 002, 003) should go in as one rewrite of plan lines 29 and 149, as part of C-006 (the real browser download), which blocks on safety.

Plan = `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`. Below, `<ID>` = `tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`.

## Probe items

**INV-001 (builder can run the unsafe test by accident): ACCEPT. Part of C-006. Blocking (Safety).**
A sentence in the plan's Constraints section is enough only if line 29 also changes. That file imports both installers Task 4 edits (`test_install_failures.py:21,24`), so it counts as "affected". `make test` is plain `uv run pytest` (`Makefile:14-16`). An earlier part's task prompt quoted a Constraints line word for word, so such a sentence does reach the builder.
Replace the first two sentences of line 29 (keep the commit 704c96b49 condition and the rest):
> While building, run only the test files a task names; `tests/cli/test_install_failures.py` is run only through Task 4's command. The full test run happens once, before the first commit, on a tree that holds commit 704c96b49, and belongs to the executor's regression gate, not to a task. It is this command, not `make test`: `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest --deselect <ID>`. Every pytest run on this machine that collects that file, the executor's and reviewers' own runs included, starts with the same prefix and passes the same `--deselect`, because the test starts real outside programs. Before the first such run, the same command with `--collect-only -q` added reports `1 deselected`; if it does not, the run is not started.

**INV-002 (nothing proves the test was left out): QUALIFY. Part of C-006. Medium.**
pytest silently ignores an id that matches nothing (`_pytest/main.py:489-499`). "1 deselected" does survive `superclaude evidence capture --kind pytest`, which keeps the result line (`evidence/summarize.py:220-223, 250-257, 274-275`). But that line appears after the test has run, so the collect-only check above has to come first. The repository's own `conftest.py` only reorders tests (`:94-107`).
Replace line 149:
> The dependents keep working, without an edit to those files: `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q --deselect <ID>` passes and its result line says `1 deselected`. The same command with `--collect-only` is run first and reports `1 deselected` (`src/superclaude/cli/main.py:209`, `:240`, `:409`, `:430` only print the message).

**INV-003 (full run has no temporary home): QUALIFY, raised to Blocking (Safety). Carried by the line 29 text above.**
Line 26 applies the prefix only to commands a task names, and the full run belongs to no task. Following the plan therefore breaks source line 61: "Every run and every test uses a temporary HOME". No particular test was shown to write the real home. You report that earlier parts ran the full suite this way; I found no record of it.

**INV-004 (line 23 still claims too much): ACCEPT. Part of C-004 (claim wider than the check). Medium.**
Replace the first two sentences of line 23:
> Limit of the scaffold check, stated wherever the check is described: it follows the way to each scaffold file's folder one link at a time and refuses when a step lies in the project's `.claude/` folder or in the folder `.claude` links to; it also refuses a scaffold file that finally points at a protected path. Not checked: a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to; and, on a disk that ignores letter case, a link that spells `.claude` in other letter case (not tried).

Lines 15 and 161 use the same terms: "the way to a scaffold file's folder passes through `.claude/` (or the folder it links to), or the file finally points at a protected path".

**INV-005 (departure from the source not stated): ACCEPT. Part of C-001 (linked `.claude`). Medium.**
Add after line 22:
> Two departures from the source, found by the review of this plan: the helper also refuses a step inside the folder `.claude` links to, and the scaffold test has six cases, not four, so the failing-first run shows nine failing and five passing, not seven and five.

**INV-006 (new cases not fully defined): ACCEPT. Part of C-001. Medium.**
In the new case text after line 47: "`refs` is a link straight to `tmp_path / "real-claude/skills/x"`, a real folder the test creates" (`_make_project` makes only `skills/foo`, `test_init_lite.py:45`).
Line 49 opens: "In the cases "project-guidance", "refs", "entry-link" and "linked-claude" it also asserts that neither `SKILL.md` nor `refs/README.md` exists ...; in "claude-md-link" it asserts this for `refs/README.md` only."

**INV-007 (link-loop sentence too broad): ACCEPT. Wording of the loop-limit sentence, under C-001. Note.**
Add after line 104:
> On later Python versions the helper is expected to refuse, after 40 links, a link loop on the way to a scaffold file's folder; it does not see a loop at `SKILL.md` or `README.md` itself (not tried).

**INV-008 (advice words only partly asserted): QUALIFY. Part of C-003 (advice words untested). Medium, no separate finding.**
Use one assertion of the whole bracket, matching `install_core.py:119-120`, instead of two fragments. Add to line 61, inside the `row.kept_note` checks:
> and ``"(run with --force or `superclaude update` to refresh; a differing file is saved as <name>.bak.<time> first):" in message``

**INV-009 (pull request would not mention the left-out test): ACCEPT. Part of C-006. Medium.**
Append to line 32:
> Also say that `<ID>` was left out of every local run because it starts real outside programs, and that the CI test job (the automatic checks on the pull request) is expected to run it.

`.github/workflows/test.yml:122` excludes only one other file. I saw no CI run.

## Remaining disagreements with the other side
None known with variant 2. I differ from the fault-finder on INV-003's grade, and on INV-002, where checking only after the run is too late.

## Final concessions
The browser download was variant 2's find, and I missed it. My round 2 sentence for line 29 covered only the full run, not runs made while building. I drop my proposal to pass `target` to the new helper (C-004): fix the wording and keep `target.parent`, as source line 109 prescribes. C-003 is Medium, not Blocking.

Not checked: I ran nothing, and I did not search the rest of the full suite for other tests that start outside programs, which `--deselect` of this one test would not stop.
