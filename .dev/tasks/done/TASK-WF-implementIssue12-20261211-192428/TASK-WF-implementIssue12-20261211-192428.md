---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue12-20261211-192428
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Add the --frozen-head option to /sc:pr-submit (issue 1276)

Source: ./source.md
Goal: `/sc:pr-submit --monitor 3 --frozen-head ...` reviews a pull request without changing its head: the effective monitor level is at most 1 and the conflict tier is 0 before any wave runs, the plan gate is skipped, the end report says the head is frozen, and 10 named tests prove it. Delivered as one pull request into integration.

## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.

## Phase 1: The flag and the early clamp in the parser

## Task 1: Add the --frozen-head flag and the early clamp to the argument parser

Covers the parsing part of D19.6 and issue 1276 criterion 1. In `src/superclaude/pr_submit/fsm.py` add `frozen_head: bool = False` to `SkillArgs` (class at line 58), add `--frozen-head` as a `store_true` argument in `build_arg_parser` (line 82), and in `parse_args` (line 124) set the returned `monitor` to `min(ns.monitor, 1)` and `conflict_max_tier` to 0 when the flag is set; level 0 stays 0 and no value is accepted. Add four tests to `tests/pr_submit/test_skill_parse.py`, in the style of `test_merge_guard_default_and_choices`: `test_frozen_head_default_off`, `test_frozen_head_clamps_monitor_to_one`, `test_frozen_head_forces_conflict_tier_zero`, `test_frozen_head_takes_no_value`.

Acceptance criteria:
- `parse_args([]).frozen_head` is False and `SkillArgs().frozen_head` is False; the flag does not change the default monitor of 3 or the default conflict tier when absent.
- `parse_args(["--monitor", m, "--frozen-head"]).monitor` is 1 for m in 3, 2 and 1, and 0 for m = 0; the default monitor with the flag also gives 1.
- `parse_args(["--frozen-head", "--conflict-max-tier", "2"]).conflict_max_tier` is 0, also for tier 1.
- `parse_args(["--frozen-head", "x"])` and `parse_args(["--frozen-head=1"])` raise SystemExit, and the takes-no-value test fails if the flag is removed from the parser.
- `uv run pytest tests/pr_submit/test_skill_parse.py -k frozen_head` passes all four tests, and the existing parse tests (34 uses of `parse_args` and `SkillArgs` in that file) still pass unchanged.

## Phase 2: Frozen behaviour in the reference model

## Task 2: Clamp the run configuration and print the frozen report instead of the fix prompt

Depends on: Task 1

Covers D19.2 (the end report), D19.3 and issue 1276 criteria 2 and 3. In `src/superclaude/pr_submit/fsm.py` add a constant `FROZEN_HEAD_REPORT` beside `PROPOSE_PROMPT` (line 49) that says the head is frozen, that nothing was edited, pushed or replied to, and that fixes belong in a separate pull request or a new promoted commit; it must not contain "y/n". Add `frozen_head: bool = False` to `RunConfig` (line 933). Compute the effective ordinal once, as `min(config.monitor_ordinal, 1)` when `frozen_head` is set, and use it at both places that read `config.monitor_ordinal`: `run_skill` (line 1128) and `_run_fallback` (line 1030), so a requested level 3 cannot edit or push through the fallback either. Set `result.proposal` to `FROZEN_HEAD_REPORT` instead of `PROPOSE_PROMPT` at both proposal sites (lines 1055 and 1192) when `frozen_head` is set. Leave `transition`, `evaluate_push_decision`, `models.py`, `run_log.py` and `merge_guard.py` unchanged. Add two tests to `tests/pr_submit/test_autonomy_gates.py`, using `_Recorder` and `_verified` already defined there: `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies` and `test_frozen_head_report_is_not_the_fix_prompt`.

Acceptance criteria:
- With `RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()])` and recorders on `apply_edits`, `do_push`, `do_reply`, `do_resolve` and `do_retrigger`, every recorder has zero calls, `result.push_count == 0`, `result.applied_edits == 0`, no fix commit is modelled and `result.state` is `MonitorState.PROPOSED`. `RunConfig` has no draft-toggle seam (read at lines 962-975), so the draft guard is covered by Task 3.
- The same configuration with `review_state="declined"` and `fallback_findings=[_verified()]` still lets the `invoke_auggie_review` seam be called (the permitted fallback review, design D19.3), while the `apply_edits`, `do_push`, `do_reply` and `do_resolve` recorders stay at zero and `push_count` is 0. The test fails if `_run_fallback` keeps reading the unclamped `config.monitor_ordinal`.
- With `frozen_head=True` the proposal is `FROZEN_HEAD_REPORT`, differs from `PROPOSE_PROMPT`, contains "frozen" and does not contain "y/n"; with `frozen_head` left off the proposal is still exactly "fix these? y/n" (existing `test_t402_l1_emits_exact_proposal` unchanged and green).
- `uv run pytest tests/pr_submit/test_autonomy_gates.py -k frozen_head` passes, and the other 19 files that use `RunConfig` or `run_skill` under `tests/pr_submit/` (for example `test_auggie_fallback.py`, `test_loop_guard.py`, `test_silence.py`) still pass.

## Task 3: Prove the effective level keeps the draft guard inactive

Depends on: Task 1

Covers issue 1276 criterion 4. Add `test_frozen_head_ordinal_leaves_the_guard_inert` to `tests/pr_submit/test_merge_guard.py`, using its existing `engage(...)` helper (line 720) and the matching release helper near line 830: take the `monitor` that `parse_args(["--monitor", "3", "--frozen-head"])` returns, pass it as `ordinal` to `merge_guard.engage_decision` and `merge_guard.release_decision`, and assert both return `A.NOOP` with reason `ordinal`, as `test_engage_row_1_inert` and `test_release_row_1_inert` do for other ordinals. `src/superclaude/pr_submit/merge_guard.py` is not edited.

Acceptance criteria:
- The engage and release decisions for the effective frozen ordinal are `NOOP` with reason `ordinal`, so no draft toggle is requested.
- The same call with `parse_args(["--monitor", "3"]).monitor` (not frozen) does not return the `ordinal` NOOP, so the test fails if the clamp is removed.
- `uv run pytest tests/pr_submit/test_merge_guard.py -k frozen_head` passes and the rest of `test_merge_guard.py` is unchanged and green.

## Phase 3: Protocol and command text

## Task 4: Document the flag in the pr-submit skill and add the Wave 0 clamp bullet

Depends on: Task 1

Covers D19.6 row for `SKILL.md` and PS-1 and PS-1b. In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` make four additions and no rewording of existing text. Add a Required Input table row after the `--merge-guard` row (line 241) for `--frozen-head` (no value, off by default; caps the effective monitor at 1 and the conflict tier at 0; never edits, commits, pushes, replies, resolves, re-triggers or toggles draft state). Add exactly one new Wave 0 bullet after the existing Wave 0 merge-guard hook bullet (line 302) and before the Wave 1 bullet (line 303), beginning `- **Wave 0 frozen head`, saying that the clamp applies before any wave, that the Wave 0 plan gate is skipped when frozen because promotion commits were gated when they entered development (PS-1b, separable), that the end report says the head is frozen and fixes belong elsewhere, and that a large-pull-request fallback review may still post one review comment without changing the head. Add an Output Contract note under the table (after line 277) that a frozen run reports `status` and `run_log_path`, finds findings in the run log events `finding_verified` and `route_decision`, and never offers "fix these? y/n". Add one Will Not Do line (after line 349) that nothing is edited or pushed when `--frozen-head` is set. Add `test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped` to `tests/pr_submit/test_static_grep.py`, modelled on `test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is` in `tests/pr_submit/test_pre_pr_checks.py` (line 271): find the line starting `- **Wave 0 frozen head`, assert it says the clamp applies before any wave and that the plan gate is skipped, and assert it sits after the Wave 0 merge-guard bullet and before the Wave 1 bullet.

Acceptance criteria:
- The new Wave 0 bullet exists once, between the Wave 0 merge-guard hook bullet and the Wave 1 bullet; the Wave 0, Wave 4, Wave 6 and Wave 6b bullets and the Wave 0 plan gate bullet are byte-identical to before (`git diff` on SKILL.md shows only added lines).
- `uv run pytest tests/pr_submit/test_static_grep.py -k test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped` passes, and fails when the bullet is deleted. If the owner drops PS-1b, this test and the plan-gate sentence are revised together, never only one of them.
- `uv run pytest tests/pr_submit/test_pre_pr_checks.py tests/pr_submit/test_merge_guard_protocol.py` still passes, including `test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is`, `test_the_wave0_bullet_is_flat_early_and_ungated` and the head-guard tests.

## Task 5: Document the flag in the pr-submit command file

Depends on: Task 1

Covers D19.6 row for `pr-submit.md`. In `src/superclaude/commands/pr-submit.md` add `[--frozen-head]` to the `argument-hint` (line 8), one Options table row after the `--merge-guard` row (line 55) stating that it takes no value, defaults off, caps the effective monitor at 1 and the conflict tier at 0, skips the plan gate and is typed with `--monitor 3` for a pull request whose head must not change, one item in the Activation context list (line 111), and one clause in the Boundaries "Will Not" paragraph (line 121) that it never edits or pushes when `--frozen-head` is set. Do not edit the existing Usage lines or the `status` enum.

Acceptance criteria:
- `src/superclaude/commands/pr-submit.md` names `--frozen-head` in the argument hint, an Options row, the Activation context and the Will Not boundary, and contains one example of `--monitor 3 --frozen-head --head <branch> --base <branch>`.
- `uv run pytest tests/pr_submit` (command-file pin tests such as those in `test_merge_guard_protocol.py` around lines 692 to 760) still passes with no change to an existing assertion.

## Task 6: Add one paragraph under section 5.2 of the state-machine reference

Depends on: Task 1

Covers D19.6 row for `state-machine.md`. In `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` add one paragraph after the "G-verify is a CONTENT gate" paragraph that ends at line 93 and before heading 5.2a (line 95), saying that a frozen-head run clamps the requested ordinal to at most 1 and the conflict tier to 0 before the three gates are compared, so the gates behave as at L1, that no state, gate or override is added, and that the plan gate is skipped. Use no shell or version-control command tokens and no code-fenced commands.

Acceptance criteria:
- The paragraph exists once in section 5.2 and names the frozen-head clamp, the unchanged gate table and "no new state".
- `uv run pytest tests/pr_submit/test_static_grep.py -k test_tn50_core_pure_no_gh_git_tokens` passes unchanged.

## Task 7: Pin the flag name in the command file, the skill and the state-machine reference

Depends on: Task 4, Task 5, Task 6

Covers issue 1276 criterion 6, first half. Add `test_frozen_head_is_named_in_command_skill_and_state_machine_ref` to `tests/pr_submit/test_static_grep.py` using its `REPO_ROOT` and `SKILL_DIR` constants (lines 26 and 27): assert that `--frozen-head` appears in the command file's argument hint and Options row, in the skill's Required Input row, new Wave 0 bullet and Will Not Do line, and that `refs/state-machine.md` names the frozen-head clamp.

Acceptance criteria:
- The test passes with the three files as edited by Tasks 4 to 6 and fails if any one of the three files loses its mention (check by reasoning over each assertion, one per file and location).
- `uv run pytest tests/pr_submit/test_static_grep.py -k frozen_head` passes both new tests of that file.

## Phase 4: User guides and delivery gates

## Task 8: Document the flag in both user guides and pin it

Depends on: Task 5

Covers D19.6 row for the two guides and issue 1276 criterion 6, second half. In `docs/user-guide/commands.md` add `[--frozen-head]` to the syntax line (line 537) and one short paragraph after the "Merge guard" paragraph (line 550) saying what the flag does, how to type it (`/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch> ...`), that the clamp is a protocol rule the model follows and not a mechanical push block, that findings are recorded in the run log and any fix goes in a separate pull request, and that the plan gate is skipped. In `docs/user-guide/flags.md` add one table row for `--frozen-head` in the PR Submit table after the `--merge-guard` row (line 221), keeping `--merge-guard` as the row directly after `--conflict-max-tier`. Add `test_the_user_guides_document_the_frozen_head_flag` to `tests/pr_submit/test_merge_guard_protocol.py`, modelled on the test at line 768 and using its `GUIDES` constant.

Acceptance criteria:
- The test asserts the syntax line holds `[--frozen-head]`, the commands guide mentions the typed command, "frozen" and the separate-pull-request fix path, and the flags guide has a row starting ``| `--frozen-head` ``; it passes with the guides as edited and fails if either guide drops the flag.
- `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -k test_the_user_guides_document_the_frozen_head_flag` passes, and `test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate` still passes unchanged.
- The delivery gates pass from the repository root: `uv run pytest tests/pr_submit -k 'frozen_head or test_the_user_guides_document_the_frozen_head_flag'` shows all 10 named tests (parameterized cases may add more), `uv run pytest tests/pr_submit` is green, `uv run pytest` shows no new failure against the base (a pre-existing failure is reported with its name, not hidden), `make lint` passes, `make sync-dev` then `make verify-sync` pass, and `git status --short` shows no `.claude/` path except an unchanged `.claude/settings.json` as staged content.
