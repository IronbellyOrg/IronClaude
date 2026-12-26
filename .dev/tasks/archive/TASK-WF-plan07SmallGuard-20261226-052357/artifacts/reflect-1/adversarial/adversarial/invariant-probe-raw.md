FINDINGS: 9

ID: INV-001
CATEGORY: interaction_effects
ASSUMPTION: Adding `--deselect` at plan lines 29 and 149 keeps the unguarded real-installer test from running on this machine.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: plan:29 tells the builder to run "the affected test files", and tests/cli/test_install_failures.py:21,24 imports both changed installers; sc-implement-protocol/SKILL.md:176,188 also lets the executor run its own test list or plain `uv run pytest`. Repair, in Constraints: "Every pytest run on this machine that includes `tests/cli/test_install_failures.py`, the executor's and reviewers' own runs included, passes `--deselect <the full test id>`."

ID: INV-002
CATEGORY: guard_conditions
ASSUMPTION: A passing run with `--deselect` proves the test was left out.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: As I know pytest (not run), a `--deselect` id that matches nothing is silently ignored, so after a typo or a rename plan:149 still passes while the test starts real programs (test_install_failures.py:139; install_user_setup.py:620, 713). The id is correct today (line 117, not parametrized). Repair: plan:149 and :29 require the summary to show "1 deselected", checked first with the same command plus `--collect-only`.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: The temporary home and unset folder overrides are in force for the full test run.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan:26 applies the prefix only to pytest commands "a task of this plan names", and the full run (plan:29) belongs to no task, while source:61 requires a temporary home and overrides for every run and test. Repair: plan:29 says the full run starts with the same prefix as well as the `--deselect` (the full suite under an empty home was not tried).

ID: INV-004
CATEGORY: sufficiency_challenge
ASSUMPTION: Narrowing the wording in the Goal and the changelog bullet removes the claim that is wider than the check.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan:23 still says the check "follows the way to each scaffold file one link at a time", but the helper gets `target.parent` (plan:100), and plan:32 copies the words of that section into the pull request. Repair, plan:23: "it follows the way to each scaffold file's folder one link at a time, and refuses when a step lies in the project's `.claude/` folder (or the folder it links to) or when the file finally points at a protected path."

ID: INV-005
CATEGORY: count_divergence
ASSUMPTION: Six cases, nine failures and a changed helper can go into the plan without saying they differ from the source.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: source:109-129 prints the helper without the real-folder test, source:131 says four cases, source:137 says "all four cases" and seven failing, and plan:22 says every repair the source names is part of the plan. Variant 2 proposed stating the departure, but the consensus list leaves it out. Repair, in Constraints: "Departs from the source: the helper also refuses the folder `.claude` links to, and there are six cases, nine failing and five passing."

ID: INV-006
CATEGORY: collection_boundaries
ASSUMPTION: Editing the listed count lines is enough to define the two new cases.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:49 names the cases that get the "no scaffold file" checks and is not among the lines to edit; "linked-claude" also never says that `real-claude/skills/x` is a real folder the test creates (`_make_project` makes only `skills/foo`, test_init_lite.py:45). Repair: at plan:49 add "linked-claude" to the list and `refs/README.md` only for "claude-md-link"; in the case text add "(a real folder the test creates)".

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: The new sentence "on later Python versions the helper is expected to refuse a link loop after 40 links" covers every loop.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The helper receives `target.parent` (plan:100), so it never sees a loop at `SKILL.md` or `README.md` itself; such a link would be replaced (init_lite.py:276-278, 233), with nothing written into `.claude/`. Repair: say "a link loop on the way to a scaffold file's folder".

ID: INV-008
CATEGORY: sufficiency_challenge
ASSUMPTION: Asserting `superclaude update` and the backup-file phrase pins the whole advice in the note.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: A note that drops "run with --force or" passes both assertions, though the printed text has it (install_core.py:119; plan:139). Repair: assert "(run with --force or `superclaude update`" in place of the shorter phrase.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The pull request will say that one test was left out of the local runs.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:32 lists what was not checked and nobody's consensus item adds the left-out test to it (variant 1 proposed it for that line). Repair: add "the read-only-folder install test was not run on this machine; CI runs it".

Checked with no finding

Short names above: "plan" is /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md, and "source" is source.md in the same folder. Code and test paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1766/ (installer code in src/superclaude/cli/).

- **Refusing the folder behind a linked `.claude`:** I traced chains of links and found no new way in beyond the limit already stated. A `.claude` linked to a parent of the project is already refused (init_lite.py:213-217). With no `.claude`, resolving it returns the same path.
- **Case "linked-claude":** it fails on today's code, where `README.md` inside the real folder is replaced (init_lite.py:276-278, 233). It also fails with the helper as printed and passes once repaired.
- **Case "claude-md-link":** it fails today (the run exits 0) and fails again if the old protected-path check is dropped, even if the helper were given the file instead of its folder.
- **Counts:** nine failing and five passing is correct.
- **Report write when `.claude` is a link:** the report goes under `.dev/`, the old check protects it (init_lite.py:247-251), and a refused run never reaches it.
- **By-hand run:** the capture tool starts the command with the inherited environment (evidence/cli.py:136-138) and passes exit code 1 through (lines 295, 343). `.venv/bin/superclaude` exists. If the capture tool itself runs under the temporary home, it falls back to the checkout's copy of its rules (lines 76-80).
- **The left-out test:** the other test runs of `install` and `update` through the command line that I searched replace the user-setup step (test_install_retired_mcp.py:514-534, test_install_retired_files.py:656-672, test_update_command.py:35-61). CI's test command excludes only one other file (.github/workflows/test.yml:122).
- **New note assertions:** the words match install_core.py:117-121, the current agent and template messages do not already contain them, and the list reader stops at the blank line before the folder footer.
- **Outside this plan, not graded:** the temporary file in `_atomic_write` (init_lite.py:230-232) is not checked for being a planted link; exploiting it needs a guess at the process number.

I ran nothing: these results come from reading files, and the behaviour of `uv`, pytest and Python 3.13 comes from my own knowledge of them.
