---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261202-201552
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Route floor for `/sc:issue --claim`, closeout without the Fix approach, and the design carry (issue 1083)

Source: ./source.md
Goal: A claim without `--stage` for a medium or complex feature is refused at claim time, at `handoff-create` and at `launch` unless `/sc:brainstorm` and then `/sc:design` come before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step, and a `/sc:design` step there carries `--output` and the criteria append; `/sc:closeout` stops judging done by the Fix approach; the 651 wording stops presenting the Fix approach as an approved plan; and claims made with `--stage` are untouched. This plan is the second version: it corrects the faults of the first plan listed in section 12 of `./source.md`.

## Constraints

- Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.

## Phase 1: Capture the stage text before anything changes

## Task 1: Add the stage-text pin test

Add a test section to `tests/skills/test_issue_protocol.py` that pins the stage instructions, so a later edit cannot change them unnoticed (owner decision 1, requirements SK-02 and TR-27, `./source.md` sections 3 and 8). Do this before any other task edits the skill text.

Pinned passages (each by the sha256 of its exact text):

- In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: the whole lines of Wave 5 that start `1. Without \`--stage\`: invoke`, `2. Write \`<D>/next-steps.md\``, `4. Set the plan boundary.` and `5. Render the launch prompt`, and the section from `### Tasklist locator (implement stage)` up to the next `## ` heading.
- In `src/superclaude/skills/sc-issue-protocol/refs/chains.md`: the paragraph that starts `Criteria carry rule.` and the section from `## Stage chains by level` up to the next `## ` heading.
- In `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md`: the line that starts `<Only with --stage:`.
- The whole of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`.

Write one helper that extracts the passages by those anchors from the text of the four files and fails if an anchor is missing or not unique. Take the hash values from `git show HEAD:<path>` of each file (HEAD holds the files as they are before this fix; compare with `git show origin/integration:<path>` when that ref exists) and store them as constants in the test.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -k stage_text` passes on the unedited files.
- Changing one character inside any pinned passage of a temporary copy makes the pin test fail (a mutation case inside the test file proves it for at least one passage of each file).
- A missing or duplicated anchor makes the helper fail with the name of the anchor.
- No file other than `tests/skills/test_issue_protocol.py` changes in this task.

## Phase 2: The pure validator

## Task 2: Create `route_floor.py` with the step parser

Create `src/superclaude/cli/issue_pipeline/route_floor.py` (new, package code; requirements FR-01, FR-04, FR-05, `./source.md` section 4.1). It holds frozen dataclasses `Step(number, command, span)`, `ParsedSteps(steps, problems)`, `SummaryFacts(type, complexity)`, `FloorResult(floor, reason, steps, next_steps_sha256)` and the function `parse_steps(next_steps_text) -> ParsedSteps`. Import nothing from the GitHub code in `issue_watch`.

Grammar to implement:

- A line is step-shaped when it matches `^[0-9]+[a-z]?\. `. A parsed step has the form `N. ` followed by a backtick code span at the start; only that first span is judged and the text after it (a parenthetical with `;` in it, for example) is ignored.
- Lines that are not step-shaped (`- Input:`, `Route floor:`, `Plan boundary:`, `Stage:`, `Level:`, the first `/model` line) are never judged.
- The closed problem words are `no-steps` (no step-shaped line), `unparsed-step` (step-shaped with no code span, or a number with a letter such as `3a.`), `duplicate-step-number`, and `shell-step`.
- A span is valid when it is a slash command (`/sc:<name> ...` or `/task ...`), judged by its first token only so quoted arguments may hold any character, or when it is the criteria append. Every other span is `shell-step`. Every slash command other than the build set (see Task 3) is a valid step, for example `/sc:research`, `/sc:analyze`, `/sc:spec-panel`.
- The criteria append must fully match `uv run --no-project python <script> append --criteria .dev/issues/<N>/criteria.md --to <to>`. `<script>` is one of the two script paths named in line 16 of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (read that line and copy the two paths). `<N>` is a number or the literal placeholder `<N>`. `<to>` may be single-quoted and is one of: `.dev/issues/<N>/design-spec.md`; `.dev/brainstorms/<dir>/design-spec.md` with `<dir>` made of letters, digits, `.`, `_` and `-` and neither `.` nor `..`; or the literal placeholder `<brainstorm dir>/design-spec.md`, which contains a space and which the default rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` (lines 12-13) write. Match that placeholder as a unit before any whitespace split.

Acceptance criteria:
- `parse_steps` on the rendered Feature complex row (steps joined with newlines from the row at `refs/chains.md:13`) returns five steps and no problems; the same for the Feature medium row at `:12`.
- `parse_steps` returns no problems for every other default row of the default-chains table of `refs/chains.md` (the table that holds the rows at lines 12-13; read it in the test and split each row on `<br>`).
- A `3a.` line gives `unparsed-step`; two lines numbered `2.` give `duplicate-step-number`; a span that chains a second command with `;` outside a slash command gives `shell-step`; an input with no step-shaped line gives `no-steps`.
- The module reads no file and calls no network or subprocess function (it is a pure function of text).

## Task 3: Add applicability, the stage exemption, the floor rule and `decide`

Depends on: Task 2

Extend `src/superclaude/cli/issue_pipeline/route_floor.py` (requirements FR-02, FR-03, FR-06, FR-07, `./source.md` section 4.1). Add `read_summary(summary_text) -> SummaryFacts`, `applies(facts) -> bool`, `stage_of_prompt(launch_prompt_text | None) -> str | None` and `decide(summary_text, next_steps_text, *, launch_prompt_text=None) -> FloorResult`.

Rules to implement:

- `read_summary` reads the lines `- Type: <feature|bug>` and `- Complexity: <simple|medium|complex> ...` of `issue-summary.md` (the real summary writes the complexity word first, then a parenthetical); an absent line or a word outside the allowed set reads as unreadable (`None`).
- The floor applies when Type is `feature` and Complexity is `medium`, `complex` or unreadable, or when Type is unreadable. It does not apply to Type `bug` (any Complexity) or to `feature` with Complexity `simple`.
- `stage_of_prompt` returns the stage when a line of the launch prompt matches `^Stage: (research|spec|plan|implement|debug)\. ` (the blocks rendered from `templates/launch-prompt.md`); it returns `None` for a prompt with no such line and for `None`. The `--stage` option of the CLI is never an input: Wave 8 always passes a stage and its default is `plan`.
- Order of judgment in `decide`: the stage exemption first (a claim whose prompt carries a stage block returns `not-applicable` with reason `stage` before anything else is looked at); then the parse problems; then the floor when it applies; then the design carry (Task 4) for any chain with a `/sc:design` step. The parse problems apply to every non-stage claim.
- The floor holds when there are no parse problems, `/sc:brainstorm` and `/sc:design` both appear, the first brainstorm comes before the first design, and both come before the first step whose command is `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` (owner decision 5). A chain with no build step holds when brainstorm and design appear in order. Violation reasons, a closed list: the four parse problems, `missing-brainstorm`, `missing-design`, `order` (design before brainstorm, or either after the first build step), and the three words of Task 4.
- Result words are `held`, `violated` and `not-applicable` (reasons `bug`, `simple`, `stage`); there is no `waived`. `next_steps_sha256` is the hex sha256 of `next_steps_text.encode("utf-8")`; `steps` lists the commands only.

Acceptance criteria:
- Eight of the nine rows of the table in `./source.md` section 4.1 give the stated results (the ninth row, the same chain with the append left out, needs `design_carry` and is checked in Task 4): workflow then implement is `violated: missing-brainstorm`; brainstorm, design with `--output`, append, workflow, implement is `held`; the same with extra `/sc:research`, `/sc:analyze` and `/sc:spec-panel` steps is `held`; design before brainstorm, workflow before both, and `/sc:task` before both are `violated: order`; brainstorm then workflow is `violated: missing-design`; brainstorm, design, append alone is `held`.
- A bug summary and a simple feature summary return `not-applicable`; an unreadable Type returns the floor result as for a medium feature.
- A launch prompt with a rendered `Stage: spec. ` line returns `not-applicable (stage)` for a chain with no brainstorm and no design; a prompt without it does not.

## Task 4: Add `design_carry` and wire it into `decide`

Depends on: Task 3

Extend `src/superclaude/cli/issue_pipeline/route_floor.py` (requirements FR-27, FR-29, `./source.md` section 4.9). Add `design_carry(parsed) -> tuple[str, ...]`, a pure function of the parsed steps that returns closed words, and call it from `decide` after the floor for any non-stage chain that has a `/sc:design` step (any claim type, not only medium and complex features).

For every `/sc:design` step the function checks:

- `design-output-missing`: the step has no `--output <file>` where `<file>` is one of the three allowed shapes of Task 2 (`.dev/issues/<N>/design-spec.md` with `<N>` a number or the placeholder `<N>`, `.dev/brainstorms/<dir>/design-spec.md`, or the literal placeholder `<brainstorm dir>/design-spec.md`, which contains a space and must be matched as a unit).
- `design-append-missing`: the next numbered step is not the criteria append.
- `design-file-mismatch`: the append's `--to` file (quotes removed) differs from the design step's `--output` file.

`decide` reports the first of the words found as the reason of a `violated` result and lists all in a `problems` field if present. The planning step after the design step is not checked.

Acceptance criteria:
- The default Feature medium and complex rows (`refs/chains.md:12-13`) return no carry problem.
- The same rows with the `--output` token removed give `design-output-missing`; with the append step removed give `design-append-missing`; with a different file in `--to` give `design-file-mismatch`.
- The ninth row of the table in `./source.md` section 4.1 (brainstorm, design with `--output`, workflow, implement, with the append left out) is `violated: design-append-missing`.
- A chain with no `/sc:design` step returns no carry problem; a stage claim is never judged (Task 3 order).

## Task 5: Test the validator

Depends on: Task 4

Create `tests/issue_pipeline/test_route_floor.py` (requirements TR-01 to TR-04, TR-06 library part, TR-20, TR-21, TR-26, TR-28, TR-29 library part, TR-30 library part, TR-31; `./source.md` section 8). Import the production module; do not copy its parser. Build `next-steps.md` text from the Feature medium and Feature complex rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` by reading that file in the test and splitting the row on `<br>`; use hand-written strings for everything else.

Cases:

- The issue 963 shape (`/sc:workflow`, `/sc:implement`) for a feature complex summary is refused.
- Deleting brainstorm, deleting design, swapping them, putting `/sc:workflow` before them and putting `/sc:task` before them each fail.
- Brainstorm, design with `--output`, the append, workflow, implement is held; the two real rows are held; extra `/sc:research`, `/sc:analyze` and `/sc:spec-panel` steps before brainstorm, between brainstorm and design, and after the append are held.
- An unreadable Type with the Feature complex row is held, and with the issue 963 shape is `violated: missing-brainstorm`; a bug with unreadable Complexity and a simple feature are `not-applicable`.
- Every default row of the default-chains table of `refs/chains.md` parses with no problem and is not refused for the floor reason for its own type and complexity.
- The append step passes with each of the three `--to` shapes and fails with a `;` chain and with a different file shape.
- The design carry fails when `--output` or the append is removed, at the library level, and a stage claim (prompt with a rendered stage block) returns `not-applicable (stage)` for a chain with no brainstorm, no design, and a design step with no `--output` and no append; an omitted stage line and a forged `Stage:` line inside `next-steps.md` do not exempt.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_route_floor.py` passes.
- Removing the stage exemption from `decide` makes the stage cases fail, and changing `/sc:task` out of the build set makes the `/sc:task` case fail (the tests are not vacuous).

## Phase 3: The CLI verb and the handoff-create hook

## Task 6: Add the `route-floor check` verb

Depends on: Task 4

In `src/superclaude/cli/issue_pipeline/cli.py` add a nested click group `route-floor` under `issue_pipeline_group` (declared at line 62; registered as `issue-pipeline` at `src/superclaude/cli/main.py:581-583`) with one command `check` (requirements FR-01, FR-06, FR-14, `./source.md` section 4.4). Import `route_floor` in the existing `from . import (...)` block.

Options: `--summary PATH` and `--next-steps PATH` (required), `--launch-prompt PATH` (optional) and `--json`. Read each file once as bytes, decode as UTF-8, call `route_floor.decide` and print:

- without `--json`: first line `route floor: held`, `route floor: not applicable (<reason>)` or `route floor: violated: <reason>`;
- with `--json`: only one JSON object, with no first line before or after it, holding `floor`, `reason`, `steps` (commands only) and `next_steps_sha256`.

Exit codes: 0 for held or not applicable; 1 (`_EXIT_REFUSED`) for violated; 2 (`_EXIT_CONFIG`) for bad input such as an unreadable or non-UTF-8 file, printing `route floor: not checked (bad input)`. The verb writes nothing and makes no network call.

Acceptance criteria:
- `uv run superclaude issue-pipeline route-floor check --help` lists the options and `uv run superclaude issue-pipeline --help` lists `route-floor`.
- The verb returns the same decision as `route_floor.decide` for the same files and exit codes 0, 1 and 2 as stated.
- With `--json` the whole standard output parses with `json.loads` (one object, nothing else), for exit codes 0 and 1.
- `tests/cli/test_issue_pipeline_registered.py` still passes.

## Task 7: Run the check inside `handoff-create` and update the handoff test inputs

Depends on: Task 6

In `src/superclaude/cli/issue_pipeline/cli.py`, inside `handoff_create_command.action` (lines 215-258), run the check for a ready handoff (requirements FR-11, FR-14, FR-30, `./source.md` section 4.5). Place it after every refusal that exists today, so those refusals keep their reasons: after the ready-fields check, after the `--submit` check, after the three input files are read (the missing and unreadable refusals of `_input_entry`, lines 150-159), and after the level is validated. The level check today happens inside `handoff.create` (`bad-level`, `src/superclaude/cli/issue_pipeline/handoff.py:161`); validate `--level` against `handoff.LEVELS` in `cli.py` before the floor check and refuse with the same `bad-level` word. The floor check comes before `handoff.create` is called. Read the three input files once as bytes, hash those same bytes for the stored `inputs` entries (extend `_input_entry` at lines 150-163 or add a sibling helper so the check and the stored sha256 use the same bytes), decode them as UTF-8 and call `route_floor.decide(summary, next_steps, launch_prompt_text=prompt)`.

A `violated` result raises `handoff.HandoffError("route-floor")`, so the verb prints `refused:route-floor` and exits 1 through `_run_record`. A bad-input result raises `HandoffError("route-floor-unchecked")`. Failed and blocked outcomes are not checked. The level, `--submit`, `--stage` and the repo are not inputs to the check. No change to `ERROR_CODES` in `src/superclaude/cli/issue_pipeline/handoff.py` (it types a stored record field, not a refusal).

The new hook refuses the placeholder input files the existing handoff tests write; update them in this task so no existing test is red after it:

- In `tests/issue_pipeline/test_handoff_cli.py`, change the `inputs` fixture (lines 26-33) so `issue-summary.md` holds `- Type: bug` and `- Complexity: simple` lines and `next-steps.md` holds one valid step line (for example one backticked `/sc:troubleshoot` step), keeping the launch prompt text as a plain non-stage file.
- In `tests/issue_pipeline/test_handoff_concurrency.py`, change the input files written at lines 125-129 the same way.

Acceptance criteria:
- A ready handoff whose `next-steps.md` is the issue 963 shape for a feature complex summary prints `refused:route-floor`, exits 1 and writes no record (`handoff-show` lists none).
- A ready handoff with an unknown level and a violating chain prints `refused:bad-level`, not `refused:route-floor`.
- A ready handoff for a held chain, a bug or a simple feature is written exactly as before and its stored sha256 values equal the sha256 of the files that were checked.
- A `--stage` option given with no rendered stage block in the launch prompt never exempts; a launch prompt with a rendered stage block returns `not applicable (stage)` and the handoff is written.
- `uv run pytest tests/issue_pipeline/test_handoff_cli.py tests/issue_pipeline/test_handoff_concurrency.py` passes (the existing handoff tests, with the updated placeholder inputs).

## Task 8: Add the hook tests

Depends on: Task 7

Task 7 already updated the placeholder inputs of the existing handoff tests. Add tests (requirements TR-05 handoff part, TR-06, TR-07 verb and handoff part, TR-12, TR-29 and TR-30 at the CLI level; `./source.md` section 8).

- Add tests: the issue 963 shape for a feature complex summary is refused with `refused:route-floor` and no record is written; the same call for a held chain is written; a `--stage plan` option with an ordinary prompt does not exempt; a launch prompt with a rendered `Stage: spec. ` line exempts; the verb `route-floor check` and `handoff-create` give the same decision for the same three files (parity); a failed outcome with no input files is still written; the refusal output holds the reason word and no launch advice; an unknown level with a violating chain is refused as `bad-level`; a design step with no `--output` and one with no append are refused for a non-stage claim and not for a stage claim.
- Add tests for the verb as step 2a calls it (no `--launch-prompt`): a feature medium chain with a design step without `--output`, and one without the append, each exit 1 with the reasons `design-output-missing` and `design-append-missing`; the default rows exit 0.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline` passes (every existing handoff test still passes with the updated inputs).
- A test that calls `handoff-create` with no network access available passes (the hook makes no GitHub or network call).

## Phase 4: The launch-side check

## Task 9: Check the worktree copies in `launch`, with the `superclaude` stub

Depends on: Task 6

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, in `cmd_launch` (lines 1952-2016), run the route-floor check after the stale-prompt check (the call at lines 1984-1986) and before `check_enforcement` (line 1990), so a refusal leaves no launch record and no pending file (requirements FR-13, FR-14, FR-30, `./source.md` section 4.6). Add a small helper next to `stale_prompt` that builds the argv `superclaude issue-pipeline route-floor check --json --summary <wt>/.dev/issues/<N>/issue-summary.md --next-steps <wt>/.dev/issues/<N>/next-steps.md --launch-prompt <wt>/.dev/issues/<N>/launch-prompt.md` (the three worktree copies) and runs it through the existing `run` helper (it never raises).

Mapping to the existing result type: exit 0 continues; exit 1 returns `finish(launch_result("failed", [("W-LAUNCH-FAILED", "route floor: <reason>")]))` with the reason read from the JSON `reason` key (first stdout line as a fallback); exit 2, a missing `superclaude` command (`Result.missing`) or a timeout returns the same with `route floor: not checked`. `launch` gets no new argument, and `prompt`, `render_prompt` and `cmd_enforce` do not change.

In the same task, in `tests/skills/test_issue_orca_worktree.py`, add a `superclaude` stub next to the `jq` and `uv` stubs in `FakeOrca` (lines 83-89), so no existing launch test is red after the code change: the default behaviour exits 0 and appends its argv to a log under the fake state directory. Add an opt-in mode (an environment variable read by the stub) that runs the real CLI by importing the click group `main` from `superclaude.cli.main` with the interpreter that runs the test (`sys.executable`, which has the package installed), so tests can exercise the real validator on the worktree files. `FakeOrca` is also used by `tests/skills/test_issue_l2_install.py`; the stub reaches it through the same tools directory.

Add two tests in the same task, using the file's `launch_scene` and `no_launch_happened` helpers: with the stub in real mode and a worktree whose `next-steps.md` is the issue 963 shape for a feature complex summary, `launch` prints a `failed` result with `W-LAUNCH-FAILED` and a detail containing `route floor`, makes no `orca agent launch` call and leaves no pending record and no launch entry; with a held chain in real mode, the launch proceeds as before.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test (they run against the default stub).
- With the check refusing, `launch` prints a `failed` result with `W-LAUNCH-FAILED` and a detail containing `route floor`, makes no `orca agent launch` call and leaves no pending record and no launch entry (the first new test).
- With the check passing, the launch proceeds exactly as before: same argv, same record, same result (the second new test).

## Task 10: Test the launch check further

Depends on: Task 8, Task 9

In `tests/skills/test_issue_orca_worktree.py` (requirements TR-07 launch part, TR-08, TR-09, TR-29 launch part, TR-30 launch part; `./source.md` section 8; the launch tests live in this file, not in `tests/skills/test_launch_prompt_handoff.py`, a Necessary deviation recorded in `./artifacts/requirements-coverage.md`) add tests with the stub of Task 9 in real mode:

- The source passes but the worktree copy adds `/sc:workflow` before brainstorm, and `launch` fails (TR-09, a stale or edited copy).
- A missing `superclaude` command (use `FakeOrca.path_without("superclaude")`) fails with `route floor: not checked`.
- A worktree with a rendered stage block in its launch prompt passes whatever the chain is (TR-30).
- The stub's logged argv holds the three worktree paths and `--json`.
- `--submit` and the level do not change the decision.
- A worktree `next-steps.md` with a `/sc:design` step without `--output`, and one without the append, for a feature medium summary, each make `launch` fail with `W-LAUNCH-FAILED` and a detail naming `design-output-missing` and `design-append-missing` (TR-29 launch part).
- Parity (TR-07): the same three held files give `held` at the verb, at `handoff-create` and at `launch`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test.
- Each new refusal test asserts that no launch call and no pending record exist afterwards (reuse the file's `no_launch_happened` helper).

## Phase 5: The claim text and the shared templates (added lines only)

## Task 11: Add steps 2a and 4a, the guarantee, the claim-comment line and the refused branch to `refs/claim.md`

Depends on: Task 1, Task 6

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` by adding lines only (requirements FR-08, FR-09, FR-10, FR-12, FR-15, FR-27, SK-02, `./source.md` sections 4.4, 6 and 7); no existing line changes.

- Add a new line `2a.` between Wave 5 step 2 (the line starting `2. Write \`<D>/next-steps.md\``) and step 3 (the line starting `3. Launch level rule:`): the route floor. It runs only without `--stage` (a `--stage` claim skips it). Run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md`. Exit 0: add the line `Route floor: held` (or `Route floor: not applicable` when the result says so) to `<D>/next-steps.md` and continue. Exit 1: rewrite `<D>/next-steps.md` once from the default row of `refs/chains.md` for the type and complexity read from the summary (the Feature complex row when either cannot be read), drop any `Default row not used` line, add the line `Route floor: applied, /sc:recommend started at <command>`, run the check again; a second exit 1, or exit 2, or a missing command is STOP `E-ROUTE-FLOOR` before Wave 6, naming the reason.
- Add a new line `4a.` between Wave 5 step 4 (the line starting `4. Set the plan boundary.`) and step 5 (the line starting `5. Render the launch prompt`): without `--stage`, run `superclaude issue-pipeline route-floor check --json` again on the final `<D>/next-steps.md` (after step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and result line for Wave 6; a non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
- Add, right after 2a, a short paragraph that states the guarantee with the wording of section 7 of `./source.md` (the check refuses unless brainstorm and design come first; how far an agent runs stays set by `--pipeline`; not covered: `--pipeline none`, a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, an agent that does not follow `next-steps.md` in order). It also says that a malformed or shell step is refused for any claim without `--stage`, bug and simple claims included. It never says the check stops implementation.
- Add a paragraph in Wave 6 after step 2 saying that with `--pipeline none` and without `--stage` the claim comment carries the route floor result and the first 16 hex characters of the `next_steps_sha256` of the final file (from step 4a), and says only the model-run check ran.
- Add a bullet `- \`refused\`:` in the final-output item 3 list (after the `blocked` bullet): the line `handoff not written: route floor refused (<code>)`, where `<code>` is the word printed after `refused:` by `handoff-create`, no agent may start, and no manual-launch instruction.

Acceptance criteria:
- `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/claim.md | grep -cE '^-[^-]'` prints `0` (added lines only), and the stage pin test of Task 1 passes.
- `tests/skills/test_issue_protocol.py::test_stage_claim_skips_recommend_and_plain_claim_keeps_it` and the default-level tests (`test_default_level_is_full_and_only_worktree_waits_for_a_person`, `test_default_level_rule_is_bug_full_complex_feature_worktree`) still pass.
- The text names `route-floor check` and `E-ROUTE-FLOOR` between the Wave 5 lines `2.` and `3.`, and `route-floor check --json` between the lines `4.` and `5.`.

## Task 12: Add the goal line, the next-steps line, the claim-comment line and the SKILL.md rows

Depends on: Task 1

Add lines to four files (requirements FR-12, FR-15, FR-16, FR-17, FR-22, SK-02; `./source.md` section 6):

- `src/superclaude/skills/sc-issue-protocol/refs/chains.md`: one added line inside the goal block of the section `## Goal sent to /sc:recommend` (the code block at lines 47-54): `The issue body's Fix approach is an agent's proposal, not an approved plan.` The rows and the stage chains do not change.
- `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md`: one added line, shown only without `--stage`: `Route floor: <held | applied, /sc:recommend started at <command> | not applicable>`, written as an angle-bracket note in the style of the existing `<Only with --stage: ...>` line without touching that line.
- `src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md`: one added line before the closing marker, shown only with `--pipeline none` and without `--stage`: the route floor result, `next-steps.md sha256 <16 hex>` (the hash of the final file, from step 4a of Task 11), and the sentence that only the model-run check ran.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md`: an `E-ROUTE-FLOOR` row in the Error handling table (after the row for `E-ASSIGN-FAILED`, line 192; the scenario is the second failed check at Wave 5 step 2a, a failed check at step 4a, or a check that could not run, the behaviour is STOP before Wave 6 with nothing posted and the assignment kept), and `refused` added to the `handoff_status` list at line 148 with one sentence in the paragraph at line 153 saying it is the `refused:<code>` of `handoff-create`.

Acceptance criteria:
- `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/chains.md src/superclaude/skills/sc-issue-protocol/templates/next-steps.md | grep -cE '^-[^-]'` prints `0`.
- The stage pin test of Task 1 passes and `tests/skills/test_issue_protocol.py` passes (including the posted-markers tests that read the last line of `claim-comment.md`).
- `make sync-dev` completes without error after the edits.

## Task 13: Test the claim text wiring

Depends on: Task 11, Task 12

Add tests to `tests/skills/test_issue_protocol.py` (requirements TR-15, TR-17, TR-19 and the wiring part of TR-05; `./source.md` section 8):

- `refs/claim.md` names `route-floor check` and `E-ROUTE-FLOOR` between the Wave 5 lines `2.` and `3.`, says the check is skipped with `--stage`, says one rewrite then STOP before Wave 6, names `route-floor check --json` between the lines `4.` and `5.`, and has the `refused` bullet with `<code>`.
- The guarantee paragraph holds the five limits (`--pipeline none`, a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, an agent that does not follow the file in order) and the sentence that a malformed or shell step is refused for any claim without `--stage`. A helper `guarantee_problems(text)` returns the problems; a mutation that appends the words `mechanically stops implementation` to the paragraph makes it return a problem, and removing one limit or the malformed-step sentence does too.
- The claim-comment template carries the route floor line with the sha256 and the sentence that only the model-run check ran; `chains.md` carries the goal line; `templates/next-steps.md` carries the `Route floor:` line; `SKILL.md` carries the `E-ROUTE-FLOOR` row and `refused` in `handoff_status`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py` passes.
- Each of the four mutations (guarantee overclaim, removed limit, removed malformed-step sentence, removed `E-ROUTE-FLOOR` row) makes its test fail.

## Phase 6: The 651 wording (create-time text)

## Task 14: Rewrite the 651 sentence and the example in `refs/create.md`

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` (requirement FR-23, `./source.md` sections 4.8 table and 6). Two edits, nothing else:

- Line 80: replace the part "so an issue arrives with its plan already written and whoever picks it up only executes." with: "so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (`refs/claim.md` Wave 5)." Keep the first half of the sentence (the three headings are the last three, in that order).
- The `Fix approach` bullet at line 85: the example commands become, for a medium or complex feature, `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, and for a simple one `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. The text does not say "owner review". Leave the sentence at line 82 (the one pinned as `PLAN_SECTIONS_RULE` in `tests/skills/test_issue_worker_agents.py:34-40`) byte for byte.

Acceptance criteria:
- `grep -c 'only executes' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0` and `grep -c 'owner review' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0`.
- `tests/skills/test_issue_protocol.py::test_create_ref_defines_priority_rule_set_and_required_sections` and `tests/skills/test_issue_worker_agents.py` still pass.

## Task 15: Add the Status line and the example to the four issue templates

Depends on: Task 14

Edit the four files `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md`, `issue-bug-complex.md`, `issue-feature-simple.md` and `issue-feature-complex.md` (requirement FR-23, `./source.md` section 6).

- In all four, add the identical line `Status: proposed at filing; not an approved plan.` as the first line under `## Fix approach` (before the `Repo:` line), followed by a blank line, so the plan block stays identical across templates.
- In the two feature templates only, change the `Commands, in order:` line (line 45 of the simple template, line 79 of the complex one) to the same text in both: for a medium or complex feature `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`; for a simple feature `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. It keeps `/sc:workflow` in the line, contains no `troubleshoot` and no "owner review". The bug templates keep their `Commands, in order:` line.

Acceptance criteria:
- `grep -c 'Status: proposed at filing; not an approved plan.'` prints `1` for each of the four templates.
- `tests/skills/test_issue_protocol.py::test_plan_block_is_identical_in_each_pair_and_across_all_four`, `test_feature_commands_line_keeps_the_generic_route`, `test_issue_template_headings_in_order` and `test_issue_template_has_required_plan_sections` pass.

## Task 16: Test the 651 edits

Depends on: Task 14, Task 15

Add tests to `tests/skills/test_issue_protocol.py` (requirement FR-23; `./source.md` section 8) that pin the new wording: `refs/create.md` has no `only executes` and has the proposed-approach sentence; each of the four templates has the `Status:` line as the first body line of `## Fix approach`; the two feature templates' `Commands, in order:` lines are identical, contain `/sc:brainstorm` before `/sc:design` before `/sc:workflow`, and contain neither `owner review` nor `troubleshoot`; the sentence of `PLAN_SECTIONS_RULE` is still present verbatim in `refs/create.md`; no worker agent file and no `PLAN_SECTIONS_RULE` constant changed (assert the constant text equals the sentence pinned today).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py` passes.
- Restoring the words `only executes` into `refs/create.md` in a temporary copy makes the new test fail.

## Phase 7: Closeout judges done without the Fix approach

## Task 17: Remove the Fix approach from the closeout criteria and update its plugin mirror

Edit the closeout skill (requirements FR-24, FR-25; owner decisions 6 and 7; `./source.md` section 4.8). Files under `src/superclaude/skills/sc-closeout-protocol/`:

- `refs/done-check.md` line 9: "the issue's own plan and done criteria" becomes "the issue's own done criteria".
- `refs/done-check.md` line 15: the criteria are the issue's acceptance criteria, Test plan and any "Done when" list; the Fix approach is read to see what was planned and is never a criterion; a change that meets the criteria by a different approach is judged `done`; an issue with none of the three gets one criterion, its title and first paragraph, with the source `other` (as today). Add one sentence: judge a Test plan item by the behaviour it checks, not by the file or command it names.
- `refs/done-check.md` line 42: the source list becomes `test_plan`, `acceptance`, `done_when`, `other`.
- `templates/done-verdict.md` line 1 (the comment listing the sources) and line 11 (the criteria line): remove `fix_approach`.
- `scripts/settle.sh` line 476: `SOURCES = "test_plan acceptance done_when other"`.
- `tests/skills/test_closeout_protocol.py` line 3858, inside `test_done_check_text_is_in_the_skill`: change the pinned phrase "the issue's own plan and done criteria" to "the issue's own done criteria" (the test pins the old phrase; the new done-check text must not contain `src/superclaude/`, which the same test checks at lines 3866-3874).
- `docs/designs/sc-closeout.md`: read lines 346 and 351 and update each that names the Fix approach or `fix_approach` as a done-criterion (line 346 is the template line); leave line 23, a dated owner ruling, and lines 717-718, which refer to the plan of building the document.
- Copy the three changed files `refs/done-check.md`, `templates/done-verdict.md` and `scripts/settle.sh` byte for byte to the mirror under `plugins/superclaude/skills/sc-closeout-protocol/` in this same task, and keep the executable bit of `settle.sh`. The mirror is hand-maintained (see the docstring of `tests/commands/test_closeout_command.py` line 135); touch no other plugin file.

Acceptance criteria:
- `grep -c fix_approach` prints `0` for `refs/done-check.md`, `templates/done-verdict.md` and `scripts/settle.sh` in `src/superclaude/skills/sc-closeout-protocol/`.
- A done verdict that cites a `[fix_approach]` criterion is refused by `settle.sh` as a word outside the closed sets; a done verdict with `[acceptance]` and `[test_plan]` criteria still passes.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes, including `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` (requirement TR-25).
- `diff -q` between each of the three source files and its plugin copy prints nothing.
- `settle.sh` in the plugin tree is still executable.

## Task 18: Test closeout without a Fix approach criterion

Depends on: Task 12, Task 15, Task 17

Add tests to `tests/skills/test_closeout_protocol.py` (requirements TR-22, TR-23, TR-24; `./source.md` sections 4.8 and 8), using the file's existing verdict harness (`verdict_text`, `issue_with_verdict`, `make_world`, `scratch`, the `MALFORMED` mutation table at lines 1700-1744 and `_no_write_and_refused`):

- A `done` verdict with an `[acceptance]` and a `[test_plan]` criterion, both `delivered` by a pull request whose files differ from the files a Fix approach in the issue body names, is accepted by `settle.sh`. `make_world` fixes the issue body, so set the issue body with a Fix approach through `scratch.state` directly.
- A verdict that has a `[fix_approach]` criterion with any delivered word is refused with a reason on stderr (add a `fix_approach_source` entry to `MALFORMED` that replaces `[done_when]` with `[fix_approach]`).
- The source list in `refs/done-check.md`, in `templates/done-verdict.md` and in `scripts/settle.sh` is the same four words, and none holds `fix_approach`.
- The sentence about judging a Test plan item by its behaviour is present in `refs/done-check.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
- Putting `fix_approach` back into the `settle.sh` source list in a temporary copy makes the new refusal test fail.
- After the last skill edit of Tasks 12 to 17, `make sync-dev && make verify-sync` exits 0 (requirement acceptance criterion 9 of `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md`).

## Phase 8: User docs that repeat the changed wording

## Task 19: Update the three user docs that repeat the changed claim, create and closeout wording

Depends on: Task 14, Task 17

Edit three docs, one sentence in each, so the sentence matches the wording that Task 14 (`refs/create.md`) and Task 17 (`refs/done-check.md`) now hold. Edit only the part of the sentence quoted below; change no other line of these files. Read each line first and confirm the quoted old text is there; if a line moved, find the same sentence by its quoted text.

- `docs/user-guide/orchestrator-mode.md` (line 95, the closeout step 2): replace `(Fix approach, Test plan, acceptance criteria or a "Done when" list)` with `(Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion)`.
- `docs/user-guide/commands.md` (line 398, the closeout step 2): replace `(Fix approach, Test plan, acceptance criteria or a "Done when" list)` with `(Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion)`.
- `docs/designs/sc-issue-command.md` (line 289, the sentence about the last three sections of the four templates): replace `so that an issue arrives with its plan already written and whoever picks it up only executes (issue 651)` with `so that an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (\`refs/claim.md\` Wave 5; issue 651)`.

Acceptance criteria:
- `grep -c 'only executes' docs/designs/sc-issue-command.md` prints `0`, and `grep -c 'is not an approved plan' docs/designs/sc-issue-command.md` prints `1`.
- `grep -c 'Fix approach, Test plan, acceptance criteria' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `0` for each file, and `grep -c 'the Fix approach is read for what was planned and is never a criterion' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `1` for each file.
- `git diff -U0 -- docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md docs/designs/sc-issue-command.md | grep -cE '^[-+][^-+]'` prints `6` (one removed and one added line per file, so no other line changed).
- `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py` passes (no test pins the old sentences).
