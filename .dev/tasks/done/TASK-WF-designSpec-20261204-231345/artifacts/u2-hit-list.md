# U2 hit list (Task 16, issue 1142)

Sorted hits of `tests/skills/test_turn_end_marker.py` on this tree, each with its case and reason.
Case a: uses `AskUserQuestion` (the sweep already detects it). Case b: not a pause of the skill
(exempt, permanent reason in `EXEMPT`). Case c: really awaits a decision (a marker sentence was
added, in the pinned form of `launch-prompt.md:24`).

| # | Hit | Case | Reason / change |
|---|---|---|---|
| 1 | `src/superclaude/commands/coordinator.md:43` | c | The coordinator waits for the person's typed go at the merge gate. Marker sentence added to the line. |
| 2 | `src/superclaude/skills/ccsession-tag/README.md:1019` | b | Text the person pastes into their own session as a prompt. Exempt. |
| 3 | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350` | c | Phase D waits for explicit user sign-off. Marker sentence added; the same file's remediation offer and the Phase C refactor-or-accept question (both inside the seed range, both really await an answer) got the same sentence. |
| 4 | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135` | c | The `--interactive` batch waits for the user's response (auto-proceed otherwise). Marker sentence added to the interactive branch only. |
| 5 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39` | c | A missing pipeline selector stops and asks (the unattended branch asks nothing and is unchanged). Marker sentence with the options `create` and `run`. |
| 6 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31` | c | Table row for the merge gate wave: the waiting message ends with a `DECISION NEEDED:` line. The ref `refs/merge-gate.md` also got one sentence. |
| 7 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104` | c | Same as hit 1 (the Will list of the skill). |
| 8 | `src/superclaude/skills/sc-git-protocol/refs/submodule.md:48` | c | `detached-new-commits` stops and asks the person. Marker sentence added; mirrored byte for byte under `plugins/superclaude/skills/`. |
| 9 | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98` (now `:100`) | c | The commit-step STOP asks the person to abandon or adopt a boundary; it is a real pause, not only a re-ask. A sentence was added to the Display block and to the Record line, scoped to the waiting STOP (the `--unattended` STOP asks nothing and gets no marker); mirrored under `plugins/superclaude/skills/`. |
| 10 | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:201` | b | A status line the claim prints about a worktree agent that waits at a plan boundary; not a pause of this skill. Exempt. |
| 11 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93` | b | Issue body text that a later agent reads. Exempt. |
| 12 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63` | b | Same as hit 11. Exempt. |
| 13 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79` | b | Same as hit 11. Exempt. |
| 14 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45` | b | Same as hit 11. Exempt. |
| 15 | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35` | already compliant | Carries the marker in its own block; no exemption. |
| 16 | `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171` | c | The report that waits for a "yes" now says the message ends with a `DECISION NEEDED:` line. |

Not changed (no marker sentence): any branch that only reports or auto-proceeds.
`commands/auggie-review.md:134` is not a hit of the five patterns, so no edit was needed.

## V6 (does the plugin mirror hold skill files?)

Yes. `plugins/superclaude/skills/` holds `sc-git-protocol` and `sc-implement-protocol` (and
`sc-closeout-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol`, `sc-workflow-protocol`,
`confidence-check`). Both were byte-identical to `src/` before the change; the two edited files
(`sc-git-protocol/refs/submodule.md`, `sc-implement-protocol/refs/commit-step.md`) were copied byte
for byte. `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_protocol.py`) and
`test_plugin_ships_managed_implement_protocol_and_helper`
(`tests/commands/test_workflow_command.py`) both pass (2 passed).

## sync-dev and verify-sync

`make sync-dev` ran in the resumed session on 2026-12-08 (exit 0; the earlier session's guard had
refused it). It wrote only the gitignored `.claude/` copies. `make verify-sync` then printed
`All components in sync.` (exit 0, `t16-verify-sync.log`). No `.claude/` path is staged
(`git status --short` shows none).

Gate evidence in this folder: `t16-lint.log` (`make lint`, exit 0), `t16-skills-test.log`
(`uv run pytest tests/skills -q`: 4817 passed, 2 skipped, 2 xfailed) and `t16-verify-sync.log`.
The two V6 tests (`test_plugin_skill_folder_is_byte_identical`,
`test_plugin_ships_managed_implement_protocol_and_helper`) pass (2 passed).

`make test` ran twice on the whole repo. First run, `t16-make-test.log`: exit 2, 33857 passed and
2 failed (`tests/cli/eval/test_claude_process_adapter.py`, both "No module named ruff" in this
checkout's `.venv`, an environment gap that no T16 file touches); the log is kept as it was. After
`make install` (`uv pip install -e ".[dev]"`, which writes only to `./.venv`; log
`t16-make-install.log`) the two tests pass (13 passed), and the second run,
`t16-make-test-rerun.log`, ends `33859 passed, 70 skipped, 2 xfailed` with `make test exit=0`.
(`t16-ruff-rerun.log` is an earlier check of the same two tests with ruff supplied by `uv run
--with ruff`.)
