---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261204-055333
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Build `/sc:issue --prepare`: one switch that sets up an issue for the watcher except the approval

Source: ./source.md
Goal: `/sc:issue --create` and `/sc:issue --claim` accept `--prepare [--prepare-status <word>] [--prepare-level <word>]`, and a new stdlib helper `scripts/issue_prepare.py` does the four setup writes the owner accepted (assign, trigger label, Project Status, Project Pipeline), reads each back, reports every item it could not set, and never writes `Approved`, a grant row, an approval, a label, or a Project item.

## Constraints

- Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.

## Phase 1: Build the helper script

## Task 1: Create `issue_prepare.py` with argument validation, the closed word lists and the output writer

Create `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (new, standard library only: `argparse`, `json`, `re`, `subprocess`, `sys`, `time`, `pathlib`; follow the sibling `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py`, whose `main(argv: list[str] | None = None) -> int` and `parse_args` are the pattern). Source section 4.1 and 4.2 step 1 and 9, decisions 1 and 5 of section 2.

Define in the file: the arguments `--repo`, `--issue`, `--out`, `--status`, `--level`, `--membership-reads` (1 to 3, default 1), `--membership-wait-s` (default 3), `--config-dir` (default `~/.config/superclaude`); the closed maps `STATUS_WORDS` (backlog to Backlog, research to Research, spec to Spec, plan to Plan, debug to Debug, ready to Ready) and `LEVEL_WORDS` (none to None, worktree to Worktree, full to Full, full-submit to Full Submit); the refused status words implement, in-progress, in-review and done; the repository pattern of `src/superclaude/cli/issue_pipeline/complete.py:131` and the issue-number range 1 to 999999999 of `src/superclaude/cli/issue_watch/launch.py:30`. `main(argv, runner=None, sleep=time.sleep)` takes an injectable runner `run(argv: list[str]) -> (returncode, stdout, stderr)`; the default runner uses `subprocess.run` with an argument list, no shell, a 60 second timeout, and a budget of 20 calls (a 21st call returns a failed result without running).

Also define the result collector and printer: one row per requested item (`assignee`, `label`, `Status`, `Pipeline`) with state `prepared`, `already` or `not set` and a detail; the line shapes `prepared: ...`, `already: ...`, `not set: ...`, `note: ...`, `fix: ...` and the final `prepare: complete|partial|failed`; `complete` when no `not set` row exists, `partial` when one does, `failed` when nothing could be read; the `--out` JSON with keys `repo`, `issue`, `project_id`, `items` (each `item`, `state`, `detail`) and `prepare`; the first line of a `gh` error cut to 200 characters with control characters removed; the scope-error rule (stderr naming `INSUFFICIENT_SCOPES` adds the line `fix: gh auth refresh -s project`); exit codes 0 (ran), 1 (the issue could not be read at all, nothing written), 2 (bad arguments, no `gh` call).

Acceptance criteria:
- The module imports through `importlib.util.spec_from_file_location` with no network call and no output at import time.
- `main` returns 2 and the injected runner is never called for each of: a bad `--repo`, `--issue 0`, `--issue 1000000000`, an unknown `--status` or `--level` word, `--status implement`, `--status in-progress`, `--status in-review`, `--status done`, `--status ready --level none`, `--membership-reads 0` and `--membership-reads 4`.
- The printer emits exactly the line shapes of source section 3.3 for assignee, label, Status and Pipeline, in that order, then `prepare: complete`, `prepare: partial` or `prepare: failed`.
- The default runner refuses the 21st call and a call that exceeds 60 seconds returns a failed result, not an exception.
- `grep -n -e "gh api" -e "gh pr" src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` prints nothing.

## Task 2: Add the watcher settings reader and the issue-side steps (issue read, approval read, assignee, label)

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` add `load_watcher_settings(config_dir, repo)` and the first steps of `prepare()`. Source section 2 decisions 3 (items 2 and 4), 5, 8, 9, section 4.2 steps 2 to 5, section 6.

Settings reader (read only, never raises, a bad or unreadable file is ignored and the built-in values are used): the defaults file `issue-watch-defaults.json` in the config directory (a regular file of at most 64 KiB holding a JSON object; read only `trigger_label`, validated like `src/superclaude/cli/issue_watch/defaults.py:66-76` (at most 50 characters, no comma, no control character, no leading dash), and `projects`, whose values must match `PVT_[A-Za-z0-9_-]{1,64}`); the per-repository configs `issue-watch.d/*.json` in the config directory (at most 50 files of at most 64 KiB each; keep those whose `repo` key equals the repository; read `project_id` and `labels.trigger`). It returns the trigger label (per-repo `labels.trigger`, else the defaults `trigger_label`, else `issue-watch:trigger`), the defaults project id for the repository, the watcher config project id (or none) and whether any watcher config was found (when none, the note line `note: watcher config: not found`).

Issue-side steps: read the issue with `gh issue view <N> --repo <R> --json state,assignees,labels` and the running login with the user read `gh api user --jq .login` (argument lists); a closed issue gives every requested item `not set: ... issue is closed` and no write. Only when `--status` or `--level` was given, read the approval with the call `gh api --method GET repos/<R>/issues/<N> --jq <projection>` whose projection is `{approved: ([.issue_field_values[]? | select(.issue_field_name == "Approved" and .single_select_option.name == "Yes")] | length > 0)}` (the watcher's own match, `src/superclaude/cli/issue_watch/github.py:82-87` and `argv_reread` at `:429-439`); a failed or unparseable read is the state `approval unreadable`. Assignee: running login already assigned is `already`, else `gh issue edit <N> --repo <R> --add-assignee @me`, then read the assignees back. Label: list the repository labels with `gh label list --repo <R> --json name --limit 500` (500 rows or more is `lookup failed`, as `src/superclaude/cli/issue_watch/repo_init.py:100-103`); the trigger label already on the issue is `already`; absent from the repository is `not set: label <name>: label missing in repo` and no create call; otherwise `gh issue edit <N> --repo <R> --add-label "<name>"` (name must match `[A-Za-z0-9 :._/-]{1,50}`), then read the labels back. A refused write is `write denied (<first stderr line>)`; a read-back that differs is `not applied after write`.

Acceptance criteria:
- With a fake runner, a first run on an unassigned, unlabeled, open issue makes exactly one assignee write and one label write and prints `prepared: assignee @<login>` and `prepared: label <name>`; a second run makes zero writes and prints `already:` for both.
- A trigger label missing from the repository prints `not set: label <name>: label missing in repo` and the runner never sees `label create`.
- A repository label list of 500 rows prints `not set: label <name>: lookup failed`.
- A closed issue makes no write and every requested item reads `issue is closed`.
- `--status` or `--level` absent: the runner sees no approval read and no Project read.
- A watcher config naming the repository with `labels.trigger` set makes the helper use that label; an unreadable, oversized or non-object settings file is ignored without an exception.
- Every `gh` argument list the fake sees names only the `--repo` value or `repos/<R>/` for that repository and never contains `{owner}`.

## Task 3: Add the Project steps (resolution, live item, guarded writes, read-back)

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` add the Project half of `prepare()`, run only when `--status` or `--level` was given. Source section 2 decisions 3, 4 and 5, section 4.2 steps 6 to 8, section 4.3, section 6.

Project id: read the repository Projects with the query text of `src/superclaude/cli/issue_watch/generate.py:49-56` (`projectsV2(first: 100)`, ids only; `hasNextPage` true or a malformed reply is a failed read; ids must match `PVT_[A-Za-z0-9_-]{1,64}`), sent as `gh api graphql` with `owner` and `name` variables. One Project: use it. Several: use the defaults map entry for the repository when it is one of them, else `project_ambiguous`. None: `no_project`. When a watcher config for the repository exists and its `project_id` differs from the resolved one: `project_mismatch`. Each failure reads `not set: Status <value>: project not resolved (<code>)` (and the same for Pipeline) and writes nothing.

Live item: read the issue's Project items with a GraphQL query of the shape of `complete.ITEMS_QUERY` (`src/superclaude/cli/issue_pipeline/complete.py:139-160`) that asks per item for `id`, `isArchived`, `project { id }`, the Status field and the Pipeline field each with `id` and `options { id name }` (use aliases because both are `field(...)`), and the current values through `fieldValueByName(name: "Status")` and `fieldValueByName(name: "Pipeline")` (as `PROJECT_ITEMS_QUERY` at `src/superclaude/cli/issue_watch/github.py:111-129`). Page up to 5 pages of 100 with a cursor matching `[A-Za-z0-9+/=_.:-]{1,256}` (`complete.py:271-304`); more pages than the cap is a failed read. Select the one non-archived item whose project id is the resolved one (`complete.py:307-350`, `live_item` at `src/superclaude/cli/issue_watch/predicates.py:547-550`): none is `issue is not in the Project` after `--membership-reads` reads separated by `--membership-wait-s` (the wait goes through the injected `sleep`), more than one is `more than one live item`. Field and option ids must match `[A-Za-z0-9_=-]{1,200}` (`complete.py:133`).

Guards and writes: write the Pipeline value first and the Status value last. Skip a write when the current value already equals the wanted option name (`already`). Refuse both writes when the approval state is yes (`issue is already approved`) or `approval unreadable`. Refuse the Status write unless the current Status is empty or Backlog (`current Status is <X>`). Refuse a write whose option name is not in the field's options (`field or option not found`). Send each write with the mutation text of `complete.MOVE_MUTATION` (`complete.py:162-166`) byte for byte and the variables `projectId`, `itemId`, `fieldId`, `optionId` (the call shape of `complete._move`, `complete.py:487-508`). After the writes read the items again with the same query; a value that is not the wanted one is `not applied after write`. A refused mutation is `write denied (...)`. When `--status ready` is given with no `--level` and the current Pipeline is empty or None print `note: Ready with no Pipeline never starts`. When `--level full-submit` was written print `Pipeline set to Full Submit: with Approved this is the push go for this issue`.

Acceptance criteria:
- On a fake Project with one live item at Backlog and no Pipeline, `--status research --level worktree` sends the Pipeline mutation before the Status mutation, each with the field and option ids read from the fake, and prints `prepared: Pipeline Worktree` and `prepared: Status Research`; the same command again sends no mutation and prints `already:` for both.
- Every mutation text equals `complete.MOVE_MUTATION`, at most one mutation is sent per field per run, and no mutation field id is other than the ids read for the names Status and Pipeline.
- No live item gives `issue is not in the Project` after exactly `--membership-reads` reads and no mutation; an item that appears on the second of 3 reads is used.
- All items archived, two live items, and an item on another Project each give their own reason and no mutation.
- Project resolution gives the right result for: one Project; several with a defaults entry; several without one (`project_ambiguous`); none (`no_project`); a watcher config with another id (`project_mismatch`).
- `Approved` yes or an unreadable approval gives no Status and no Pipeline mutation; the Status write is refused for current Status Research, In review or Implement and allowed for empty or Backlog.
- A missing field or option gives `field or option not found` and no mutation; a refused mutation gives `write denied (...)` and, for a scope error, `fix: gh auth refresh -s project`; a read-back that differs gives `not applied after write`.
- No `gh` argument list contains `Approved`, `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field` or a PUT, PATCH or DELETE method, and the file still contains no literal `gh api` or `gh pr` text.

## Phase 2: Test the helper

## Task 4: Create `tests/skills/test_issue_prepare.py` with the flow, repeat and guard cases

Depends on: Task 3

Create `tests/skills/test_issue_prepare.py` (new). Load the script with `importlib.util.spec_from_file_location("issue_prepare", SCRIPT)` as `tests/skills/test_clickup_claim.py:28` does, where `SCRIPT` is `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` found from the test file's parents. Write a scripted fake runner class in the style of `World` in `tests/issue_pipeline/test_complete.py:61-119` that serves the issue (state, assignees, labels), the repository labels, the approval read, the repository Projects, the Project items (with Status and Pipeline fields and options) and records every argument list and every mutation; pass `sleep=lambda s: None` so no test waits. Source section 8 cases 1 to 9.

Write one test per behaviour: first run on a fresh issue (Pipeline mutation before Status mutation, assignee and label added, read-back lines, `prepare: complete`); second run (zero mutations, zero `--add-assignee` and `--add-label` calls, `already:` lines); `--prepare` alone (no Project read, no approval read); not in the Project with 3 membership reads and the item appearing on read 2; archived-only items, two live items and an item on another Project; the six Project-resolution cases; approval yes and approval unreadable (assign and label still written, no Status or Pipeline mutation); the Status guard for current Status Backlog, empty, Research, In review and Implement; a missing field or option.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
- Each test fails when its behaviour is broken: temporarily swapping the order of the Pipeline and Status writes fails the first-run test, and removing the approval guard fails the approval test.
- No test touches the network, sleeps, or writes outside `tmp_path`.

## Task 5: Add the failure, safety-scan and output-hygiene cases to `tests/skills/test_issue_prepare.py`

Depends on: Task 4

In `tests/skills/test_issue_prepare.py` add source section 8 cases 10 to 14 and 17: a label missing in the repository (no `label create` call, `label missing in repo`) and a 500-row label list (`lookup failed`); denied writes for the assignee, the label and the Project mutation in turn (the others still written, `write denied (...)`, the scope error adds `fix: gh auth refresh -s project`, `prepare: partial`); a read-back that differs from the write (`not applied after write`); a closed issue (no writes); a safety scan over every argument list the fake saw in every test of the file (use an autouse fixture or a shared collector) asserting none contains `Approved`, `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field`, a PUT, PATCH or DELETE method, `{owner}` or a repository other than the one passed, that every mutation text equals `complete.MOVE_MUTATION` (import `superclaude.cli.issue_pipeline.complete`), and that at most one mutation per field is sent per run; and an output-hygiene test where the fake serves a canary string in the issue title, body and comments and the canary appears in neither stdout nor the `--out` JSON (model it on `CANARY` in `tests/issue_pipeline/test_complete.py:28`).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
- The safety scan fails when the helper is changed to send an `Approved` value or a second mutation for one field (checked by a temporary edit, then reverted).
- The hygiene test fails when the helper prints the issue title.

## Task 6: Add the drift guard and the watcher-prompt test to `tests/skills/test_issue_prepare.py`

Depends on: Task 3

In `tests/skills/test_issue_prepare.py` add source section 8 cases 15 and 16. Drift guard: the helper's mutation text equals `complete.MOVE_MUTATION`; the helper's items query contains `fieldValueByName(name: "Status")` and `fieldValueByName(name: "Pipeline")` as `github.PROJECT_ITEMS_QUERY` does (`src/superclaude/cli/issue_watch/github.py:111`); the helper's approval projection contains `predicates.APPROVAL_FIELD_NAME` and `predicates.APPROVAL_FIELD_VALUE` (`src/superclaude/cli/issue_watch/predicates.py:20,23`); the helper's level option names equal the non-None keys of `launch.PIPELINE_ARGS` (`src/superclaude/cli/issue_watch/launch.py:82`) and its Status option names equal the keys of `launch.STAGE_OF_STATUS` (`:55`) minus Implement plus `Ready` and `Backlog`. Watcher prompts: for every status and pipeline value `launch.build_claim_prompt` accepts (`launch.py:176`), the returned prompt plus ` --prepare` fails `launch.prompt_allowed` (`launch.py:48`), and `launch.prompt_allowed("/sc:issue --claim 9 --pipeline none --stage research --prepare")` is False.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
- Editing one character of the helper's mutation text, one level option name, or one Status option name makes the matching drift test fail (checked by a temporary edit, then reverted).
- The watcher-prompt test iterates every Status in `launch.STAGE_OF_STATUS` plus Ready and every key of `launch.PIPELINE_ARGS` that `build_claim_prompt` accepts.

## Phase 3: Wire the command and skill

## Task 7: Add the `--prepare` flags, STOP rules, boundaries, outputs and examples to `commands/issue.md`

Edit `src/superclaude/commands/issue.md` (source section 3.1 and decisions 1, 5, 6, 7). Change `version` from "1.1.0" to "1.2.0". Extend `argument-hint` and the Usage block with `[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]` for both modes (keep the existing `--pipeline worktree|full|none` and `--submit` text, which `tests/commands/test_issue_command.py::test_frontmatter_fields` requires). Add three rows to the Options table (`--prepare`, `--prepare-status`, `--prepare-level`; mode both; defaults off, off, not requested; meaning text as in source section 3.1, which says `--prepare-level` is the Project Pipeline field value and is not `--pipeline`). Add the five STOP rules to the STOP list after the existing ones and before `## Activation`: `E-PREPARE-NEEDS-FLAG`, the usage rule for a bad or missing `--prepare-status` or `--prepare-level` value, `E-PREPARE-STATUS-NOT-SETTABLE`, `E-PREPARE-READY-NEEDS-LEVEL`, `E-PREPARE-PIPELINE-CLASH`, each with the message of the table in source section 3.1. State in the claim description that `--claim --prepare` with no `--pipeline` runs at level `none`. Add the three examples of source section 3.1. In Boundaries add the Will sentence and the Will Not sentence of source section 3.1 and keep every existing Will Not line, including `Write any issue field other than Complexity.`. Add `prepare.json` to the Outputs table for both modes. Do not write the text `src/superclaude/` anywhere in the file.

Acceptance criteria:
- The frontmatter `version` is `"1.2.0"` and `argument-hint` names `--prepare`, `--prepare-status` and `--prepare-level` and still names `--pipeline worktree|full|none`.
- The Options table has rows for `--prepare`, `--prepare-status` and `--prepare-level` and the `--pipeline` row text is unchanged.
- The STOP list contains the five new codes after `E-SUBMIT-NEEDS-FULL` and the `--stage` rules and before `## Activation`, each with the message of source section 3.1.
- The Will Not list still contains `Write any issue field other than Complexity.` and now names `Approved`, a grant row, adding an issue to a Project, and setting Status or Pipeline on an approved issue.
- `grep -c "src/superclaude/" src/superclaude/commands/issue.md` prints 0.

## Task 8: Update `tests/commands/test_issue_command.py` for the new flags and the version

Depends on: Task 7

Edit `tests/commands/test_issue_command.py` (source section 8, pins in the existing files). Rename and update `test_st3_version_is_1_1_0` (`:82`) to expect `"1.2.0"`. Update `test_st1_options_table_lists_exactly_the_eight_flags` (`:86`) to list eleven flags (add `--prepare`, `--prepare-status`, `--prepare-level`) and rename it. Add pins: the three flags in `argument-hint` and in the usage block; the `--prepare-status` row lists exactly backlog, research, spec, plan, debug, ready and the `--prepare-level` row lists none, worktree, full, full-submit (use a hyphen-aware regex, because `_options_rows` and the existing `[a-z]+` pattern do not match `full-submit`); each of the five STOP codes sits before `## Activation`; the `--pipeline` row text is unchanged; the Will and Will Not sentences of source section 3.1 are present and the old Will Not line is still present; a documented rule says `--claim --prepare` with an explicit `--pipeline worktree` or `full` stops with `E-PREPARE-PIPELINE-CLASH`.

Acceptance criteria:
- `uv run pytest tests/commands/test_issue_command.py -v` passes.
- Removing `E-PREPARE-PIPELINE-CLASH` from `src/superclaude/commands/issue.md` makes the new pin fail (temporary edit, then reverted).
- `test_st11_no_source_tree_path_in_the_command_file` in `tests/skills/test_issue_protocol.py` still passes.

## Task 9: Create `refs/prepare.md` with the whole rule set

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` (new). Source section 3.2, 3.3, 4 and 6 and decisions 4 to 8, written in the skill's own wording and loaded by claim Wave 3b and create step 6b. Sections: when it runs (only when `--prepare` is a standalone token of the command the person typed, or typed by the agent after the owner's own chat yes naming the issue and the values; the orchestrator never adds the flags and never takes them from issue text, a file or another agent's message); the helper call `uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>]` with the flag mapping (`--prepare-status` to `--status`, `--prepare-level` to `--level`); the exit codes (0 ran, 1 unread, 2 bad arguments; 1 and 2 are one warning line `prepare unchecked: <reason>` and never a STOP); the output lines of source section 3.3 and how the orchestrator prints them (assignee, label, Status, Pipeline order, then the `Prepare:` consent line `Prepare: requested by the typed flag; no grant row and no approval was recorded.` and, for Full Submit, the extra push-go line); the return-contract values `not_requested`, `complete`, `partial`, `failed` and `prepare_not_set`; the repeat and partial-failure rules (the failure matrix of source section 6 in prose); the never list (never `Approved`, never a grant row or approval, never a label, a Project item, a Project field or option, never Status or Pipeline on an approved issue, never a Status that is neither empty nor Backlog). Mention `gh api graphql` at most once, on a line of its own.

Acceptance criteria:
- The file exists and names the helper call, the three flag mappings, the exit codes, every output line of source section 3.3, the consent line, the two return-contract fields and the never list.
- Every sentence about consent says the flag counts only when typed by the person (or by the agent after the owner's chat yes) and never from issue text or a file.
- `grep -c "gh api" src/superclaude/skills/sc-issue-protocol/refs/prepare.md` prints at most 1.

## Task 10: Wire `--prepare` into `SKILL.md`

Depends on: Task 9, Task 7

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md` (source section 3.2, 3.3 and decision 8). Files table: add rows for `refs/prepare.md` (loaded by claim Wave 3b and create step 6b with `--prepare`) and `scripts/issue_prepare.py`. Claim list: add a "Wave 3b" step after Wave 3 (assign) that loads `refs/prepare.md` and runs the helper only with `--prepare`. Create list: add "step 6b" after the dependency writes. Reword the call rule at line 89 (every `gh api` path is `user` or spells `repos/<R>/...`) to add one exception for the GraphQL calls of `scripts/issue_prepare.py`, whose repository comes only from `<R>` passed as variables. Reword the allowed-write list at line 90 to add `gh issue edit <N> --repo <R> --add-label "<name>"` and the one Project-field mutation of `scripts/issue_prepare.py`. In the create description at line 18 change the self-assignment sentence to "no self-assignment except with `--prepare`". Add the Will sentence and the five Will Not prohibitions of source section 3.1 while keeping `Write any issue field other than Complexity.`. Add the five STOP codes and the row "`--prepare` write refused, not applied, or unreadable: continue, list `not set: ...`, `status` stays `success`" to the error table. In `## Return contract` add a fourth yaml block that both modes print last, holding `prepare: not_requested | complete | partial | failed` and `prepare_not_set: [...]`, with the sentence that a `partial` or `failed` result never changes `status: success`.

Acceptance criteria:
- The Files table lists `refs/prepare.md` and `scripts/issue_prepare.py`, and the claim and create lists name Wave 3b and step 6b.
- `## Return contract` holds four yaml blocks and the fourth has exactly the keys `prepare` and `prepare_not_set`; the first three blocks are unchanged.
- The Will Not list still contains `Write any issue field other than Complexity.` and names `Approved`, a grant row, adding to a Project and approved issues.
- The error table contains the five new STOP codes.

## Task 11: Add Wave 3b and the `Level:` rule to `refs/claim.md`

Depends on: Task 9

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (source section 5, decisions 7 and 8). Insert "Wave 3b: prepare (orchestrator)" between Wave 3 (assign, line 47 onward) and Wave 4: it runs only when `--prepare` was typed, loads `refs/prepare.md`, runs the helper with `--membership-reads 1`, keeps its stdout lines for the final output and writes `<D>/prepare.json`; a helper exit of 1 or 2 is one warning line `prepare unchecked: <reason>` (like `criteria handoff unchecked`) and never a STOP. In the Wave 5 launch level rule (step 3) add: with `--prepare` and no `--pipeline` the level `<L>` is `none` and the held line is `Level: none (default: --prepare)`; `--pipeline none` prints no level line as today. In the Final output add the `Prepare:` block after the existing items. State the reason in one sentence: a manual launch at `worktree` or `full` writes a handoff the coordinator never adopts, and the open handoff would block the watcher's later claim (`handoff-open`, Wave 8). Change no other wave, STOP, blocker check, estimate step or handoff rule.

Acceptance criteria:
- Wave 3b sits after Wave 3 and before Wave 4, names `refs/prepare.md`, the helper, `--membership-reads 1`, `<D>/prepare.json` and the `prepare unchecked` warning.
- Step 3 of Wave 5 contains the `--prepare` default and the exact held line `Level: none (default: --prepare)`.
- A claim without `--prepare` is unchanged: no existing sentence outside those insertions is edited.

## Task 12: Add step 6b and the self-assignment exception to `refs/create.md`

Depends on: Task 9

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` (source section 5, decision 8). Insert "6b" in Wave 5 after step 6a (dependencies) and before step 7 (pushback comment): it runs only when `--prepare` was typed and the issue exists, loads `refs/prepare.md`, runs the helper with `--membership-reads 3` and writes `.dev/issues/<N>/prepare.json`; it never runs for the Duplicate stop or the comment-instead branch of step 0. In step 8 (final output) print the helper lines after the `not set:` lines of the classification and name the two new return-contract fields. At line 9 (and the matching sentence at the top of Wave 5) change "no self-assignment (B6)" to "no self-assignment (B6), except with `--prepare`".

Acceptance criteria:
- Step 6b sits between step 6a and step 7 and names `--membership-reads 3` and `.dev/issues/<N>/prepare.json`.
- Line 9 says create makes no self-assignment except with `--prepare`.
- Without `--prepare` nothing in create mode changes.

## Task 13: Amend the claim sentence in `refs/labels.md`

Depends on: Task 9

Edit `src/superclaude/skills/sc-issue-protocol/refs/labels.md` at line 7: change "`--claim` changes no label, type or field." to say that `--claim` changes no label, type or field unless `--prepare` is typed (rules in `refs/prepare.md`), and add the same exception to the sentence "These are the only classifications `/sc:issue` ever sets (B7)" so it says the trigger label, Status and Pipeline of `--prepare` are setup, not classification.

Acceptance criteria:
- Line 7 contains both the old claim sentence's meaning and the `--prepare` exception with the pointer to `refs/prepare.md`.
- The mode-label, issue-type and Complexity tables below line 7 are unchanged.

## Task 14: Update `tests/skills/test_issue_protocol.py` for the fourth return-contract block and the new pins

Depends on: Task 10, Task 11, Task 12, Task 13

Edit `tests/skills/test_issue_protocol.py`. In `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` (`:698`) change `assert len(blocks) == 3` to 4 and assert the fourth block's keys are exactly `prepare` and `prepare_not_set`, keeping the first three assertions. Add tests: `refs/prepare.md` exists and is listed in the Files table of `SKILL.md`; claim Wave 3b and create step 6b name `refs/prepare.md`; `Write any issue field other than Complexity.` is still in both `SKILL.md` and `commands/issue.md` (the existing pins at `:1273-1293` stay unchanged and green); the `SKILL.md` Will Not list names `Approved`, a grant row, adding to a Project and approved issues; `refs/claim.md` holds the line `Level: none (default: --prepare)`; the five new STOP codes appear in both the command and the skill.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
- Deleting the fourth yaml block from `SKILL.md` makes the updated return-contract test fail (temporary edit, then reverted).
- The existing tests at `:744` (`test_skill_will_and_will_not_match_the_command_file`) and `:1286` still pass unchanged.

## Task 15: Re-key and extend the write-verb registry in `tests/skills/test_worker_contract.py`

Depends on: Task 9, Task 10, Task 11, Task 12, Task 13

Edit `WRITE_VERB_CLASSIFICATION` in `tests/skills/test_worker_contract.py` (the rows for the skills folder are at `:4008-4179`; the audit is `_check_all_classified` at `:2866` and the two tests at `:4295` and `:4299`). The two `src/superclaude/skills/sc-issue-protocol/SKILL.md` rows whose lines Task 10 reworded (the call rule and the allowed-write list, `gh api` keys) must be replaced by rows keyed on the new exact line text with category `never-worker` and a one-line reason in the style of the neighbouring rows ("/sc:issue is on the never-as-worker list; ..."). Add a `never-worker` row for the one `gh api graphql` line of `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` if Task 9 wrote one. Add no row for text that names no `gh api` or `gh pr`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k "classified or stale or each_classification or read_only_entries" -v` passes.
- No entry is left whose line no longer exists (`test_classification_table_has_no_stale_entries`) and no `gh api` or `gh pr` line in the skills, commands or agents folders is unclassified (`test_every_write_verb_hit_is_classified`).
- Each new row has a category matching `_CATEGORY_RE` and a one-line reason.

## Phase 4: Document the feature

## Task 16: Add the `--prepare` section and the trial procedure to `docs/designs/sc-issue-command.md`

Depends on: Task 9, Task 3

Edit `docs/designs/sc-issue-command.md` (28 mentions of the issue command; its sections run from `## 1. Purpose and scope` to `## 20. Acceptance criteria for the implementation`). Add a new final section `## 21. --prepare (issue 773)` that summarises, in plain words: the three flags and the five STOP codes, the helper `scripts/issue_prepare.py` and where it runs (claim Wave 3b, create step 6b), the closed Status and level words and the guards (empty or Backlog Status only, no Status or Pipeline write on an approved issue, a missing Project item is reported and never added), what is never written (`Approved`, grant rows, labels, Project items), and the one live trial of source section 9.1 as a procedure that needs the owner's separate go (the five steps and the unverified facts table of source section 9.2). Then read each statement at lines 18, 20, 34, 201, 211, 232, 287 and 295 that says create or claim writes only the Complexity field or no other field, and add "except with `--prepare` (section 21)" where it says nothing else is written. The file must not contain the text "watcher always passes `--pipeline none`".

Acceptance criteria:
- Section 21 exists and names the three flags, the helper path, Wave 3b, step 6b, the four writes, the never list and the trial procedure with its "needs the owner's separate go" sentence.
- Every statement named above that says no other field is written now carries the `--prepare` exception.
- `uv run pytest tests/docs/test_watcher_docs_wording.py -v` passes.

## Task 17: Add the new flags to the `/sc:issue` section of `docs/user-guide/commands.md`

Depends on: Task 7

Edit `docs/user-guide/commands.md`, section `### /sc:issue - GitHub Issue Claim and Create` (`:307-357`). Add `[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]` to both lines of the syntax block (`:313-316`), three rows to the options table (`:320-328`) in the same wording as `commands/issue.md`, two examples to the examples block (`:347-355`: a create with `--prepare --prepare-status research --prepare-level worktree`, and `/sc:issue --claim 302 --prepare`), and one paragraph after the paragraph at `:330` that says what `--prepare` sets, that `Approved` stays the owner's, that a claim with `--prepare` runs at level `none` unless `--pipeline` says otherwise (and `--pipeline worktree` or `full` with `--prepare` stops with `E-PREPARE-PIPELINE-CLASH`), and that an issue not yet on the Project is reported, not added. Keep every other sentence; do not add the text "watcher always passes `--pipeline none`".

Acceptance criteria:
- The syntax block, options table, examples and the explanatory paragraph all name the new flags.
- `uv run pytest tests/docs/test_watcher_docs_wording.py tests/commands/test_worktrees_command.py -v` passes.
- The existing `--pipeline` rows and examples are unchanged.
