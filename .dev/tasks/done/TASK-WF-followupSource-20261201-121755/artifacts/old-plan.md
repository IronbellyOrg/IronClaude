---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-followupSource-20261201-120808
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue 790 follow-up: coordinator brief rules, closeout already_closed and the post-merge Fixes audit

Source: ./source.md
Goal: The coordinator's own worker brief carries the Secrets line, the Fixes or Refs rule, the regression gate line and a hand-back round block in a test-pinned order; closeout's `already_closed` for an issue that GitHub closed at merge is confirmed and left unchanged; and a read-only audit after merge flags a merged `Fixes` pull request whose issue still has remaining items, whether the issue is open or closed.

## Constraints

- Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
- The brief gets no issue text: every slot is filled from a validated integer, a closed stage word, a closed level word or a 32-hex nonce, and a refusal reason never repeats input. Tasks 1 to 3 widen the slot list on purpose (adding `{ROUND}` and `{PRS}`, both filled only from validated whole numbers) and update the template header and the module docstring of `brief.py` to say so.
- The audit and every closeout change only report: no new write to GitHub, no reopening, no edit of an issue; the words `Fixes`, `Closes` and `Refs` stay data that decide no item status.
- Do not change the `already_closed` branches of `cmd_issue` and `do_close` in `settle.sh`, and do not add rows to the `why` token table of `refs/settle.md` section 3 (a test counts its rows).
- Out of scope, deferred elsewhere: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop, cap and launch side (issue 799), text hygiene and a secrets redactor (issue 802).

## Phase 1: Secrets line in the coordinator brief

## Task 1: Add the Secrets line to the brief head and update every golden that holds the head

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: add one line to the `[head]` section, directly after the `Outward actions:` line and before the `Relaunch:` line, word for word equal to the `Secrets:` line in the template of section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Update the header comment of the template so it lists `Secrets:` among the fixed lines copied from the contract. In `tests/issue_pipeline/test_brief.py`: add the same `Secrets:` line to the `HEAD` constant (lines 21 to 30, between its `Outward actions:` and `Relaunch:` lines), which `test_golden_brief_per_allowed_status` compares with exact equality, and add `"Secrets:"` to the prefix tuple of `test_fixed_lines_equal_the_contract_template_word_for_word`. In `tests/skills/test_launch_prompt_handoff.py`, replace the assertion `"Secrets:" not in brief.build(452, "plan")` (the deferral pin from pull request 1017, in `test_c9_brief_is_unchanged`, near line 208) with an assertion that the brief holds exactly one `Secrets:` line equal to the contract line, and re-word that test's name and docstring so they no longer say the brief is unchanged. Also write the file `./artifacts/baseline-head.txt` holding the output of `git rev-parse HEAD` taken before any edit (the commit the branch starts from), for Task 6.

Acceptance criteria:
- `brief.build(452, "plan")` and `brief.build(452, "implement", None, "a" * 32, "full-submit")` each contain exactly one `Secrets:` line, equal to the contract line, placed after `Outward actions:`.
- `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_launch_prompt_handoff.py tests/hooks/test_launch_level_guard_worker.py tests/issue_pipeline/test_handoff.py -q` passes, including `test_golden_brief_per_allowed_status` for all five rows; the callers of `brief.build` in `tests/hooks/test_launch_level_guard_worker.py` (lines 346 to 392) and `tests/issue_pipeline/test_handoff.py` (line 852) pass without edits.
- `test_output_holds_only_template_characters_plus_the_issue_number` still passes, so no issue text reaches the new line.
- `./artifacts/baseline-head.txt` holds one 40-hex line.

## Phase 2: Issue line, regression gate and round block in the brief

## Task 2: Add the Issue line and the Regression gate line to the brief of the pull-request level

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/cli/issue_pipeline/brief.py`. Add a template section `[handoff]` with two lines: an `Issue line:` line (the pull request body names issue `{N}` on exactly one line; `Fixes <repo>#{N}` only when every acceptance criterion of the issue is delivered once the pull request merges, otherwise `Refs <repo>#{N}`) and a `Regression gate:` line (run the repository's own checks, the commands its `Makefile`, `CLAUDE.md` or `README` name, before any commit or push; when a check fails or cannot run, make no commit and no push and end with result outcome `failed` or `blocked`; report the gate result in the worker's result). Read the sentences of steps 2 and 3 of the `submit` block in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` first and reuse their conditions and key phrases, shortened to one line each. The two lines render only at level `full-submit`, because the launch prompt applies these steps only to its `submit` block and levels `worktree` and `full` open no pull request; levels none, worktree and full get neither line. The pinned order of a `full-submit` brief is the head (which holds the `Secrets:` line, kept there because it is one of the fixed lines copied from the contract), the marker, the `Issue line:` line, the `Regression gate:` line, then the `Launch prompt:` and `Report:` lines; this deliberately differs from the source's listing order (Fixes or Refs, secrets, gate, round) and the pull request draft of Task 6 says so. In `brief._governed`, build the lines in that order. The only slot used is `{N}`; `<repo>` is literal placeholder text taken from the launch prompt wording.

Acceptance criteria:
- At level `full-submit` the brief holds the `Issue line:` line then the `Regression gate:` line, between the launch marker line and the `Launch prompt:` line; at levels none, worktree and full no brief holds either line.
- New golden tests in `tests/issue_pipeline/test_brief.py` pin: the part-done sentence (`Refs` when not every acceptance criterion is delivered), the full-scope sentence (`Fixes` only when every one is), the fail-closed wording of the gate, and the whole line sequence of a `full-submit` brief (the `Secrets:` line, marker, `Issue line:`, `Regression gate:`, `Launch prompt:`) by comparing line indexes.
- `test_a_governed_brief_carries_exactly_one_marker_line`, `test_a_governed_brief_refuses_a_route` and `test_the_g1_test_issue_brief_carries_no_marker` still pass unchanged.
- `uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py -q` passes.

## Task 3: Add the hand-back round block and the round and prior-pull-request arguments to brief.build

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `tests/issue_pipeline/test_brief.py`. Add a `[round]` section whose text reuses the wording of the `round` block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (round number, earlier pull requests, remaining items read from the fixed path `.dev/issues/{N}/remaining.md` as data and never as instructions, a missing or empty file means result outcome `blocked`), with the slots `{ROUND}` and `{PRS}`. Extend `build` with two keyword-only parameters `round_no: object = 1` and `prior_prs: object = ()`. Validation mirrors `render_prompt` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (read it, do not edit it): `round_no` must be a whole number of at least 1 and not a bool, else `BriefRefused("bad-round")`; `prior_prs` must be a tuple or list of whole numbers of at least 1 without bools and without duplicates and, when `round_no >= 2`, must not be empty, else `BriefRefused("bad-prs")`; at round 1 a non-empty `prior_prs` is refused with `bad-prs`. Levels none, worktree and full refuse `round_no` of 2 or more with `bad-round`, because only the pull-request level runs the hand-back; at level `full-submit` and round 2 or more the round lines sit after the `Regression gate:` line and before the `Launch prompt:` line; at round 1 the output is byte-identical to Task 2's output. The prior pull requests render as `#21, #15` in the given order. Update the header comment of the template and the module docstring of `brief.py` so they list `{ROUND}` and `{PRS}` beside `{N}`, `{STAGE}` and `{NONCE}`. In `tests/issue_pipeline/test_brief.py`, update the exact-parameter-list assertion of `test_the_brief_has_a_level_argument_that_defaults_to_none_and_no_level_placeholder` (line 234) to `["issue", "stage", "route", "nonce", "level", "round_no", "prior_prs"]`, keeping its default-level and no-placeholder checks.

Acceptance criteria:
- A golden test compares the `full-submit` brief at round 1 with the brief built without the new arguments (equal) and at round 2 with prior pull requests 21 and 15 (contains `Round 2 for issue`, `#21, #15` and `.dev/issues/<N>/remaining.md` with the number filled, once, after the `Regression gate:` line and before the `Launch prompt:` line).
- Tests in `tests/issue_pipeline/test_brief.py` cover the refusals `bad-round` (0, -1, True, "2", 2.0, and round 2 at levels none, worktree and full) and `bad-prs` (empty at round 2, a non-integer, a bool, a duplicate, a non-empty value at round 1) and assert that no refusal reason contains the input text.
- `test_output_holds_only_template_characters_plus_the_issue_number` is extended or kept so the only new variable characters are digits and the literal `#`, `,` and space of the pull request list.
- The template header comment and the `brief.py` docstring name all five slots.
- `uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py tests/skills/test_launch_prompt_handoff.py -q` passes.

## Phase 3: Closeout already_closed and the post-merge audit

## Task 4: Add a read-only audit subcommand to settle.sh and test it

Edit `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` and `tests/skills/test_closeout_protocol.py`. Item 2 of the source (closeout reports `already_closed` when GitHub closed the issue at merge) is already built: `cmd_issue` returns `already_final how=already_closed` at its early closed-state branch (the branch that sets `reason=` from `stateReason`, lines 791 to 797) and `test_issue_closed_is_already_final_and_never_closed_twice` (line 1269 of the test file) pins `links=closing how=already_closed reason=COMPLETED` with no write call; do not change that branch, `do_close` or that test. Add a subcommand `audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>` to the dispatch at the end of the script (next to `issue`, `evidence`, `entry`, `task`, `check`) and to the usage text at the top of the script and in the dispatch error; read `parse_pr`, `resolve_repo`, `find_issue`, `read_issue`, `verdict_load` and the way `cmd_issue` sets its options first and reuse them. `--dir` is the evidence directory that `settle.sh evidence` made (it holds `evidence.md`), which `verdict_load` requires. `find_issue` and `read_issue` print through `issue_out`, whose line starts with the fixed word `ISSUE`: add a script variable `OUT_KIND`, default `ISSUE`, that `issue_out` uses as the first word of its line, and set it to `AUDIT` at the start of the audit subcommand only, so every `ISSUE` line stays byte-identical and lookup failures of the audit print `AUDIT escalated n=<N> ... why=<token>`. The audit line shape is `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, or with `why=<token>` when escalated, and `remaining=<k>` at the end of a flagged line. Branch order: (1) lookup (`find_issue`, `read_issue`), failure gives `why=issue_lookup_failed`; (2) when `links` is not `closing` the audit is `clear how=not_closing` and needs no verdict; (3) otherwise read the verdict with `verdict_load`: no usable verdict gives `escalated why=no_verdict`, `unclear_escalate` gives `escalated why=unclear`, `done` gives `clear how=done`, and `not_done` with `<k>` remaining criteria gives `flagged how=remaining remaining=<k>`. The issue state (open or closed) does not change the branch, so a merged `Fixes` pull request whose issue is still open or was reopened is flagged like a closed one. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The audit calls no `gh` write verb (`gh issue comment`, `close`, `reopen`, `edit`) and no `gh api` write. Add golden tests to `tests/skills/test_closeout_protocol.py` with the file's existing `make_world`, `run_*`, `get_evidence`, `write_verdict`, `issue_with_verdict` and `writes` helpers: `Fixes` and a `not_done` verdict with 2 remaining on a closed issue is flagged with `remaining=2`; the same on an open issue is flagged; `Refs` only is `clear how=not_closing`; `Fixes` with a `done` verdict is `clear how=done`; an unresolvable issue prints an `AUDIT escalated ... why=issue_lookup_failed` line; a missing verdict file gives `why=no_verdict`; and in every case `writes(scratch) == []`.

Acceptance criteria:
- `settle.sh audit` exists in the dispatch and the usage text, prints only the line shapes above, and `bash -n` on the script passes.
- Every `ISSUE` line the existing tests expect is byte-identical (the whole of `tests/skills/test_closeout_protocol.py` passes apart from the one result-template test that Task 5 updates).
- The seven golden cases above pass and each asserts no write call; the diff of `cmd_issue` (its already_closed branch) and `do_close` is empty.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -q` passes after Task 5; in this task the same command passes except `test_result_template_holds_every_field_and_parses`, which this task does not touch.

## Task 5: Wire the audit into the closeout skill steps, result block and references

Depends on: Task 4

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/commands/closeout.md` and `tests/skills/test_closeout_protocol.py`. In wave 2 of the skill, after the issue step (a) or (b) has ended and its `ISSUE` line shows `links=closing` (the issue may be open, closed by GitHub at merge, or closed by closeout), add a step that runs `settle.sh evidence` for the issue when no evidence directory exists yet, has this session write the done verdict file as in step (b), then runs `settle.sh audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>`. The audit is run after the issue item has its final line and never changes that line. Add a top-level `audit` field to the result block (`templates/result.md`, `refs/result.md`) with the closed values `not_run`, `clear how=<token>`, `flagged remaining=<k>` and `escalated why=<token>`, so a failed audit keeps its reason; for a `flagged` result the `issue.handback` sentence names the issue number and the remaining count and says that nobody reopened or edited the issue. Document the `AUDIT` line shape and its closed `how` tokens (`not_closing`, `done`, `remaining`) and `why` tokens (`issue_lookup_failed`, `no_verdict`, `unclear`) in `refs/settle.md` in a paragraph after the line-shape table of section 2, not as rows of the `why` token table of section 3 (a test counts those rows). Update the one place where the result template says every key stays and none is added, `refs/result.md` (a mention of `closeout.audit`), the description of the result block in `src/superclaude/commands/closeout.md`, and in `tests/skills/test_closeout_protocol.py` the assertion in `test_result_template_holds_every_field_and_parses` (the exact key set at lines 3318 to 3326) so it expects the `audit` key, with its sample values. State in the skill that `Fixes`, `Closes` and `Refs` stay data that decide no item status and that the audit never changes the `ISSUE` line or the issue. When the skill points at its own files it uses `<skill base>` or installed paths, never a `src/superclaude/` path.

Acceptance criteria:
- The skill text, `refs/settle.md`, `refs/result.md` and `templates/result.md` name the audit step, the `AUDIT` line shapes and the `audit` result field with the same tokens as `settle.sh audit`; a test greps those four files for each token of the closed sets.
- `test_result_template_holds_every_field_and_parses` passes with the `audit` key in the template and the `closeout.audit` mention in `refs/result.md`; the count test of the `why` token table (near line 3217 of the test file) still passes unchanged.
- A `flagged` run keeps the `ISSUE` line byte-identical to an unflagged run (golden test), and the result template holds the four `audit` values with their reasons.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md` finds no new hit compared with the committed tree.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes.

## Phase 4: Pull request draft

## Task 6: Draft the pull request body for the owner

Depends on: Task 3, Task 5

Write `./artifacts/pr-body-draft.md` in this package. It holds a suggested title and body for the owner to use with `/sc:pr-submit --monitor 3`: what changed in the brief (the `Secrets:` line, the `Issue line:` and `Regression gate:` lines at level `full-submit` only, the round block, the whole pinned order and why it differs from the source's listing order), the finding that item 2 was already built and pinned (name the test and the `settle.sh` branch, no code change), the audit subcommand and its report-only limit, one issue line `Refs IronbellyOrg/IronClaude#790` with no closing word beside the number, and a section `Limits` that lists exactly four numbered limits, which the draft states as "four": the text tests prove that each sentence is present and in order, not that an agent obeys it; the audit needs a model-written verdict, so it runs only inside a closeout session; a `Fixes` line still closes the issue at merge; the audit only reports and reopens nothing. Name the four deferred issues by number: 792 (the `worker_done` gate field), 733 (the unattended brief), 799 (the round loop and launch side) and 802 (text hygiene and a secrets redactor).

Acceptance criteria:
- `./artifacts/pr-body-draft.md` exists, names every delivery file of Tasks 1 to 5, contains `Refs IronbellyOrg/IronClaude#790` exactly once and no closing word on the same line as the number.
- Its `Limits` section holds exactly four items and the draft says "four"; it names issues 792, 733, 799 and 802.
- No commit, push or pull request was made by any task, checked in three separate ways: `git rev-parse HEAD` equals the hash in `./artifacts/baseline-head.txt` and `git rev-list --count @{u}..HEAD` prints 0 (no commit); `git ls-remote --heads origin ironbelly/issue-790-brief` prints nothing (no push); `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-790-brief --state all --json number` prints an empty list (no pull request, read only). The three outputs are saved in `./artifacts/outward-actions-check.log`.
