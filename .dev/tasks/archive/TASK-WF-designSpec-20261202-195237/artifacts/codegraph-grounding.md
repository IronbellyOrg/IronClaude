# Codegraph grounding for TASK-WF-designSpec-20261202-195237

## Run state

- index_state: not re-checked in this run. This package is the second plan (regenerated after a review, see section 12 of `./source.md`). The readiness check of the first plan (package `TASK-WF-designSpec-20261202-183008`, archived) read `fresh` at 2026-12-02T18:31:36Z (0 added, 0 modified, 0 removed). The codegraph server was disconnected in the review that followed, so this run used Read, Grep and Glob only (the permanent floor).
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- access: floor only in this run
- tokens: `graph:absent` for every new lookup of this run. The facts below that changed since the first plan were read in the real files by the review's readers and by this run (listed under Pre-check).

## Resolved symbols

| Symbol or file | Location (read in the file) | Used by the plan in |
|---|---|---|
| `issue_pipeline_group` (click group) | `src/superclaude/cli/issue_pipeline/cli.py:62`; registered as `issue-pipeline` at `src/superclaude/cli/main.py:581-583` | Task 6 |
| `_run_record`, `_EXIT_REFUSED`, `_EXIT_CONFIG` | `cli.py:34-50` (prints `refused:<reason>`, exit 1; a held lock exits 75) | Tasks 6, 7 |
| `handoff_create_command` and its inner `action` | `cli.py:166-260` (ready-fields check `:218-219`, `eff_level` `:220-224`, `paths` `:225-229`, `handoff.create` `:230`) | Task 7 |
| `_input_entry` (hashes one input file; refuses missing and unreadable files) | `cli.py:150-163` | Task 7 |
| `HandoffError` | `src/superclaude/cli/issue_pipeline/handoff.py:109` | Task 7 |
| `bad-level` refusal | `handoff.py:161` (`_need(doc["level"] in LEVELS, "bad-level")`, raised inside `handoff.create`) | Task 7 (the floor check goes after the level is validated) |
| `ERROR_CODES` | `handoff.py:51-62` (types a stored record field; not used for refusals) | Task 7 (no change) |
| `cmd_launch` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1952-2016`; one caller: `build_parser` | Task 9 |
| `stale_prompt`, `check_enforcement`, `run`, `Result`, `launch_result` | `orca_worktree.py:1842-1869`, `:1872`, `:100-170`, `:1822-1839` | Task 9 |
| Wave 5 steps 1 to 6 and the Tasklist locator | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:102-107`, `:109` (step 4 at `:105` sets `Plan boundary` and is not conditional on `--pipeline`; step 5 at `:106` is) | Tasks 1, 11 |
| `Plan boundary: after step <K>` and the stage line | `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md:5-6` | Tasks 1, 11, 12 |
| Closeout criteria source list and pinned phrase | `sc-closeout-protocol/refs/done-check.md:9,15,42`; `templates/done-verdict.md:1,11`; `scripts/settle.sh:476`; pinned by `tests/skills/test_closeout_protocol.py:3858` (in `test_done_check_text_is_in_the_skill`, `:3831`) | Task 17 |

## Dependents

- `handoff_create_command`: no Python caller. Tests that invoke the verb by name: `tests/issue_pipeline/test_handoff_cli.py` (fixture `inputs` at `:26-33` writes placeholder text), `tests/issue_pipeline/test_handoff_concurrency.py:122-157`; claim text only: `tests/skills/test_issue_protocol.py:579`, `tests/skills/test_issue_handoff_agreement.py:87`. Task 8 updates the first two.
- `cmd_launch`: the launch tests of `tests/skills/test_issue_orca_worktree.py` (`launch_scene` `:1368`, `FakeOrca` `:73-130`, `no_launch_happened` `:2661`); `tests/skills/test_issue_l2_install.py:584-632` reuses `FakeOrca` and `launch_scene`. The `superclaude` stub is added in Task 9, the same task as the code change, so no launch test is red between two tasks. `tests/skills/test_launch_prompt_handoff.py` tests `render_prompt` only.
- `stale_prompt` and `check_enforcement`: shared with `cmd_enforce`; the new check is in `cmd_launch` only.
- `issue_pipeline_group` registration: `tests/cli/test_issue_pipeline_registered.py:10`.
- Closeout source list: `tests/skills/test_closeout_protocol.py` (harness `DEFAULT_CRITERIA` `:1085`, `MALFORMED` `:1735`, `make_world` `:1103-1132`); the plugin mirror test `test_closeout_plugin_mirror_is_a_byte_copy_of_src` is at `tests/commands/test_closeout_command.py:135`; `docs/designs/sc-closeout.md:23,346,351`.
- Stage text (not to be changed): `refs/claim.md` Wave 5 steps 1, 2, 4, 5 and the Tasklist locator; `refs/chains.md` "Criteria carry rule." and "Stage chains by level"; the stage line of `templates/next-steps.md`; all of `templates/launch-prompt.md`. Existing tests that read them: `tests/skills/test_issue_protocol.py:1316-1334` and the default-level tests at `:1024-1049`.
- `PLAN_SECTIONS_RULE` (`tests/skills/test_issue_worker_agents.py:34-40`) is the sentence at `refs/create.md:82`.

## Pre-check

Run after the gate passed (read-only; Grep and Read, because the files are markdown or shell and are not indexed). Result: 19 tasks checked.

- Files named by tasks exist: the same 30 files as in the first plan (read in the first plan's pre-check), plus `src/superclaude/cli/issue_pipeline/handoff.py` and `tests/skills/test_issue_l2_install.py`. Files the tasks create: `src/superclaude/cli/issue_pipeline/route_floor.py` and `tests/issue_pipeline/test_route_floor.py`.
- Facts re-read in this run for the second plan: `claim.md:102-107` (steps 2, 4, 5, with step 4 not conditional), `templates/next-steps.md:5-6`, `tests/skills/test_closeout_protocol.py:3858` (the pinned phrase) and `done-check.md:9`. The other anchors were read in the first plan's pre-check and confirmed by three independent reviewers of the review (`.dev/reflect/pre-designSpec-20261202184122/REPORT.md`).
- Dependents no task names: three user docs (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`), left out on purpose and stated in the plan Constraints as a follow-up for the owner.
- graph tokens for this step: `graph:absent`.
