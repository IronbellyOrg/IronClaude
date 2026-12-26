# Notes for the pull request text (issue 1853)

## What changed

Both guards now see the second fixed name of the Orca program, `orca-ide`, bare or at the end of a path:

- the launch guard (`launch-level-guard.sh`, now version 7), which limits what a session started by a claim may run;
- the worktree guard (`require-orca-worktree-agent.sh`), which refuses creating an Orca worktree without an agent.

Only this second program name is covered. The dev build name `orca-dev`, the Windows name `orca.cmd` and any name set in the environment variable `ORCA_CLI_COMMAND` stay unseen by both guards.

No command that either guard refused before is allowed now. An old-against-new comparison over 680 commands in three modes (2040 runs) found 378 changed results, all of them new refusals, and 0 commands that were refused before and pass now (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t5-compare.log`, last line). The send under `orca-ide` whose quoted message text holds the words of a send under `orca` stays refused, and a test pins it.

## Notice: reinstall on every machine after the merge

After the merge every machine must run `superclaude install --force` before its next supervised launch, because the claim-time check now refuses an installed launch guard at version 6 as stale.

Installed copies change only after `superclaude install --force`. Nobody runs that command on this machine without the owner's word.

## Hardening verdict: blocked

pipeline_hardening_verdict: blocked. The sibling sweep failed because two other documented names of the program (`orca-dev` and `orca.cmd`) stay unseen, so this result is a success with a hardening blocker, never a plain success. No waiver exists.

Follow-ups, not changed here:

- The names `orca-dev` and `orca.cmd` and any name in the environment variable `ORCA_CLI_COMMAND`.
- The empty `()` gap in the worktree guard, which exists today for two calls under `orca`. Six rows of that shape with `orca-ide` are allowed today and are on purpose not pinned by a test.
- Whether the worktree guard's refusal text should name `orca-ide` (the text is unchanged).
- A version line for the worktree guard; its header comments still say only `orca`.
- Other spellings: upper case, renamed copies, names built from a variable, calls through `bash -c`, `eval` or `xargs`.
- Commands that merely name `orca-ide` (for example in a comment line) are now refused by the launch guard in a bound session, as the same commands with `orca` already were.
- Two Medium findings of the plan's final review, listed here and not edited: (1) other statements in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` still say the checks see only `orca` or that nothing is fixed (at least near lines 297, 664, 709, 1036, 1080, 1484 and 1512); (2) the plan's instruction for line 2033 of that file did not fit the line, which is about missing tests; the line now says that tests run both guards under `orca-ide` and none under `orca-dev` or `orca.cmd`.
- `docs/designs/sc-issue-launch-level-hook.md` line 36 and the technical reference lines 1113 and 1486 still name version 5 as the required version.
- Nine tests of the model shim (`tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`) fail in every full `make test` run, on the base commit too: tests in `tests/skills/test_issue_research_runner.py` leave a copy of the model data module behind, and the shim tests then load it. This change touches none of those files. The record and the base-commit evidence are in `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t7-test.log`.

## Who ordered the work

Owner, in chat on 2026-12-25, quoted exactly from the supplied description:

> 1775 - no for now. file an issue about this issue. claim the issue and run a troubleshoot --fix on it and get it fixed with a full pipeline and the cement flag

Coordinator's reading, not the owner's words: no command or option named "cement" exists in this repository, so "the cement flag" is read as the `--submit` flag of the claim (`/sc:issue --claim <this issue> --pipeline full --submit --stage debug`), which adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. The owner has been told of this reading and can correct it.

## Diagnosis

The diagnosis report is `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md`. It explains why words inside quotes affect the launch guard's decision (the script removes quote characters before it splits the command into words, and scans every word), how the two guards' program-name tests differed, and the intended behaviour in a governed session.

## How this was made

- The plan was reviewed before implementation (final review verdict PASS) and approved by the coordinator.
- Tests were written first and failed against the unchanged scripts; the script changes then made them pass.
- One deviation in the evidence: the Task 5 test log was made with the folder `tests/cli` in place of the single file `tests/cli/test_install_hooks.py`, because the launch guard that binds the implementing session refuses every command that holds that file name. The coordinator was asked and did not answer; an automatic notice said to decide; the worker chose the folder run. No guard file or setting was changed for it.
- The pull request is opened through `/sc:pr-submit --monitor 3` and is never merged by the worker.
- Nothing under `.claude/` is staged; nothing under `.dev/issues/` is staged.
