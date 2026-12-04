# Codegraph grounding for TASK-WF-designSpec-20261202-183008

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-02T18:31:36Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- access: mcp (lookup tools listed)
- tokens: none for the readiness check. Lookups that returned only definitions or nothing: `graph:empty` for callers of `handoff_create_command` (a click command, invoked by name from tests and from the claim text, not by a Python call), and `graph:truncated` was not hit. Markdown files (the skill text, the closeout refs, `settle.sh` is shell) are not indexed, so every claim about them was read with Read or Grep.

## Resolved symbols

| Symbol or file | Location (read in the file) | Used by the plan in |
|---|---|---|
| `issue_pipeline_group` (click group) | `src/superclaude/cli/issue_pipeline/cli.py:62`; registered as `issue-pipeline` at `src/superclaude/cli/main.py:581-583` | Task 6 |
| `_run_record`, `_EXIT_REFUSED`, `_EXIT_CONFIG` | `cli.py:34-50` (prints `refused:<reason>`, exit 1; a held lock exits 75) | Tasks 6, 7 |
| `handoff_create_command` and its inner `action` | `cli.py:166-260` (ready-fields check `:218-219`, `eff_level` `:220-224`, `paths` `:225-229`, `handoff.create` `:230`) | Task 7 |
| `_input_entry` (hashes one input file) | `cli.py:150-163` | Task 7 |
| `HandoffError` | `src/superclaude/cli/issue_pipeline/handoff.py:109` (a closed refusal; 12 callers inside `handoff.py` and `cli.py`) | Task 7 |
| `ERROR_CODES` | `handoff.py:51-62` (types a stored record field; not used for refusals) | Task 7 (no change) |
| `cmd_launch` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1952-2016`; one caller: `build_parser` (`:2093`, `launch` subcommand `:2119-2124`) | Task 9 |
| `stale_prompt` | `orca_worktree.py:1842-1869`; callers `cmd_launch`, `cmd_enforce` (`:1913`) | Task 9 (insert after its call at `:1984-1986`) |
| `check_enforcement` | `orca_worktree.py:1872`; call at `:1990` | Task 9 (insert before it) |
| `run`, `Result` (subprocess helper, never raises) | `orca_worktree.py:100-170` | Task 9 |
| `launch_result`, `emit`, `finish` | `orca_worktree.py:1822-1839`, `:209`, `:1956` | Task 9 |
| `render_prompt`, `cmd_prompt` | `orca_worktree.py:860-960` | not changed |
| `_is_allowed_actor`, `unchanged_since`, `reads.py` projections | exist; no longer used by this design | not touched |
| Closeout criteria source list | `sc-closeout-protocol/refs/done-check.md:9,15,42`; `templates/done-verdict.md:1,11`; `scripts/settle.sh:476` | Task 17 |

## Dependents

- `handoff_create_command`: no Python caller (graph:empty, confirmed with Grep). Tests that invoke the verb by name: `tests/issue_pipeline/test_handoff_cli.py` (fixture `inputs` at `:26-33` writes placeholder text), `tests/issue_pipeline/test_handoff_concurrency.py:122-157` (writes the input names as file text), `tests/skills/test_issue_protocol.py:579` and `tests/skills/test_issue_handoff_agreement.py:87` (claim text only). All except the last two need valid input files once the hook exists (Task 8).
- `cmd_launch`: the launch tests of `tests/skills/test_issue_orca_worktree.py` (`launch_scene` `:1368`, `run_launch` `:1406`, `issue_dir` fixture `:340-347` writes `summary` and `steps`). They run the script as a subprocess with a fake `orca` first on PATH (`FakeOrca`, `:73-130`). A real `superclaude` on PATH would run the new check on the placeholder files, so Task 10 adds a pass-through `superclaude` stub to `FakeOrca`. `tests/skills/test_launch_prompt_handoff.py` tests `render_prompt` only and is not a launch test file.
- `stale_prompt` and `check_enforcement`: shared with `cmd_enforce` (the coordinator path); the new check is in `cmd_launch` only.
- `issue_pipeline_group` registration: `tests/cli/test_issue_pipeline_registered.py:10`.
- Closeout source list: `tests/skills/test_closeout_protocol.py` (verdict harness: `DEFAULT_CRITERIA` `:1085`, `MALFORMED` mutations `:1735`, `verdict_text`, `issue_with_verdict`, `make_world`); `tests/commands/test_closeout_command.py:135-152` already pins the plugin mirror byte for byte; `docs/designs/sc-closeout.md:23,346,351`.
- Stage text (not to be changed): `refs/claim.md` Wave 5 steps 1, 2, 4, 5 and the Tasklist locator section; `refs/chains.md` "Criteria carry rule." paragraph and "Stage chains by level" section; the stage line of `templates/next-steps.md`; all of `templates/launch-prompt.md`. Existing tests that read them: `tests/skills/test_issue_protocol.py:1316-1334` and the default-level tests at `:1024-1049`.
- `PLAN_SECTIONS_RULE` (`tests/skills/test_issue_worker_agents.py:34-40`) is the sentence at `refs/create.md:82`, not the sentence at `:80` or the example at `:85` that Task 14 edits.

## Pre-check

Run after the gate passed (read-only; Grep, Read and test -e, because the files are markdown or shell and are not indexed; codegraph answered the symbol lookups above). Result: 19 tasks checked.

- Files named by tasks that exist: 30 of 30 (code, skill text, templates, closeout files and their `plugins/` copies, the design doc, the test files, the companion requirements file, the owner decisions file). Files the tasks create: `src/superclaude/cli/issue_pipeline/route_floor.py` and `tests/issue_pipeline/test_route_floor.py`, neither exists yet.
- Line anchors confirmed in the real files: `refs/claim.md` Wave 5 steps 1 to 5 at lines 102-106, `### Tasklist locator` at 109, Wave 6 step 2 at 119, the `blocked` bullet at 185; `refs/chains.md` carry rule at 18, stage chains at 29, goal section at 43; `templates/next-steps.md` stage line at 6; `refs/create.md` lines 80 and 85; the two feature templates' `Commands, in order:` lines at 45 and 79; `SKILL.md` `handoff_status` at 148 and the `E-ASSIGN-FAILED` row at 192; eight `Stage:` block lines in `templates/launch-prompt.md` (52-73); `settle.sh:476` holds `SOURCES = "fix_approach test_plan acceptance done_when other"`.
- The closeout plugin copies are byte-identical to the source today.
- Dependents no task names: none found. Two dependents were not in the design and are covered by tasks: the placeholder input files of the `handoff-create` tests (Task 8) and the placeholder `summary` and `steps` files of the launch tests (Task 10). `tests/skills/test_issue_handoff_agreement.py:87` and `tests/skills/test_issue_protocol.py:579` read only the Wave 8 command text, which no task changes.
- graph tokens for this step: none new.
