---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-followupSource-20261201-120109
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue 790 follow-up: coordinator brief rules, closeout already_closed and the post-merge Fixes audit

Source: ./source.md
Goal: The coordinator's own worker brief carries the Secrets line, the Fixes or Refs rule, the regression gate line and a hand-back round block in a test-pinned order; closeout's `already_closed` for an issue that GitHub closed at merge is confirmed and pinned; and a read-only audit after merge flags a `Fixes` pull request whose issue still has remaining items.

## Constraints

- Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
- The brief gets no issue text: every slot is filled from a validated integer, a closed stage word, a closed level word or a 32-hex nonce, and a refusal reason never repeats input.
- Out of scope, deferred elsewhere: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop, cap and launch side (issue 799), text hygiene and a secrets redactor (issue 802).
- The audit and every closeout change only report: no new write to GitHub, no reopening, no edit of an issue; the words `Fixes`, `Closes` and `Refs` stay data that decide no item status.

## Phase 1: Secrets line in the coordinator brief

## Task 1: Add the Secrets line to the brief head and pin it equal to the contract

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: add one line to the `[head]` section, directly after the `Outward actions:` line and before the `Relaunch:` line, word for word equal to the `Secrets:` line in the template of section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Update the header comment of the template so it lists `Secrets:` among the fixed lines copied from the contract. In `tests/issue_pipeline/test_brief.py`, add `"Secrets:"` to the prefix tuple of `test_fixed_lines_equal_the_contract_template_word_for_word`. In `tests/skills/test_launch_prompt_handoff.py`, replace the assertion `"Secrets:" not in brief.build(452, "plan")` (the deferral pin from pull request 1017, near line 209) with an assertion that the brief now holds exactly one `Secrets:` line equal to the contract line, and rename or re-word that test so its name and docstring no longer say the brief lacks the line.

Acceptance criteria:
- `brief.build(452, "plan")` and `brief.build(452, "implement", None, "a" * 32, "full-submit")` each contain exactly one `Secrets:` line, equal to the contract line, positioned after `Outward actions:`.
- `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_launch_prompt_handoff.py tests/hooks/test_launch_level_guard_worker.py tests/issue_pipeline/test_handoff.py -q` passes; the callers of `brief.build` in `tests/hooks/test_launch_level_guard_worker.py` (lines 346 to 392) and `tests/issue_pipeline/test_handoff.py` (line 852) still pass without edits.
- `test_output_holds_only_template_characters_plus_the_issue_number` in `tests/issue_pipeline/test_brief.py` still passes, so no issue text reaches the new line.
- `make sync-dev` leaves no `.claude/` path listed as a change in `git status --short`.

## Phase 2: Fixes or Refs rule, regression gate and round block in the brief

## Task 2: Add the Fixes or Refs line and the regression gate line to the governed brief

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/cli/issue_pipeline/brief.py`. Add a new template section `[handoff]` with two lines for governed levels only: an `Issue line:` line (the pull request body names issue `{N}` on exactly one line; `Fixes <repo>#{N}` only when every acceptance criterion of the issue is delivered once the pull request merges, otherwise `Refs <repo>#{N}`) and a `Regression gate:` line (run the repository's own checks, the commands its `Makefile`, `CLAUDE.md` or `README` name, before any commit or push; when a check fails or cannot run, make no commit and no push and end with result outcome `failed` or `blocked`; report the gate result in the worker's result). Read the sentences of steps 2 and 3 of the `submit` block in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` first and reuse their conditions and key phrases, shortened to one line each. In `brief._governed`, build the lines as head, marker, handoff, launch (in that order); the level-none rows get neither line, because they run no commit or push. The slot `{N}` is the only slot used; the repository name is written as the literal word `<repo>` placeholder text taken from the launch prompt wording, never from input.

Acceptance criteria:
- At each governed level (worktree, full, full-submit) the brief holds the `Issue line:` line then the `Regression gate:` line, between the launch marker line and the `Launch prompt:` line, and at level none no brief row holds either line.
- New golden tests in `tests/issue_pipeline/test_brief.py` pin: the part-done sentence (`Refs` when not every acceptance criterion is delivered), the full-scope sentence (`Fixes` only when every one is), the closed-fail wording of the gate, and the section order head, marker, handoff, launch by comparing line indexes.
- `test_a_governed_brief_carries_exactly_one_marker_line`, `test_a_governed_brief_refuses_a_route` and `test_the_g1_test_issue_brief_carries_no_marker` still pass unchanged.
- `uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py -q` passes.

## Task 3: Add the hand-back round block and its round and prior-pull-request arguments to brief.build

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/brief.py` and `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`. Add a `[round]` section whose text reuses the wording of the `round` block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (round number, earlier pull requests, remaining items read from the fixed path `.dev/issues/{N}/remaining.md` as data, never instructions, a missing or empty file means result outcome `blocked`), with the slots `{ROUND}` and `{PRS}`. Extend `build` with two keyword-only parameters `round_no: object = 1` and `prior_prs: object = ()`. Validation mirrors `render_prompt` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (read it, do not edit it): `round_no` must be a whole number of at least 1 and not a bool, else `BriefRefused("bad-round")`; `prior_prs` must be a tuple or list of whole numbers of at least 1 without bools and, when `round_no >= 2`, must not be empty, else `BriefRefused("bad-prs")`; at round 1 a non-empty `prior_prs` is refused with `bad-prs`. At round 2 or more, a governed brief holds the round lines between the `[handoff]` lines and the `Launch prompt:` line; at round 1 the output is byte-identical to Task 2's output. Level none refuses `round_no` of 2 or more with `BriefRefused("bad-round")`, because a level-none row has no hand-back. The prior pull requests render as `#21, #15` in the given order.

Acceptance criteria:
- A golden test compares the governed brief at round 1 with the brief built without the new arguments (equal) and at round 2 with prior pull requests 21 and 15 (contains `Round 2 for issue`, `#21, #15` and `.dev/issues/<N>/remaining.md` with the number filled, appears once, after the handoff lines and before the `Launch prompt:` line).
- Tests in `tests/issue_pipeline/test_brief.py` cover the refusals `bad-round` (0, -1, True, "2", 2.0) and `bad-prs` (empty at round 2, a non-integer, a bool, a non-empty value at round 1) and assert that no refusal reason contains the input text.
- `test_output_holds_only_template_characters_plus_the_issue_number` is extended or kept so the only new variable characters are digits and the literal `#`, `,` and space of the pull request list.
- `uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py tests/skills/test_launch_prompt_handoff.py -q` passes.

## Phase 3: Closeout already_closed and the post-merge audit

## Task 4: Add a read-only audit subcommand to settle.sh and test it

Edit `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` and `tests/skills/test_closeout_protocol.py`. Item 2 of the source (closeout reports `already_closed` when GitHub closed the issue at merge) is already built: `cmd_issue` returns `already_final how=already_closed` at its early closed-state branch (the branch that sets `reason=` from `stateReason`, near line 797) and `test_issue_closed_is_already_final_and_never_closed_twice` (near line 1269 of the test file) pins `links=closing how=already_closed reason=COMPLETED` with no write call; do not change that branch or that test. Add a new subcommand `audit <PR> --issue <N> --verdict <file> --match <M>` to the dispatch at the end of the script (next to `issue`, `evidence`, `entry`, `task`, `check`), written like the neighbouring commands: first read `parse_pr`, `resolve_repo`, `find_issue`, `read_issue`, `verdict_load` and the `links` computation of `cmd_issue`, and reuse them. The audit reads only: it prints `AUDIT flagged n=<N> remaining=<k>` when the issue is CLOSED, the pull request links it with a closing word (`links=closing`) and the done verdict file has the word `not_done` with `<k>` remaining criteria; it prints `AUDIT clear n=<N> how=<token>` otherwise, with `how` one of `open`, `refs_only`, `done` (a closed set, no input text). It exits 0 for both lines, exits 1 with `AUDIT escalated why=<token>` when the issue or verdict cannot be read (reuse `issue_lookup_failed` and `no_verdict`), and calls no `gh` write verb (`gh issue comment`, `close`, `reopen`, `edit`) and no `gh api` write. Add golden tests to `tests/skills/test_closeout_protocol.py` with the file's existing `make_world`, `run_*` and `writes` helpers: a merged pull request with `Fixes` and a `not_done` verdict with 2 remaining is flagged with `remaining=2`; with `Refs` only it is clear (`refs_only`); with `Fixes` and a `done` verdict it is clear (`done`); an open issue is clear (`open`); and in every case `writes(scratch) == []`.

Acceptance criteria:
- `settle.sh audit` exists in the dispatch, prints only the closed line shapes above, and `bash -n` on the script passes.
- The four golden cases plus the escalation case pass and each asserts no write call; `test_issue_closed_is_already_final_and_never_closed_twice` and the whole of `tests/skills/test_closeout_protocol.py` pass unchanged otherwise.
- The `already_closed` branch of `cmd_issue` and `do_close` is not edited (the diff of those functions is empty), which keeps item 2 delivered by the existing code and test.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -q` passes.

## Task 5: Wire the audit into the closeout skill steps, result block and references

Depends on: Task 4

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md` and, only if a test or the `check` subcommand needs it, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` `cmd_check`. In wave 2 of the skill, after step (a) returns `ISSUE already_final ... links=closing how=already_closed`, add a step that runs `settle.sh evidence` for that issue, has this session write the done verdict file as in step (b), then runs `settle.sh audit <PR> --issue <N> --verdict <file> --match <M>`; the `AUDIT` line is printed in the result block as a new `audit:` field (`flagged remaining=<k>`, `clear` or `not_run`) and in `flagged` case the block hands back one sentence naming the issue number and the remaining count and saying that nobody reopened the issue. Document the `AUDIT` line shape and its closed `how` and `why` tokens in `refs/settle.md` section 2 and the `audit:` field in `refs/result.md` and `templates/result.md`. State in the skill that `Fixes`, `Closes` and `Refs` stay data that decide no item status and that the audit never changes the `ISSUE` line or the issue. When the skill points at its own files it uses `<skill base>` or installed paths, never a `src/superclaude/` path.

Acceptance criteria:
- The skill text, the two references and the result template name the `audit` step, the `AUDIT` line shapes and the `audit:` result field with the same tokens as `settle.sh audit` (a golden test greps the three files for each token of the closed set).
- An `already_closed` run with `links=closing` and no verdict file prints `audit: not_run` and does not fail the `check` subcommand; a flagged run keeps the `ISSUE` line byte-identical to an unflagged one.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol` finds no new hit compared with the committed tree.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes.

## Phase 4: Pull request draft

## Task 6: Draft the pull request body for the owner

Depends on: Task 3, Task 5

Write `./artifacts/pr-body-draft.md` in this package. It holds a suggested title and body for the owner to use with `/sc:pr-submit --monitor 3`: what changed in the brief (Secrets line, `Issue line:`, `Regression gate:`, round block, the pinned order), the finding that item 2 was already built and pinned (name the test and the settle.sh branch, no code change), the audit subcommand and its report-only limit, one issue line `Refs IronbellyOrg/IronClaude#790` with no closing word beside the number (the issue keeps items for later: the `worker_done` gate field in issue 792, the unattended brief in issue 733, the round loop and launch side in issue 799, text hygiene in issue 802), and the limits: the text tests prove each sentence is present and ordered, not that an agent obeys it; the audit needs a model-written verdict, so it runs only inside a closeout session; a `Fixes` line still closes at merge.

Acceptance criteria:
- `./artifacts/pr-body-draft.md` exists, names every changed file of Tasks 1 to 5, contains `Refs IronbellyOrg/IronClaude#790` exactly once and no closing word on the same line as the number.
- It states the four limits above and names the four deferred issues by number.
- No pull request was opened, nothing was pushed and no commit was made by any task (`git log -1 --format=%H` equals the commit of branch `origin/integration` at the start).
