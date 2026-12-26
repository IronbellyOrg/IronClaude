review: 3 of 4

## Evidence block

The changed lines come from the coordinator's saved `diff -w` (`artifacts/reflect-2/rereview-diff.txt`). For long lines only the changed part is quoted. I checked key fragments of each side against the candidate and the baseline with search, and the roles are not swapped.

**BEFORE (baseline)**

```text
< slug: TASK-WF-plan07SmallGuard-20261226-052357
< The four cases of `test_scaffold_refuses_a_link_into_the_claude_folder` are its check
< Each pytest command a task of this plan names is started as
< While building, run only the affected test files.
< and a `--dry-run` run with `--scaffold` was not tried.
< parametrized over four cases
< It asserts in all four cases:
< In the cases "project-guidance", "refs" and "entry-link"
< (in case "refs" and "entry-link", `SKILL.md` must not have been written before the refusal)
< these seven cases failing: all four cases of
< the seven failing cases named above
< answers true as soon as a step lies in `<project root>/.claude`.
<     """True when following ``folder`` one link at a time touches ``root/.claude``."""
<         if here.is_relative_to(claude):
< `uv run superclaude init-lite --context-optimized --scaffold --project-root <that project>` is run through
< including all four cases of
< as the test asserts in all four cases
< `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q` passes without an edit to those files
```

**AFTER (candidate)**

```text
> slug: TASK-WF-plan07SmallGuard-20261226-062049
> Two departures from the source, found by the review of this plan
> The six cases of `test_scaffold_refuses_a_link_into_the_claude_folder` are its check
> Each pytest run on this machine is started as
> While building, run only the test files a task names.
> Every pytest run on this machine, whoever starts it (a task, the executor's own checks, a reviewer, the full run), starts with the command prefix above and passes `--deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`
> Before it, the same command with `--collect-only -q` added reports `1 deselected`; if it does not, the full run is not started.
> was left out of every local run because it starts real outside programs
> parametrized over six cases
> Case "linked-claude": the project's `.claude` folder is moved to `tmp_path / "real-claude"` and `.claude` is a link to it.
> Case "claude-md-link": `.dev/superclaude/project-guidance/` is a real folder and `SKILL.md` inside it is a link to the project's `CLAUDE.md`.
> It asserts in all six cases:
> In the cases "project-guidance", "refs", "entry-link" and "linked-claude"
> (in the cases "refs", "entry-link" and "linked-claude", `SKILL.md` must not have been written before the refusal)
> these nine cases failing: all six cases of
> the nine failing cases named above
> or in the folder `.claude` links to
>     real = claude.resolve()
>         if here.is_relative_to(claude) or here.is_relative_to(real):
> there is no second `uv run`, which would create `uv`'s cache folder in the seeded home.
> including all six cases of
> as the test asserts in all six cases
> --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback` passes and its result line says `1 deselected`.
```

## Prior blocking findings

**B1 (the scaffold check let a write through when `.claude` is itself a link): resolved.**

Deciding text: `real = claude.resolve()`, `if here.is_relative_to(claude) or here.is_relative_to(real):`, and the two new cases.

- **Case "linked-claude" is refused by the repaired helper.** The helper reads `refs` as a link into `real-claude/skills/x`, walks that path, and stops at `real-claude` through the new `real` test. The check happens before any write, so `SKILL.md` and the report are not created.
- **Only the new line catches it.** The old check follows `refs/README.md` through to the missing `missing.md` outside `.claude`, so it allows the write (`init_lite.py:206-218`).
- **It fails on today's code.** Today the command exits 0 and replaces the `README.md` link inside the real folder (`init_lite.py:229-233`, `:275-281`).
- **Case "claude-md-link" also fails on today's code.** `SKILL.md` already exists and is skipped, `refs/README.md` is written, and the command exits 0.
- **It pins the old check.** The old check refuses `SKILL.md` because it ends at `CLAUDE.md`. The helper does not, so a build that drops the old check fails this case.
- **The tests that must stay unchanged are not newly refused.** When `.claude` is an ordinary or missing folder, `real` is the same path as `claude`.

**B2 (the by-hand acceptance line could not pass): resolved.**

Deciding text: `there is no second `uv run``.

`uv run` keeps the caller's home, and `env` changes `HOME` only for `superclaude`. A refused `init-lite` run writes nothing there. The evidence command only reads from the home folder (`evidence/cli.py:74-90`) and stores its raw copy under the repository. The before and after listings of the seeded home can therefore match.

**B3 (test runs could start real outside programs): resolved.**

Deciding text: the "Every pytest run on this machine" sentence, the spelled full run and dependents commands, and `make test` and a bare `uv run pytest` "are not used".

- **The test id is right.** It is a plain, unparametrized function (`test_install_failures.py:117`), and the installed pytest deselects by id prefix (`_pytest/main.py:485-499`).
- **The preflight line will appear.** With `--collect-only -q`, pytest prints `N/M tests collected (1 deselected)` (`_pytest/terminal.py:1531`).
- **The commands are valid.** `.venv/bin/pytest` exists, so `uv run env ... pytest` finds it.
- **No other part of the dependents run reaches the real installer's outside programs.** `test_update_command.py:35-61` replaces the plugin, browser, Orca and codegraph steps. A search of `test_cli_install.py` found no call to the `install` command.
- **No contradiction.** The criteria that leave the option out are covered by "The criteria below leave the `--deselect` out". A search of the pre-commit file found no hook that runs pytest.

## Findings

**F1. Medium: the evidence command still names the archived package.** origin=unchanged; it became wrong because of the changed line `> slug: TASK-WF-plan07SmallGuard-20261226-062049`.

- **Plan line 31:** `--owner TASK-WF-plan07SmallGuard-20261226-052357 -- <command>`.
- **Wrong outcome:** the builder files the raw copies of the failing run, passing run and by-hand run under `.dev/evidence/TASK-WF-plan07SmallGuard-20261226-052357/`, the folder name of the replaced package (`evidence/spool.py:132`).
- **Rule it breaks:** the owner name is the package id (`sc-implement-protocol/refs/evidence.md:5`).
- **Why not blocking:** the summaries are still written to this package's `artifacts/`, and no acceptance check reads the name.
- **Fix:** replace `052357` with `062049` in that option.

**Answers to the four requested checks**

- **(a) Helper and new cases:** confirmed by reading the code, as under B1.
- **(b) Counts:** they agree. Six scaffold cases, plus the reuse test, plus the agents and templates rows, make nine failing. The broken-copy guard, the core row and three unedited-file cases make five passing. The case lists in the assertion bullets are complete and consistent.
- **(c) By-hand command:** it can meet its acceptance line, as under B2.
- **(d) Deselect rule:** it is stated for every pytest run, as under B3. It is an instruction in the plan, not something the machine enforces.

## Follow-up candidates

- F1 (Medium): the old package name in the `--owner` option on plan line 31.

The three earlier Medium findings and the one Note were left for the separate pass, as instructed. I did not report or count them.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

(The count of 1 is F1: its severity label is MAJOR, its grade is Medium, and it is deferred to follow-up.)

**Covered:** the saved diff, the candidate, the earlier report and the source. I read `init_lite.py`, `test_init_lite.py`, `test_install_failures.py`, `evidence/cli.py` and `pyproject.toml`. I read or searched the relevant parts of `install_user_setup.py`, `test_update_command.py`, `test_cli_install.py`, `test_install_keep.py` and the installed pytest.

**Not checked:**
- Nothing was run: no test, no helper, no `diff`, no checksum. Every prediction comes from reading the code.
- I did not search the whole test suite for other tests that start real outside programs.
- I did not confirm that the automatic checks on the pull request actually run the left-out test; the plan only says they are "expected to".
- My progress message to the coordinator was blocked by the launch guard. I did not retry it, so this reply is the only copy.

## Findings block

```findings-v1
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "--owner TASK-WF-plan07SmallGuard-20261226-052357 -- <command>", "refs": [], "claim": "Medium: The Constraints section still passes the archived package's name to --owner, so the builder files the raw evidence copies under that old name instead of this package's id."}
```
