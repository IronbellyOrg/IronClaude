---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261204-054924
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Route floor follow-ups from PR 1107 (issue 1108)

Source: ./source.md
Goal: The seven Medium review findings left open by the route floor work of issue 1083 are each fixed or closed with a stated reason: the coordinator start path runs the same route floor check as `launch`, the guarantee text says a hand-edited launch prompt exempts a claim, the wording and test gaps are closed, and one regression command passes.

## Constraints

- Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.

## Phase 1: Shared pre-start check for launch and enforce

## Task 1: Add start_refusal and use it in cmd_launch and cmd_enforce

Source section 3 (item 7). In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, add `start_refusal(source: Path, wt: Path, number: int) -> str | None` directly after `route_floor_refusal`; it returns `stale_prompt(source, wt, number) or route_floor_refusal(wt, number)`. In `cmd_launch`, replace the two consecutive checks (the `stale_prompt` call and the `route_floor_refusal` call with their comment) by one call to `start_refusal`, keeping the refusal shape `finish(launch_result("failed", [(failed, text)]))`, the order (stale prompt first, then route floor) and the comment that the check reads the worktree copies. In `cmd_enforce`, replace the `stale_prompt` call by `start_refusal` and build the refusal the same way as today (`launch_result("failed", [("W-LAUNCH-FAILED", text)])`, `layers` null). Update the `cmd_enforce` docstring and its inline comment to say it also runs the route floor check and still writes no pending record, no launch entry and no `launch-result.json`. `stale_prompt` and `route_floor_refusal` have no other caller than these two commands, so no other file changes.

Acceptance criteria:
- `start_refusal` exists once in `orca_worktree.py`; `stale_prompt(` and `route_floor_refusal(` are called nowhere except inside `start_refusal`.
- `cmd_launch` still refuses a stale prompt first and a route floor violation second, with the same `W-LAUNCH-FAILED` detail text as before, and writes `launch-result.json` through `finish` as before.
- `cmd_enforce` on a worktree whose `next-steps.md` breaks the floor returns status `failed`, warning `W-LAUNCH-FAILED`, a detail containing `route floor: <reason>` and `layers` null, and writes nothing.
- The existing launch and enforce tests still pass: `uv run pytest tests/skills/test_issue_orca_worktree.py -k "route_floor or enforce or launch"`.

## Task 2: Test the route floor check in enforce

Depends on: Task 1

Source section 3, Tests (item 7). In `tests/skills/test_issue_orca_worktree.py`, change `run_enforce` (next to `test_enforce_ok_changes_nothing_and_starts_no_agent`) to accept `**env: str` and pass it to `fake.env(SC_ORCA_SHIM_INTERVAL="0", **env)`, as `run_launch` does. Add four tests after `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source`, using the existing `launch_scene`, `floor_files`, `REAL_FLOOR`, `FLOOR_BAD_STEPS`, `ROWS`, `folder_bytes`, `launch_calls` and `no_launch_happened`-style checks of that file: the floor-breaking chain is refused with `route floor: missing-brainstorm`, `layers` null, unchanged claim folder bytes and no launch call; a missing `superclaude` command (`fake_orca.path_without("superclaude")` as `PATH`) gives `route floor: not checked`; the held chain `ROWS["Feature, complex"]` with the real check gives status `ok`; a rendered `Stage: spec. ` line written to both the claim folder prompt and the worktree prompt exempts a floor-breaking chain.

Acceptance criteria:
- Four new `test_enforce_*` tests exist in `tests/skills/test_issue_orca_worktree.py`; the floor-breaking chain test and the missing `superclaude` test fail when the `start_refusal` call in `cmd_enforce` is replaced by `stale_prompt` alone.
- `run_enforce` keeps its existing callers working: the existing `test_enforce_ok_changes_nothing_and_starts_no_agent`, `test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned`, `test_enforce_fails_with_w_enforcement_absent_and_names_the_condition`, `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source` and `test_enforce_without_a_worktree_record_fails` pass unchanged.
- `uv run pytest tests/skills/test_issue_orca_worktree.py -k enforce` passes.

## Phase 2: Contract and claim text

## Task 3: State the route floor check in H2 and H6 of the worker contract

Depends on: Task 1

Source section 3, Contract and claim text (item 7). In `src/superclaude/core/WORKER-CONTRACT.md`, in step H6 (Enforce and reserve) add after the sentence that `enforce` must return `ok` and writes no pending record: `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. In step H2 (Validate), where it says `enforce` runs the same stale-prompt comparison as `launch`, add that it also runs the same route floor check, which judges the worktree's own `next-steps.md` that H2 does not hash. Do not put the word `full-submit` in H6 and keep the `adopt-create` wording of H6.

Acceptance criteria:
- H2 and H6 in `src/superclaude/core/WORKER-CONTRACT.md` both name the route floor check of `enforce`.
- `uv run pytest tests/skills/test_issue_handoff_agreement.py tests/skills/test_issue_protocol.py` passes (the H1 to H10 order, the H2 hash sentence and the H6 `adopt-create` and no `full-submit` rules are unchanged).

## Task 4: Say that a hand-edited prompt and enforce are covered in the guarantee

Depends on: Task 1

Source section 2, Required text changes (item 1), and section 3 (item 7). In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, in the paragraph that starts `What the check guarantees` (Wave 5, after step 2a): change `` `handoff-create` and `launch` refuse `` to `` `handoff-create`, `launch` and `enforce` refuse ``; change the end of the Not covered list to `` a typed `--stage`, a launch prompt edited by hand to hold a `Stage:` line (the check reads that line as proof of a typed `--stage`), an agent started outside `launch` and `enforce`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order ``. In `tests/skills/test_issue_protocol.py`, add `"a launch prompt edited by hand"` to `GUARANTEE_LIMITS`. Use no overclaim word of `GUARANTEE_OVERCLAIMS`.

Acceptance criteria:
- The guarantee paragraph names `enforce` among the commands that refuse and names a hand-edited launch prompt as not covered.
- `GUARANTEE_LIMITS` holds the new phrase, and `test_route_floor_guarantee_problems_catch_each_mutation` fails if that sentence is removed from the paragraph.
- `uv run pytest tests/skills/test_issue_protocol.py -k "route_floor or guarantee"` passes, and `guarantee_problems` still reports nothing for the edited paragraph.

## Task 5: Reword step 4a and pin the wording

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, step 4a (Wave 5): replace `keep its `next_steps_sha256` and its result line for Wave 6` by `keep its `next_steps_sha256` and the `floor` and `reason` values it prints for Wave 6`, because `route-floor check --json` prints one JSON object and no result line (source section 4, item 5). In `tests/skills/test_issue_protocol.py`, in `test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5`, add assertions that `result line` is not in the step 4a line and that the line names `floor` and `reason`. The Wave 6 sentence about the claim comment (`the route floor result`) stays as it is.

Acceptance criteria:
- Step 4a no longer contains the words `result line` and names `floor` and `reason`.
- `uv run pytest tests/skills/test_issue_protocol.py -k step_4a` passes and fails when the old wording is restored.

## Task 6: Pin the Feature complex clause of step 2a

In `tests/skills/test_issue_protocol.py`, in `test_route_floor_step_2a_sits_between_wave_5_steps_2_and_3`, add `assert "the Feature complex row when either cannot be read" in block` (source section 4, item 3). The phrase is already in step 2a of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, so no text changes.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -k step_2a` passes.
- Removing the parenthesis `(the Feature complex row when either cannot be read)` from step 2a makes that test fail.

## Phase 3: Docstrings and comments

## Task 7: Correct the stage block docstring and comment in route_floor.py

In `src/superclaude/cli/issue_pipeline/route_floor.py`, edit the docstring of `stage_of_prompt`: replace `so only the block that the code rendered counts` by text that says any line `Stage: <stage>. ` in the prompt counts, that the function cannot tell a line the render step wrote from one added by hand, and that a hand-edited prompt therefore exempts the claim (source section 2, item 1). Edit the comment above `_STAGE_BLOCK` (`A rendered stage block of templates/launch-prompt.md (the code writes it, never the agent).`) so it no longer says the agent never writes it. No regular expression and no behavior changes.

Acceptance criteria:
- The docstring and the comment match the behavior of `stage_of_prompt` and `decide` (the stage exemption at the start of `decide`).
- `uv run pytest tests/issue_pipeline/test_route_floor.py` passes unchanged, including the tests that call `stage_of_prompt` and `decide` with a launch prompt text.

## Task 8: Correct the order comment in handoff-create and pin the order

In `src/superclaude/cli/issue_pipeline/cli.py`, in `handoff_create_command.action`, replace the comment before `_route_floor_gate(texts)` (`The floor check runs after every refusal made above ...`) by one that says the check runs after the refusals this function makes (`input-missing`, `input-unreadable`, `ready-fields-missing` and the `--submit` `bad-level`) and before the setup refusals inside `handoff.create` (`bad-repo`, `bad-stage`, an unknown level as `bad-level` and the rest), so an input that breaks the floor and also carries a `handoff.create` fault reports `route-floor` (source section 4, item 4). In `tests/issue_pipeline/test_handoff_cli.py`, add a test next to `test_an_unknown_level_with_a_violating_chain_is_bad_level` that creates a handoff with `--repo not-a-repo` (rejected by `_REPO` in `src/superclaude/cli/issue_pipeline/handoff.py`): with the violating chain `NO_BRAINSTORM` for `FEATURE_COMPLEX` the output is `refused:route-floor`, with the held chain `HELD` it is `refused:bad-repo`, and no record is written in either case.

Acceptance criteria:
- The comment in `cli.py` matches the code order of `handoff_create_command.action`.
- The new test passes and fails when `_route_floor_gate(texts)` is moved after `handoff.create`.
- `uv run pytest tests/issue_pipeline/test_handoff_cli.py` passes.

## Phase 4: Network test and regression run

## Task 9: Assert the refusal text in the network test and run the regression command

Depends on: Task 8

In `tests/issue_pipeline/test_handoff_cli.py`, in `test_handoff_create_makes_no_network_call`, change the last line so the refusing call is stored as `res`, asserts `res.exit_code == 1` and asserts `res.output.strip() == "refused:route-floor"`; a patched `AssertionError` also gives exit 1 but prints no such text (source section 4, item 6).

Acceptance criteria:
- The test asserts the refusal text, so it tells an exit 1 caused by the route floor refusal apart from an exit 1 caused by the `AssertionError` that the `refuse` stub raises (that case prints no `refused:route-floor`).
- The regression command of item 2 passes: `uv run pytest tests/issue_pipeline tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py`.
- `make sync-dev` then `make verify-sync` pass, and `make lint` passes.
- `git status --short` shows no path under `.claude/` as staged.
