df5f36938acc177359803d46a6fd33ddeb537f10
Review one task for spec compliance.

Task brief: 
Depends on: Task 7, Task 20, Task 22

Write `TD/test_preview_iteration4.py`, `TD/test_rollover_worked_example.py` and `TD/test_real_planning_run.py` with scrubbed fixtures `TD/fixtures/preview/iteration4-preview-scrubbed.json` and `iteration4-preview-scrubbed.md` and the receipts of task 8, from DESIGN section 18 (C-1 acceptance 1, 2, 4 and 5), section 8 ("Worked example") and section 16 (`test_preview_iteration4.py`). Read the real preview and receipt files read only (`IRONFLOW/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.json`, `.md` and the two push receipts) for their layout and fixed wording, then write the scrubbed copies with made-up, consistently replaced ids, names and urls (the id scan of `TD/idrules.py` passes; see the Fixture folders constraint). The replay runs the verbs `intake`, `read`, `derive`, `texts` (a test helper fills the stub deterministically in place of the model, with the fake planning driver answering `ok`) and `preview` through `TD/verbs.py` on the Iteration-4-shaped planning run with no receipt imported, and asserts: 17 items (5 feature items and 12 task items) whose list id, due date, priority, tags, Department ids and assignee ids equal the scrubbed preview's, whose issue set per task equals the scrubbed receipt's, each name and description the rendering of its template (golden and byte for byte, DESIGN 18 acceptance 4), holding its recovery line where the template puts it, and whose every fixed template line is, word for word, a line of the scrubbed preview; and a second case with the Iteration 4 receipt imported as the run's own iteration giving 0 creates and 17 `unchanged`. The worked-example test imports the scrubbed Iteration 3 receipt through a `receipt_imports` entry with a `default_repo` and runs the rollover against the Iteration-4-shaped plan, and asserts the rows of DESIGN section 8's table: the parent-type old item and the two person items; the person item with 12 stories closes with 4 `done`, 1 `cancelled` and 7 `rolled-over-reassigned` lines naming the new tasks of the right person, no reassign offered because its open stories go to two people; the person item with 2 stories closes with 2 `done`; the parent closes last with a comment naming the three new tasks; a bare number that exists in two repositories is matched to the default repository only; and each story has the rule that fired. The opt-in case, in `TD/test_preview_iteration4.py`, runs when the environment variable `ITERCLICK_REAL_ITERATION4_DIR` names a folder holding the real files and compares the same field values with the real preview JSON itself (DV-D4); it is skipped with a stated reason when the variable is unset (the ordinary suite), and it prints no real value. For this task's acceptance run it once with the variable set to `IRONFLOW/.dev/onboarding-doc-20260831/clickup/` (read only) and save the output to `./artifacts/t23-optin.log`. `TD/test_real_planning_run.py` uses `build_real_i1_run` from task 7 (a planning run folder produced by the real I-1 code): it runs `intake`, `read`, `derive`, `texts` (helper-filled), `preview` and `finish` on it with the fake ClickUp and the fake planning driver and asserts a pass: `intake` accepts the folder (it carries the plan approval that task 7's helper recorded through `ruling approve`, B8), the contract file is written and the item count equals the plan's task and feature counts; only if task 7 recorded in `./artifacts/deviations.md` that the real folder still fails `intake_test`, the test asserts that exact refusal code and the exact missing key instead, so a later planning change flips the test (B8).

Acceptance criteria:
T23.AC1: `TD/test_preview_iteration4.py`, `TD/test_rollover_worked_example.py` and `TD/test_real_planning_run.py` pass under E0 with the fake transport recording only `GET` requests.
T23.AC2: The replay's 17 items equal the scrubbed preview in the six field families named above and each item's rendering equals its golden bytes.
T23.AC3: The worked-example counts are asserted: 4 done, 1 cancelled, 7 rolled-over-reassigned for the larger item; 2 done for the smaller; parent closes last.
T23.AC4: The opt-in case passes against the real files (`./artifacts/t23-optin.log` shows it passed and no real value); if the IRONFLOW folder or a file is absent, or the case fails, the task records `blocked` with the observed difference by field family (never a real value) in `./artifacts/deviations.md`, and the build's result names acceptance condition 1's real-file half as not met.
T23.AC5: `TD/test_real_planning_run.py` shows a full pass on the real I-1 folder through `intake`, `read`, `derive`, `texts`, `preview` and `finish` (the exact refusal only where task 7's deviations line records that the folder still fails `intake_test`, B8); no real id, name or url appears in the repository (the scan passes on every new fixture); pinned ruff is clean on the new files.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: df5f36938acc177359803d46a6fd33ddeb537f10
Diff against the start snapshot: # diff against the start snapshot df5f36938acc177359803d46a6fd33ddeb537f10 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/finish_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
1c1
< ### Sample iteration 9: Coordinators and watchers
---
> ### Sample iteration 9: Lanterns and harbors
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
1c1
< ### Cy: iteration 9, Coordinators and watchers (2 issues)
---
> ### Cy: iteration 9, Lanterns and harbors (2 issues)
3c3
< Assignee: Cy. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
---
> Assignee: Cy. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
1c1
< ### Ben: iteration 9, Coordinators and watchers (4 issues)
---
> ### Ben: iteration 9, Lanterns and harbors (4 issues)
3c3
< Assignee: Ben. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
---
> Assignee: Ben. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
1c1
< ### Ada: iteration 9, Coordinators and watchers (1 issue)
---
> ### Ada: iteration 9, Lanterns and harbors (1 issue)
3c3
< Assignee: Ada. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
---
> Assignee: Ada. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
1c1
< {"_provenance": "The shape of the published Iteration 4 plan (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: theme names are the shortened published titles, every issue title, body, login and number is generated by planrun.py and invented, so no issue text, person or token of the real run is in it. The three people are invented first names (their ids sort in the order of the three people of the design table); per-theme story counts were chosen so the per-person, per-feature counts are the ones of that table (45, 60 and 24 stories; 12 tasks).",
---
> {"_provenance": "The shape of the published Iteration 4 plan (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: feature and theme names are invented words (the published ones were replaced), every issue title, body, login and number is generated by planrun.py and invented, so no issue text, person or token of the real run is in it. The three people are invented first names (their ids sort in the order of the three people of the design table); per-theme story counts were chosen so the per-person, per-feature counts are the ones of that table (45, 60 and 24 stories; 12 tasks).",
7c7
<   {"id": "coordinators", "name": "Coordinators and watchers", "meaning": "Coordinator skills and the issue watcher run claimed work end to end.",
---
>   {"id": "coordinators", "name": "Lanterns and harbors", "meaning": "Lamps and harbor lookouts carry sailed cargo from dock to dock.",
9,13c9,13
<     {"name": "coordinator skill build", "owner": "rhea", "stories": 16},
<     {"name": "issue watcher follow-ups and sandbox fixtures", "owner": "ceri", "stories": 18},
<     {"name": "coordinator operation: sweep, wake, restart", "owner": "wren", "stories": 3},
<     {"name": "claim, approval and hand-off pipeline", "owner": "wren", "stories": 3}]},
<   {"id": "worker-safety", "name": "Worker safety and review quality", "meaning": "Workers stay inside their limits and reviews find real defects.",
---
>     {"name": "lantern wick build", "owner": "rhea", "stories": 16},
>     {"name": "harbor lookout follow-ups and sand tray fixtures", "owner": "ceri", "stories": 18},
>     {"name": "lantern operation: trim, light, relight", "owner": "wren", "stories": 3},
>     {"name": "mooring, signoff and hand-over line", "owner": "wren", "stories": 3}]},
>   {"id": "worker-safety", "name": "Bridges and inspection quality", "meaning": "Builders stay inside their limits and surveys find real cracks.",
15,19c15,19
<     {"name": "worker safety", "owner": "ceri", "stories": 11},
<     {"name": "review panel and spec-panel variants", "owner": "ceri", "stories": 10},
<     {"name": "reflect and workflow review", "owner": "wren", "stories": 4},
<     {"name": "troubleshoot, Jev preflight, confidence check", "owner": "wren", "stories": 3}]},
<   {"id": "platform", "name": "Platform, Orca and infrastructure", "meaning": "The workspace platform and the machines under it.",
---
>     {"name": "bridge safety", "owner": "ceri", "stories": 11},
>     {"name": "survey panel and sketch-panel variants", "owner": "ceri", "stories": 10},
>     {"name": "mirror and route review", "owner": "wren", "stories": 4},
>     {"name": "repair, dock preflight, certainty check", "owner": "wren", "stories": 3}]},
>   {"id": "platform", "name": "Foundations, engines and plumbing", "meaning": "The base floor and the machines under it.",
21,25c21,25
<     {"name": "workspace platform", "owner": "rhea", "stories": 8},
<     {"name": "Orca and the IronOrca repo", "owner": "rhea", "stories": 8},
<     {"name": "upstream monitoring and Orca currency", "owner": "ceri", "stories": 9},
<     {"name": "Proxmox and the claude-pve wrapper", "owner": "ceri", "stories": 9}]},
<   {"id": "tooling", "name": "Developer tooling, release and harness", "meaning": "Local tooling, CI, releases and the evaluation harness.",
---
>     {"name": "floor plan base", "owner": "rhea", "stories": 8},
>     {"name": "Whale and the Whalepen repo", "owner": "rhea", "stories": 8},
>     {"name": "upstream watching and whale currency", "owner": "ceri", "stories": 9},
>     {"name": "Mason and the brick-gate wrapper", "owner": "ceri", "stories": 9}]},
>   {"id": "tooling", "name": "Workshop tools, shipping and rigging", "meaning": "Local gear, checks, shipping and the scoring rig.",
27,31c27,31
<     {"name": "closeout, worktrees, agent roster, local tooling", "owner": "rhea", "stories": 4},
<     {"name": "IronFlow repo, CI and harness packaging", "owner": "rhea", "stories": 4},
<     {"name": "release process and 6.0.0 leftovers", "owner": "ceri", "stories": 2},
<     {"name": "eval framework", "owner": "wren", "stories": 11}]},
<   {"id": "knowledge", "name": "Company knowledge and reporting", "meaning": "What people see and the knowledge base behind it.",
---
>     {"name": "wrap-up, side benches, crew roster, local gear", "owner": "rhea", "stories": 4},
>     {"name": "Foundry repo, checks and rig packaging", "owner": "rhea", "stories": 4},
>     {"name": "shipping process and old leftovers", "owner": "ceri", "stories": 2},
>     {"name": "scoring framework", "owner": "wren", "stories": 11}]},
>   {"id": "knowledge", "name": "Library shelves and summaries", "meaning": "What visitors see and the shelves behind it.",
33,35c33,35
<     {"name": "person-facing views", "owner": "rhea", "stories": 3},
<     {"name": "Ironeye reporting", "owner": "rhea", "stories": 2},
<     {"name": "Ironbrain knowledge base", "owner": "ceri", "stories": 1}]}],
---
>     {"name": "visitor-facing views", "owner": "rhea", "stories": 3},
>     {"name": "Hawkview reporting", "owner": "rhea", "stories": 2},
>     {"name": "Cairn knowledge base", "owner": "ceri", "stories": 1}]}],
## FILE tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
```
[
  {
    "key": [
      "feature",
      "coordinators"
    ],
    "name": "Sample iteration 4: Lanterns and harbors",
    "markdown_description": "This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Ceri 18, Rhea 16, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"coordinators\", null]"
  },
  {
    "key": [
      "task",
      "coordinators",
      "rhea"
    ],
    "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"rhea\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "coordinators",
      "ceri"
    ],
    "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"ceri\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "coordinators",
      "wren"
    ],
    "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35\n- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36\n- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37\n- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38\n- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39\n- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"wren\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "feature",
      "worker-safety"
    ],
    "name": "Sample iteration 4: Bridges and inspection quality",
    "markdown_description": "This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"worker-safety\", null]"
  },
  {
    "key": [
      "task",
      "worker-safety",
      "ceri"
    ],
    "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
    "markdown_description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"ceri\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "worker-safety",
      "wren"
    ],
    "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
    "markdown_description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"wren\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "feature",
      "platform"
    ],
    "name": "Sample iteration 4: Foundations, engines and plumbing",
    "markdown_description": "This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Ceri 18, Rhea 16). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"platform\", null]"
  },
  {
    "key": [
      "task",
      "platform",
      "rhea"
    ],
    "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
    "markdown_description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69\n- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70\n- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71\n- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72\n- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73\n- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74\n- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75\n- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"rhea\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "platform",
      "ceri"
    ],
    "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
    "markdown_description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"ceri\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "feature",
      "tooling"
    ],
    "name": "Sample iteration 4: Workshop tools, shipping and rigging",
    "markdown_description": "This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Ceri 2, Rhea 8, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"tooling\", null]"
  },
  {
    "key": [
      "task",
      "tooling",
      "rhea"
    ],
    "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103\n- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104\n- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105\n- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106\n- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"rhea\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "tooling",
      "ceri"
    ],
    "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"ceri\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "tooling",
      "wren"
    ],
    "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"wren\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "feature",
      "knowledge"
    ],
    "name": "Sample iteration 4: Library shelves and summaries",
    "markdown_description": "This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Ceri 1, Rhea 5). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"knowledge\", null]"
  },
  {
    "key": [
      "task",
      "knowledge",
      "rhea"
    ],
    "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
    "markdown_description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"rhea\"]\n\n- Time for this work is logged on this task"
  },
  {
    "key": [
      "task",
      "knowledge",
      "ceri"
    ],
    "name": "Ceri: iteration 4, Library shelves and summaries (1 issue)",
    "markdown_description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"ceri\"]\n\n- Time for this work is logged on this task"
  }
]
```
## FILE tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
```
{
  "schema_version": 1,
  "mode": "preview",
  "approved_for_push": false,
  "target": {
    "workspace_id": "9000101",
    "folder_id": "9000102",
    "folder_url": "https://app.clickup.com/9000101/v/o/f/9000102",
    "list_id": "9000103",
    "list_name": "Sample sprint list"
  },
  "source_document": {
    "repository": "sample-org/web",
    "path": ".dev/iterations/iteration-4/stories.json",
    "branch": "integration"
  },
  "defaults": {
    "status": "to do",
    "department": {
      "field_id": "00000000-0000-4000-8000-000000000011",
      "option_id": "00000000-0000-4000-8000-000000000012",
      "name": "AI"
    }
  },
  "unresolved": [],
  "stories": [
    {
      "local_id": "it4-story-a",
      "item_type": "story",
      "name": "Sample iteration 4: Lanterns and harbors",
      "description": "This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Rhea 16, Ceri 18, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
      "status": "to do",
      "priority": "high",
      "tags": [
        "ai",
        "internal",
        "story"
      ],
      "due": "2027-01-15 10:00 UTC",
      "assignee_ids": [],
      "assignee_names": [],
      "success_criteria": [
        "Every task is closed",
        "Anything left over is written on its GitHub issue"
      ],
      "custom_fields": {
        "department": "AI"
      },
      "subtasks": [
        {
          "local_id": "it4-task-a-rhea",
          "item_type": "subtask",
          "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000202
          ],
          "assignee_names": [
            "Rhea Marsh"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#1",
            "sample-org/web#2",
            "sample-org/web#3",
            "sample-org/web#4",
            "sample-org/web#5",
            "sample-org/web#6",
            "sample-org/web#7",
            "sample-org/web#8",
            "sample-org/web#9",
            "sample-org/web#10",
            "sample-org/web#11",
            "sample-org/web#12",
            "sample-org/web#13",
            "sample-org/web#14",
            "sample-org/web#15",
            "sample-org/web#16"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-a-ceri",
          "item_type": "subtask",
          "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000201
          ],
          "assignee_names": [
            "Ceri Dunmore"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#17",
            "sample-org/web#18",
            "sample-org/web#19",
            "sample-org/web#20",
            "sample-org/web#21",
            "sample-org/web#22",
            "sample-org/web#23",
            "sample-org/web#24",
            "sample-org/web#25",
            "sample-org/web#26",
            "sample-org/web#27",
            "sample-org/web#28",
            "sample-org/web#29",
            "sample-org/web#30",
            "sample-org/web#31",
            "sample-org/web#32",
            "sample-org/web#33",
            "sample-org/web#34"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-a-wren",
          "item_type": "subtask",
          "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35\n- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36\n- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37\n- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38\n- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39\n- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000203
          ],
          "assignee_names": [
            "Wren"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#35",
            "sample-org/web#36",
            "sample-org/web#37",
            "sample-org/web#38",
            "sample-org/web#39",
            "sample-org/web#40"
          ],
          "custom_fields": {
            "department": "AI"
          }
        }
      ]
    },
    {
      "local_id": "it4-story-b",
      "item_type": "story",
      "name": "Sample iteration 4: Bridges and inspection quality",
      "description": "This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
      "status": "to do",
      "priority": "high",
      "tags": [
        "ai",
        "internal",
        "story"
      ],
      "due": "2027-01-15 10:00 UTC",
      "assignee_ids": [],
      "assignee_names": [],
      "success_criteria": [
        "Every task is closed",
        "Anything left over is written on its GitHub issue"
      ],
      "custom_fields": {
        "department": "AI"
      },
      "subtasks": [
        {
          "local_id": "it4-task-b-ceri",
          "item_type": "subtask",
          "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
          "description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000201
          ],
          "assignee_names": [
            "Ceri Dunmore"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#41",
            "sample-org/web#42",
            "sample-org/web#43",
            "sample-org/web#44",
            "sample-org/web#45",
            "sample-org/web#46",
            "sample-org/web#47",
            "sample-org/web#48",
            "sample-org/web#49",
            "sample-org/web#50",
            "sample-org/web#51",
            "sample-org/web#52",
            "sample-org/web#53",
            "sample-org/web#54",
            "sample-org/web#55",
            "sample-org/web#56",
            "sample-org/web#57",
            "sample-org/web#58",
            "sample-org/web#59",
            "sample-org/web#60",
            "sample-org/web#61"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-b-wren",
          "item_type": "subtask",
          "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
          "description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000203
          ],
          "assignee_names": [
            "Wren"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#62",
            "sample-org/web#63",
            "sample-org/web#64",
            "sample-org/web#65",
            "sample-org/web#66",
            "sample-org/web#67",
            "sample-org/web#68"
          ],
          "custom_fields": {
            "department": "AI"
          }
        }
      ]
    },
    {
      "local_id": "it4-story-c",
      "item_type": "story",
      "name": "Sample iteration 4: Foundations, engines and plumbing",
      "description": "This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Rhea 16, Ceri 18). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
      "status": "to do",
      "priority": "high",
      "tags": [
        "ai",
        "internal",
        "story"
      ],
      "due": "2027-01-15 10:00 UTC",
      "assignee_ids": [],
      "assignee_names": [],
      "success_criteria": [
        "Every task is closed",
        "Anything left over is written on its GitHub issue"
      ],
      "custom_fields": {
        "department": "AI"
      },
      "subtasks": [
        {
          "local_id": "it4-task-c-rhea",
          "item_type": "subtask",
          "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
          "description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69\n- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70\n- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71\n- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72\n- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73\n- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74\n- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75\n- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000202
          ],
          "assignee_names": [
            "Rhea Marsh"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#69",
            "sample-org/web#70",
            "sample-org/web#71",
            "sample-org/web#72",
            "sample-org/web#73",
            "sample-org/web#74",
            "sample-org/web#75",
            "sample-org/web#76",
            "sample-org/web#77",
            "sample-org/web#78",
            "sample-org/web#79",
            "sample-org/web#80",
            "sample-org/web#81",
            "sample-org/web#82",
            "sample-org/web#83",
            "sample-org/web#84"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-c-ceri",
          "item_type": "subtask",
          "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
          "description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000201
          ],
          "assignee_names": [
            "Ceri Dunmore"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#85",
            "sample-org/web#86",
            "sample-org/web#87",
            "sample-org/web#88",
            "sample-org/web#89",
            "sample-org/web#90",
            "sample-org/web#91",
            "sample-org/web#92",
            "sample-org/web#93",
            "sample-org/web#94",
            "sample-org/web#95",
            "sample-org/web#96",
            "sample-org/web#97",
            "sample-org/web#98",
            "sample-org/web#99",
            "sample-org/web#100",
            "sample-org/web#101",
            "sample-org/web#102"
          ],
          "custom_fields": {
            "department": "AI"
          }
        }
      ]
    },
    {
      "local_id": "it4-story-d",
      "item_type": "story",
      "name": "Sample iteration 4: Workshop tools, shipping and rigging",
      "description": "This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Rhea 8, Ceri 2, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
      "status": "to do",
      "priority": "high",
      "tags": [
        "ai",
        "internal",
        "story"
      ],
      "due": "2027-01-15 10:00 UTC",
      "assignee_ids": [],
      "assignee_names": [],
      "success_criteria": [
        "Every task is closed",
        "Anything left over is written on its GitHub issue"
      ],
      "custom_fields": {
        "department": "AI"
      },
      "subtasks": [
        {
          "local_id": "it4-task-d-rhea",
          "item_type": "subtask",
          "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103\n- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104\n- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105\n- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106\n- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000202
          ],
          "assignee_names": [
            "Rhea Marsh"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#103",
            "sample-org/web#104",
            "sample-org/web#105",
            "sample-org/web#106",
            "sample-org/web#107",
            "sample-org/web#108",
            "sample-org/web#109",
            "sample-org/web#110"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-d-ceri",
          "item_type": "subtask",
          "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000201
          ],
          "assignee_names": [
            "Ceri Dunmore"
          ],
          "success_criteria": [
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#111",
            "sample-org/web#112"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-d-wren",
          "item_type": "subtask",
          "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000203
          ],
          "assignee_names": [
            "Wren"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#113",
            "sample-org/web#114",
            "sample-org/web#115",
            "sample-org/web#116",
            "sample-org/web#117",
            "sample-org/web#118",
            "sample-org/web#119",
            "sample-org/web#120",
            "sample-org/web#121",
            "sample-org/web#122",
            "sample-org/web#123"
          ],
          "custom_fields": {
            "department": "AI"
          }
        }
      ]
    },
    {
      "local_id": "it4-story-e",
      "item_type": "story",
      "name": "Sample iteration 4: Library shelves and summaries",
      "description": "This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Rhea 5, Ceri 1). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
      "status": "to do",
      "priority": "high",
      "tags": [
        "ai",
        "internal",
        "story"
      ],
      "due": "2027-01-15 10:00 UTC",
      "assignee_ids": [],
      "assignee_names": [],
      "success_criteria": [
        "Every task is closed",
        "Anything left over is written on its GitHub issue"
      ],
      "custom_fields": {
        "department": "AI"
      },
      "subtasks": [
        {
          "local_id": "it4-task-e-rhea",
          "item_type": "subtask",
          "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
          "description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000202
          ],
          "assignee_names": [
            "Rhea Marsh"
          ],
          "success_criteria": [
            "Each linked issue is finished and closed, or has a short comment saying what is left and why",
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#124",
            "sample-org/web#125",
            "sample-org/web#126",
            "sample-org/web#127",
            "sample-org/web#128"
          ],
          "custom_fields": {
            "department": "AI"
          }
        },
        {
          "local_id": "it4-task-e-ceri",
          "item_type": "subtask",
          "name": "Ceri: iteration 4, Library shelves and summaries (1 issue)",
          "description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
          "status": "to do",
          "priority": "high",
          "tags": [
            "ai",
            "internal",
            "subtask"
          ],
          "due": "2027-01-15 10:00 UTC",
          "assignee_ids": [
            9000201
          ],
          "assignee_names": [
            "Ceri Dunmore"
          ],
          "success_criteria": [
            "The stories of this task are looked at together before the iteration ends"
          ],
          "github_issues": [
            "sample-org/web#129"
          ],
          "custom_fields": {
            "department": "AI"
          }
        }
      ]
    }
  ]
}
```
## FILE tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
```
# Iteration 4 ClickUp preview (not pushed)

List: Sample sprint list (id 9000103). Status to do, priority high, tags ai and internal, Department AI, due 2027-01-15 10:00 UTC.

5 feature items and 12 person tasks. Time is logged on the person tasks.

## Sample iteration 4: Lanterns and harbors

This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.

40 GitHub issues in this feature (Rhea 16, Ceri 18, Wren 6). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

### Rhea: iteration 4, Lanterns and harbors (16 issues)

Assignee: Rhea Marsh

This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (16):
- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1
- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2
- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3
- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4
- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5
- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6
- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7
- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8
- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9
- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10
- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11
- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12
- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13
- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14
- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15
- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Ceri: iteration 4, Lanterns and harbors (18 issues)

Assignee: Ceri Dunmore

This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (18):
- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17
- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18
- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19
- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20
- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21
- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22
- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23
- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24
- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25
- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26
- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27
- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28
- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29
- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30
- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31
- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32
- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33
- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Wren: iteration 4, Lanterns and harbors (6 issues)

Assignee: Wren

This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (6):
- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35
- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36
- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37
- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38
- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39
- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

## Sample iteration 4: Bridges and inspection quality

This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.

28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

### Ceri: iteration 4, Bridges and inspection quality (21 issues)

Assignee: Ceri Dunmore

This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (21):
- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41
- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42
- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43
- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44
- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45
- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46
- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47
- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48
- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49
- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50
- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51
- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52
- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53
- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54
- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55
- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56
- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57
- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58
- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59
- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60
- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Wren: iteration 4, Bridges and inspection quality (7 issues)

Assignee: Wren

This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (7):
- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62
- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63
- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64
- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65
- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66
- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67
- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

## Sample iteration 4: Foundations, engines and plumbing

This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.

34 GitHub issues in this feature (Rhea 16, Ceri 18). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

### Rhea: iteration 4, Foundations, engines and plumbing (16 issues)

Assignee: Rhea Marsh

This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (16):
- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69
- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70
- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71
- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72
- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73
- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74
- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75
- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76
- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77
- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78
- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79
- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80
- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81
- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82
- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83
- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Ceri: iteration 4, Foundations, engines and plumbing (18 issues)

Assignee: Ceri Dunmore

This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (18):
- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85
- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86
- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87
- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88
- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89
- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90
- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91
- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92
- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93
- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94
- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95
- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96
- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97
- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98
- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99
- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100
- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101
- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

## Sample iteration 4: Workshop tools, shipping and rigging

This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.

21 GitHub issues in this feature (Rhea 8, Ceri 2, Wren 11). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

### Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)

Assignee: Rhea Marsh

This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (8):
- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103
- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104
- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105
- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106
- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107
- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108
- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109
- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)

Assignee: Ceri Dunmore

This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (2):
- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111
- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112

Acceptance criteria:
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)

Assignee: Wren

This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (11):
- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113
- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114
- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115
- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116
- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117
- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118
- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119
- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120
- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121
- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122
- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

## Sample iteration 4: Library shelves and summaries

This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.

6 GitHub issues in this feature (Rhea 5, Ceri 1). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

### Rhea: iteration 4, Library shelves and summaries (5 issues)

Assignee: Rhea Marsh

This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (5):
- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124
- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125
- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126
- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127
- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task

### Ceri: iteration 4, Library shelves and summaries (1 issue)

Assignee: Ceri Dunmore

This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issue (1):
- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129

Acceptance criteria:
- The stories of this task are looked at together before the iteration ends
- Time for this work is logged on this task
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
15c15
<       "name": "Sample iteration 4: Coordinators and watchers",
---
>       "name": "Sample iteration 4: Lanterns and harbors",
24c24
<       "name": "Rhea: iteration 4, Coordinators and watchers (16 issues)",
---
>       "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
52c52
<       "name": "Ceri: iteration 4, Coordinators and watchers (18 issues)",
---
>       "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
82c82
<       "name": "Wren: iteration 4, Coordinators and watchers (6 issues)",
---
>       "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
100c100
<       "name": "Sample iteration 4: Worker safety and review quality",
---
>       "name": "Sample iteration 4: Bridges and inspection quality",
109c109
<       "name": "Ceri: iteration 4, Worker safety and review quality (21 issues)",
---
>       "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
142c142
<       "name": "Wren: iteration 4, Worker safety and review quality (7 issues)",
---
>       "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
161c161
<       "name": "Sample iteration 4: Platform, Orca and infrastructure",
---
>       "name": "Sample iteration 4: Foundations, engines and plumbing",
170c170
<       "name": "Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)",
---
>       "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
198c198
<       "name": "Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)",
---
>       "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
228c228
<       "name": "Sample iteration 4: Developer tooling, release and harness",
---
>       "name": "Sample iteration 4: Workshop tools, shipping and rigging",
237c237
<       "name": "Rhea: iteration 4, Developer tooling, release and harness (8 issues)",
---
>       "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
257c257
<       "name": "Ceri: iteration 4, Developer tooling, release and harness (2 issues)",
---
>       "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
271c271
<       "name": "Wren: iteration 4, Developer tooling, release and harness (11 issues)",
---
>       "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
294c294
<       "name": "Sample iteration 4: Company knowledge and reporting",
---
>       "name": "Sample iteration 4: Library shelves and summaries",
303c303
<       "name": "Rhea: iteration 4, Company knowledge and reporting (5 issues)",
---
>       "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
320c320
<       "name": "Ceri: iteration 4, Company knowledge and reporting (1 issues)",
---
>       "name": "Ceri: iteration 4, Library shelves and summaries (1 issues)",
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/complete.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/partial.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/skipped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/stopped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## FILE tests/skills/iteration_clickup/replay_kit.py
```
"""The offline replay of the C-1 verbs for the Iteration 4 shaped plan. Not a test module.

``Replay`` runs ``intake``, ``read``, ``derive``, ``texts`` (``--prepare``, a deterministic stand-in for the model that
fills the stub, ``--check``) and ``preview`` through ``verbs.VerbRunner`` on a made-up planning run, with the fake ClickUp
(only reads are served, and the runner asserts no write), a fake GitHub reader that answers per issue, and the planning
skill's ``worker`` verb as a fake driver script that answers ``ok``. Nothing here reads a real folder, a real GitHub
issue or a real ClickUp list.

``Profile`` holds the values a preview file fixes (list id, due date, priority, tags, Department ids, assignee ids). It is
read from a preview file (the scrubbed copy in ``fixtures/preview/`` or, in the opt-in case, the real one), turned into the
team file and the planning run that the replay uses, and compared with the replay's own ``preview.json`` by
``compare``. ``compare`` returns one boolean per field family and never a value, so the opt-in case can report only the
family that differs.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

from . import planrun
from .fake_clickup import FakeClickUp
from .journal_kit import install_clock
from .loader import FIXTURES, load_lib
from .runs import HANDOFF, THREE, WEB, entry_three, task_route, team_file
from .verbs import VerbRunner

api = load_lib("clickup_api")
inputs = load_lib("inputs")
state = load_lib("state")
texts = load_lib("texts")

PREVIEW_DIR = FIXTURES / "preview"
SCRUBBED_JSON = PREVIEW_DIR / "iteration4-preview-scrubbed.json"
SCRUBBED_MD = PREVIEW_DIR / "iteration4-preview-scrubbed.md"
TOKEN = "sentinel-made-up-token"
AGENT_DEFAULT = "iterplan-worker"
DRIVER_PATH = "fake-plan/scripts/driver.py"
LISTING = ("GET", "/team/{workspace_id}/task")
PRIORITY_WORDS = {"urgent": 1, "high": 2, "normal": 3, "low": 4}
DUE_SHAPE = "%Y-%m-%d %H:%M UTC"

# The planning skill's worker verb, as a fake: it records its argv and answers ok (a line the framework reads).
DRIVER = f"""
import json, os, sys
argv = sys.argv[1:]
mode = "cleanup" if "--cleanup" in argv else "end" if "--end-check" in argv else "prepare"
with open(os.environ["FAKE_DRIVER_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({{
        "mode": mode,
        "argv": argv,
        "token_in_env": {api.TOKEN_VARIABLE!r} in os.environ,
    }}) + "\\n")
print("ok")
"""


class Gh:
    """The fake runner of the GitHub reader: every issue is open and in the repository its path names, except the ones
    ``closed`` lists (a dict from ``owner/name#N`` to the state reason GitHub gives)."""

    def __init__(self, closed=None):
        self.closed = dict(closed or {})
        self.calls = []

    def __call__(self, argv, **kwargs):
        path = argv[2]
        self.calls.append(path)
        repo, number = path[len("repos/") :].split("/issues/")
        reason = self.closed.get(f"{repo}#{number}")
        body = {
            "state": "closed" if reason else "open",
            "state_reason": reason,
            "repository_url": f"https://api.github.com/repos/{repo}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))


class Runner:
    """Stands in for ``subprocess.run``: a ``uv run`` command runs the fake driver in this process; anything else is a
    GitHub read answered by ``gh``."""

    def __init__(self, gh):
        self.gh = gh
        self.calls = []

    def __call__(self, argv, **kwargs):
        if argv[:1] != ["uv"]:
            return self.gh(argv, **kwargs)
        self.calls.append((list(argv), kwargs))
        assert argv[:4] == ["uv", "run", "--no-project", "python"], argv
        saved_env, saved_argv = os.environ, sys.argv
        out, code = io.StringIO(), 0
        try:
            os.environ = dict(kwargs["env"])
            sys.argv = [argv[4], *argv[5:]]
            with contextlib.redirect_stdout(out):
                try:
                    runpy.run_path(argv[4], run_name="__main__")
                except SystemExit as stop:
                    code = stop.code or 0
        finally:
            os.environ, sys.argv = saved_env, saved_argv
        return subprocess.CompletedProcess(argv, code, out.getvalue(), "")


# ------------------------------------------------------------------------------------------ the profile
class Profile:
    """What a preview file fixes, and what the replay's team file and planning run take from it."""

    def __init__(self, preview):
        target, defaults = preview["target"], preview["defaults"]
        self.preview = preview
        self.workspace_id = target["workspace_id"]
        self.folder_id = target["folder_id"]
        self.list_id = target["list_id"]
        self.department = dict(defaults["department"])
        self.status = defaults["status"]
        first = preview["stories"][0]
        self.priority_word = first["priority"]
        self.due = first["due"]
        when = datetime.strptime(self.due, DUE_SHAPE).replace(tzinfo=timezone.utc)
        self.due_date = when.strftime("%Y-%m-%d")
        self.due_time = when.strftime("%H:%M")
        self.due_ms = int(when.timestamp() * 1000)
        story_tags, task_tags = first["tags"], first["subtasks"][0]["tags"]
        self.tags = {
            "common": [t for t in story_tags if t in task_tags],
            "feature": next(t for t in story_tags if t not in task_tags),
            "task": next(t for t in task_tags if t not in story_tags),
        }
        self.items = [
            item for story in preview["stories"] for item in (story, *story["subtasks"])
        ]

    def person_ids(self, plan):
        """Map each planning person id to the assignee id the preview gives that person's tasks (the plan's features in
        order, each with its tasks in order, and the preview's stories with their subtasks are the same sequence);
        None when two tasks of one person disagree."""
        found = {}
        flat = [t for story in self.preview["stories"] for t in story["subtasks"]]
        tasks = [
            t
            for feature in plan["features"]
            for t in plan["tasks"]
            if t["feature"] == feature["id"]
        ]
        for task, subtask in zip(tasks, flat, strict=True):
            uid = subtask["assignee_ids"][0]
            if found.setdefault(task["person"], uid) != uid:
                return None
        return found

    def team_change(self, plan):
        """A function that makes a team file out of the standard one: this list, Department, priority, tags, due time
        and these people."""
        ids = self.person_ids(plan)

        def change(team):
            team["workspace_id"] = str(self.workspace_id)
            team["folder_id"] = str(self.folder_id)
            team["list_id"] = str(self.list_id)
            team["department"] = self.department
            team["priority"] = PRIORITY_WORDS[self.priority_word]
            team["status_open"] = self.status
            team["tags"] = self.tags
            team["due_local_time"] = self.due_time
            for pid, uid in ids.items():
                team["people"][pid]["clickup_user_id"] = uid

        return change


def load_scrubbed():
    return json.loads(SCRUBBED_JSON.read_text(encoding="utf-8"))


def shaped_plan(dest, end=None):
    """The Iteration 4 shaped planning run; ``end`` (yyyy-mm-dd) changes the iteration's end date and its start (eleven
    days before), and the plan is approved again."""
    run = planrun.build_iteration4_shaped(dest)
    if end:
        start = (date.fromisoformat(end) - timedelta(days=11)).isoformat()
        planrun.edit_json(
            run, "facts.json", lambda d: d["iteration"].update(start=start, end=end)
        )
    return run


def renumber(plan_run, numbers):
    """Give plan stories other issue numbers: ``numbers`` maps the number a story has to the one it gets (the plan is
    approved again, because ``keys.tsv`` is part of the plan hash)."""
    path = plan_run / "keys.tsv"
    head, *rows = path.read_text(encoding="utf-8").splitlines()
    column = head.split("\t").index("number")
    out = [head]
    for row in rows:
        cells = row.split("\t")
        cells[column] = str(numbers.get(int(cells[column]), int(cells[column])))
        out.append("\t".join(cells))
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    planrun.write_approval(plan_run)


def compare(profile, replay_preview, desired):
    """One boolean per field family, the replay's 17 items against the preview file's. No value is returned.

    ``replay_preview`` is the replay's ``preview.json`` and ``desired`` its ``desired.json``.
    """
    rows, items = replay_preview["rows"], desired["items"]
    wanted = profile.items
    out = {"count": len(rows) == len(items) == len(wanted) == 17}
    if not out["count"]:
        return out
    pairs = list(zip(rows, items, wanted, strict=True))
    out["kind"] = all(
        r["kind"] == {"story": "feature", "subtask": "task"}[w["item_type"]]
        for r, _, w in pairs
    )
    out["list_id"] = str(replay_preview["list_id"]) == str(profile.list_id)
    out["due"] = all(
        str(r["body"]["due_date"]) == str(profile.due_ms) and w["due"] == profile.due
        for r, _, w in pairs
    )
    out["priority"] = all(
        r["body"]["priority"] == PRIORITY_WORDS[w["priority"]] for r, _, w in pairs
    )
    out["tags"] = all(list(r["body"]["tags"]) == list(w["tags"]) for r, _, w in pairs)
    dep = profile.department
    out["department"] = all(
        r["body"]["custom_fields"]
        == [{"id": dep["field_id"], "value": dep["option_id"]}]
        and d["fields"]["department"]["name"] == w["custom_fields"]["department"]
        for r, d, w in pairs
    )
    out["assignees"] = all(
        [str(x) for x in r["body"]["assignees"]] == [str(x) for x in w["assignee_ids"]]
        for r, _, w in pairs
    )
    out["status"] = all(r["body"]["status"] == profile.status for r, _, _ in pairs)
    out["issue_counts"] = all(
        len(r["issues"]) == len(w["github_issues"])
        for r, _, w in pairs
        if r["kind"] == "task"
    )
    return out


# ------------------------------------------------------------------------------------------- the replay
def good_routes(team, listed=None):
    writer = team["people"][team["writer"]]["clickup_user_id"]
    members = [{"user": {"id": p["clickup_user_id"]}} for p in team["people"].values()]
    return {
        ("GET", "/user"): {"user": {"id": writer}},
        ("GET", "/list/{list_id}"): {
            "id": team["list_id"],
            "name": "Example list",
            "folder": {"id": team["folder_id"]},
            "statuses": [
                {"status": w, "type": "custom"}
                for w in (team["status_open"], team["status_closed"])
            ],
        },
        ("GET", "/team"): {"teams": [{"id": team["workspace_id"], "members": members}]},
        LISTING: lambda request: {"tasks": list(listed or []), "last_page": True},
    }


def filler(item):
    """The deterministic text the stand-in worker writes for one item: what and why, then the acceptance line."""
    if item["kind"] == "feature":
        return (
            f"This feature groups the planned work on {item['feature']}. "
            "It matters because the team needs one place to see how that work is going.",
            "none",
        )
    return (
        f"This work covers the stories listed below for {item['feature']}. "
        "It keeps the plan for the iteration moving.",
        "- Every listed story is finished or has a note saying what is left",
    )


class Replay:
    """One run folder walked from ``intake`` to ``preview`` on the made-up world of this module."""

    def __init__(
        self,
        tmp_path,
        capsys,
        monkeypatch,
        *,
        plan_run=None,
        team=None,
        imports=(),
        receipts=(),
        gh=None,
        listed=(),
        previous=None,
        iteration_id=None,
    ):
        self.tmp_path = tmp_path
        install_clock(monkeypatch)
        monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)
        monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
        self.state_root = tmp_path / "state"
        self.state_root.mkdir()
        self.plan_run = plan_run or planrun.build_iteration4_shaped(
            tmp_path / "plan-run"
        )
        self.iteration_id = iteration_id or planrun.ITERATION["id"]
        self.team = team_file(self.state_root, imports)
        self.team["due_local_time"] = "10:00"
        self.team["planning_scripts"] = DRIVER_PATH
        if team:
            team(self.team)
        self.team_path = tmp_path / "team.json"
        self.team_path.write_text(json.dumps(self.team, indent=2), encoding="utf-8")
        found = [inputs.read_receipt(p, WEB) for p in receipts]
        self.fake = FakeClickUp(
            routes={**good_routes(self.team, listed), **task_route(found)}
        )
        self.gh = gh or Gh()
        self.runner = VerbRunner(tmp_path, capsys, fake=self.fake, gh=Runner(self.gh))
        self.previous = previous
        self.install_agent_and_driver()
        self.run_dir = None

    @classmethod
    def for_profile(cls, profile, tmp_path, capsys, monkeypatch, **more):
        """A replay whose planning run, team file and fake ClickUp take their values from a preview file's profile."""
        plan_run = shaped_plan(tmp_path / "plan-run", end=profile.due_date)
        plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
        return cls(
            tmp_path,
            capsys,
            monkeypatch,
            plan_run=plan_run,
            team=profile.team_change(plan),
            **more,
        )

    # ---- the world
    def install_agent_and_driver(self):
        agent = self.runner.project_root / ".claude" / "agents"
        agent.mkdir(parents=True)
        (agent / f"{self.team['text_worker']}.md").write_text("made up\n", "utf-8")
        driver = self.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        driver.mkdir(parents=True)
        (driver / "driver.py").write_text(DRIVER, encoding="utf-8")

    def verb(self, *argv):
        return self.runner.run(*argv, "--run", str(self.run_dir))

    # ---- the steps
    def intake(self):
        argv = [
            "intake",
            "--plan-run",
            str(self.plan_run),
            "--iteration",
            self.iteration_id,
            "--config",
            str(self.team_path),
        ]
        if self.previous:
            argv += ["--previous", str(self.previous)]
        done = self.runner.run(*argv)
        folders = sorted(self.state_root.glob("*/runs/*"))
        assert len(folders) == 1, "intake made no run folder, or more than one"
        self.run_dir = folders[0]
        return done

    def fill_stub(self):
        """Play the text worker: fill every marker of ``texts.md`` and write the guard log it would leave."""
        desired = self.desired()
        head, *parts = (self.run_dir / "texts.md").read_text("utf-8").split("\n## ")
        by_key = {json.dumps(i["key"]): i for i in desired["items"]}
        filled = []
        for part in parts:
            item = by_key[part.split("\n", 1)[0]]
            what_why, acceptance = filler(item)
            part = part.replace(texts.MARK_WHAT_WHY, what_why, 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, acceptance, 1))
        (self.run_dir / "texts.md").write_text("\n## ".join([head, *filled]), "utf-8")
        guard = self.run_dir / "guard"
        guard.mkdir(exist_ok=True)
        (guard / "clickup-text-1.log").write_text("allowed Edit of texts.md\n", "utf-8")

    def go(self):
        """Run every verb up to ``preview``; each must end well. Returns the ``preview`` result."""
        assert self.intake().code == 0, "intake did not end well"
        assert self.verb("read").code == 0, "read did not end well"
        assert self.verb("derive").code == 0, "derive did not end well"
        assert self.verb("texts", "--prepare").code == 0, "texts --prepare failed"
        self.fill_stub()
        done = self.verb("texts", "--check")
        assert done.code == 0 and "result=pass" in done.line, "texts --check failed"
        done = self.verb("preview")
        assert done.code == 0, "preview did not end well"
        return done

    def finish(self):
        return self.verb("finish")

    # ---- the files
    def load(self, name):
        return json.loads((self.run_dir / name).read_text(encoding="utf-8"))

    def desired(self):
        return self.load("desired.json")

    def preview_json(self):
        return self.load("preview.json")

    def requests(self):
        return [(r["method"], r["path"]) for r in self.fake.requests]


__all__ = [
    "HANDOFF",
    "SCRUBBED_MD",
    "THREE",
    "Gh",
    "Profile",
    "Replay",
    "Runner",
    "compare",
    "entry_three",
    "load_scrubbed",
    "renumber",
    "shaped_plan",
]
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
38,39c38,39
< FEATURE_NAME = "Sample iteration 4: Coordinators and watchers"
< TASK_NAME = "Rhea: iteration 4, Coordinators and watchers (16 issues)"
---
> FEATURE_NAME = "Sample iteration 4: Lanterns and harbors"
> TASK_NAME = "Rhea: iteration 4, Lanterns and harbors (16 issues)"
284c284
<         "- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1"
---
>         "- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1"
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_finish.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
24c24
< HEAD = "Sample iteration 9: Coordinators and watchers"
---
> HEAD = "Sample iteration 9: Lanterns and harbors"
64c64
<         "feature": "Coordinators and watchers",
---
>         "feature": "Lanterns and harbors",
73c73
<     "feature": "Coordinators and watchers",
---
>     "feature": "Lanterns and harbors",
103c103
<     "FEATURE": "Coordinators and watchers",
---
>     "FEATURE": "Lanterns and harbors",
325,328c325,326
<     assert run("one")["name"] == "Ada: iteration 9, Coordinators and watchers (1 issue)"
<     assert (
<         run("many")["name"] == "Ben: iteration 9, Coordinators and watchers (4 issues)"
<     )
---
>     assert run("one")["name"] == "Ada: iteration 9, Lanterns and harbors (1 issue)"
>     assert run("many")["name"] == "Ben: iteration 9, Lanterns and harbors (4 issues)"
391c389
<     ].endswith("iteration 9: Coordinators and watchers")
---
>     ].endswith("iteration 9: Lanterns and harbors")
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## FILE tests/skills/iteration_clickup/test_preview_iteration4.py
```
"""The C-1 replay on the Iteration 4 shaped plan (design sections 16 and 18, C-1 acceptance 1, 4 and 5).

``replay_kit.Replay`` runs ``intake``, ``read``, ``derive``, ``texts`` and ``preview`` through ``main`` on the made-up
Iteration 4 shaped planning run (5 feature items, 12 task items, 129 stories, 3 people) with no receipt imported, on the
fake ClickUp (reads only) and a fake GitHub reader. The text worker is a helper that fills the stub the same way every
time; the planning skill's ``worker`` verb is a fake that answers ``ok``. The replay's ``preview.json`` is compared with
the scrubbed copy of the hand-made Iteration 4 preview (``fixtures/preview/``): list id, due date, priority, tags,
Department ids and assignee ids, and the issue set of each task with the scrubbed receipt. Each name and description is
compared byte for byte with a golden file. The opt-in case at the end runs the same comparison against the real preview
file and prints no value from it, only the name of a field family that differs. Every id, name and url here is made up.
"""

import json
import os
import re
from pathlib import Path

import pytest

from .idrules import problems, string_problems
from .loader import load_lib
from .replay_kit import (
    PREVIEW_DIR,
    SCRUBBED_MD,
    Profile,
    Replay,
    compare,
    load_scrubbed,
)
from .runs import FOUR, entry_four

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")

REAL_DIR_VARIABLE = "ITERCLICK_REAL_ITERATION4_DIR"
GOLDEN = PREVIEW_DIR / "iteration4-items-golden.json"
TEMPLATES = state.SKILL_BASE / "templates" / "build"
FAMILIES = (
    "count",
    "kind",
    "list_id",
    "due",
    "priority",
    "tags",
    "department",
    "assignees",
    "status",
    "issue_counts",
)
# The two header lines of DESIGN section 15 (status, priority, tags, Department and due on one line of the item). The
# hand-made preview prints those values once, on the "List:" line at its top, so these two lines have no counterpart.
HEADER_LINES = (
    "No assignee; time is logged on the person tasks below.",
    "Assignee: {{PERSON}}.",
)
MARKER = re.compile(r"\{\{[A-Z_]+\}\}")
OK_LINE = re.compile(r"ITERCLICK preview ok items=(\d+) creates=(\d+) unchanged=(\d+) ")


@pytest.fixture(scope="module")
def scrubbed():
    return load_scrubbed()


@pytest.fixture(scope="module")
def profile(scrubbed):
    return Profile(scrubbed)


@pytest.fixture
def replay(tmp_path, capsys, monkeypatch, profile):
    made = Replay.for_profile(profile, tmp_path, capsys, monkeypatch)
    made.done = made.go()
    return made


def without_due(value):
    """A copy of a preview value with every ``due`` key taken out (a date holds a four-digit year)."""
    if isinstance(value, dict):
        return {k: without_due(v) for k, v in value.items() if k != "due"}
    if isinstance(value, list):
        return [without_due(v) for v in value]
    return value


def md_lines():
    return SCRUBBED_MD.read_text(encoding="utf-8").splitlines()


def missing_fixed_lines(template, lines):
    """The lines of an item template that the scrubbed preview does not hold word for word.

    A line with no marker must be a line of the preview. A line with markers must match one with each marker taken for
    any text (the heading of an item is ``##`` or ``###`` in the hand-made preview). A line that is only a marker has
    no fixed words, and the two header lines of section 15 are named above.
    """
    missing = []
    for number, line in enumerate(template.splitlines()):
        if not line.strip() or MARKER.fullmatch(line) or line.startswith(HEADER_LINES):
            continue
        body = line[4:] if number == 0 and line.startswith("### ") else line
        pieces = [re.escape(p) for p in MARKER.split(body)]
        lead = "#{2,3} " if number == 0 else ""
        wanted = re.compile(f"^{lead}{'.+'.join(pieces)}$")
        if not any(wanted.match(x) for x in lines):
            missing.append(line)
    return missing


# ---------------------------------------------------------------------------------- the scrubbed files
def test_the_scrubbed_preview_files_hold_no_real_id_and_the_golden_none_at_all(
    scrubbed,
):
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    # dates hold a four-digit year, so those files are scanned in the non-strict mode and a copy without the dates strict
    assert problems(scrubbed, strict=False) == []
    assert problems(without_due(scrubbed)) == []
    assert string_problems(text, strict=False) == []
    assert string_problems(text.replace("2027-01-15 10:00 UTC", "")) == []
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    assert problems(golden) == []


def test_the_scrubbed_preview_has_five_feature_items_and_twelve_task_items(
    scrubbed, profile
):
    assert scrubbed["mode"] == "preview" and scrubbed["approved_for_push"] is False
    assert [len(s["subtasks"]) for s in scrubbed["stories"]] == [3, 2, 2, 3, 2]
    assert len(profile.items) == 17
    heads = [x for x in md_lines() if x.startswith(("## ", "### "))]
    assert heads == [
        ("## " if i["item_type"] == "story" else "### ") + i["name"]
        for i in profile.items
    ]
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    assert all(i["description"] in text for i in profile.items)
    assert "Department AI" in text and f"due {profile.due}" in text


# ---------------------------------------------------------------------------------- the replay
def test_the_replay_gives_17_items_equal_to_the_scrubbed_preview_in_the_six_field_families(
    replay, profile
):
    assert OK_LINE.match(replay.done.line).groups() == ("17", "17", "0")
    found = compare(profile, replay.preview_json(), replay.desired())
    assert sorted(found) == sorted(FAMILIES)
    assert found == dict.fromkeys(FAMILIES, True)
    kinds = [r["kind"] for r in replay.preview_json()["rows"]]
    assert (kinds.count("feature"), kinds.count("task")) == (5, 12)


def test_the_comparison_fails_on_a_family_that_differs_and_names_only_that_family(
    replay, profile, scrubbed
):
    other = json.loads(json.dumps(scrubbed))
    other["stories"][1]["subtasks"][0]["assignee_ids"] = [9000299]
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["assignees"]
    other = json.loads(json.dumps(scrubbed))
    other["target"]["list_id"] = "9000104"
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["list_id"]
    other = json.loads(json.dumps(scrubbed))
    other["stories"][2]["tags"] = ["internal"]
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["tags"]


def test_the_replay_sends_get_requests_only(replay):
    methods = {m for m, _ in replay.requests()}
    assert methods == {"GET"}
    assert replay.fake.writes() == []


def test_every_item_name_is_the_name_the_scrubbed_preview_gives(replay, profile):
    names = [r["body"]["name"] for r in replay.preview_json()["rows"]]
    assert names == [i["name"] for i in profile.items]


def test_the_issue_set_of_each_task_equals_the_scrubbed_receipt_and_the_scrubbed_preview(
    replay, profile
):
    receipt = inputs.read_receipt(FOUR, "sample-org/web")
    # a task is found by its issue set (the hand-made receipt spells one name "(1 issues)", the template "(1 issue)")
    by_set = {
        frozenset(i["ref"] for i in e["issues"]): e
        for e in receipt["entries"]
        if e["type"] == "subtask"
    }
    assert len(by_set) == 12
    assert [e["type"] for e in receipt["entries"]].count("story") == 5
    rows = replay.preview_json()["rows"]
    tasks = [
        (r, w) for r, w in zip(rows, profile.items, strict=True) if r["kind"] == "task"
    ]
    assert len(tasks) == 12
    for row, wanted in tasks:
        assert len(set(row["issues"])) == len(row["issues"])
        assert frozenset(row["issues"]) in by_set
        assert sorted(row["issues"]) == sorted(wanted["github_issues"])
    assert {frozenset(r["issues"]) for r, _ in tasks} == set(by_set)
    every = [i for r, _ in tasks for i in r["issues"]]
    assert len(every) == len(set(every)) == 129
    parents = {e["clickup_id"]: e for e in receipt["entries"]}
    for row, _ in tasks:
        entry = by_set[frozenset(row["issues"])]
        assert parents[entry["parent"]]["type"] == "story"


# ---------------------------------------------------------------------------------- templates
def test_each_name_and_description_equals_its_golden_bytes(replay):
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    rows = replay.preview_json()["rows"]
    assert len(golden) == len(rows) == 17
    for row, gold in zip(rows, golden, strict=True):
        assert row["item_key"] == gold["key"]
        assert row["body"]["name"].encode("utf-8") == gold["name"].encode("utf-8")
        assert row["body"]["markdown_description"].encode("utf-8") == gold[
            "markdown_description"
        ].encode("utf-8")


def test_a_changed_byte_in_a_description_is_not_the_golden(replay):
    gold = json.loads(GOLDEN.read_text(encoding="utf-8"))[1]["markdown_description"]
    row = replay.preview_json()["rows"][1]["body"]["markdown_description"]
    assert row == gold
    assert row.replace("GitHub issues (16):", "GitHub issues (17):") != gold
    assert row.rstrip("\n") + "\n" != gold


def test_each_item_holds_its_recovery_line_where_the_template_puts_it(replay, profile):
    team = replay.team["team_slug"]
    key = replay.load("facts.json")["iteration"]["key"]
    for row in replay.preview_json()["rows"]:
        kind, *rest = row["item_key"]
        line = journal.recovery_line(
            team, key, kind, rest[0], rest[1] if kind == "task" else None
        )
        assert row["recovery_line"] == line
        paragraphs = row["body"]["markdown_description"].split("\n\n")
        # a task: the paragraph before the time line; a feature: the last paragraph
        place = -2 if kind == "task" else -1
        assert paragraphs[place] == line
        assert sum(p == line for p in paragraphs) == 1
        if kind == "task":
            assert paragraphs[-1] == "- Time for this work is logged on this task"


def test_every_fixed_line_of_the_two_templates_is_a_line_of_the_scrubbed_preview():
    lines = md_lines()
    for name in ("item-parent.md", "item-subtask.md"):
        template = (TEMPLATES / name).read_text(encoding="utf-8")
        assert missing_fixed_lines(template, lines) == []
    # the lines that are not checked are the two header lines and the marker-only lines, and the checked set is not empty
    checked = [
        x
        for name in ("item-parent.md", "item-subtask.md")
        for x in (TEMPLATES / name).read_text(encoding="utf-8").splitlines()
        if x.strip() and not MARKER.fullmatch(x) and not x.startswith(HEADER_LINES)
    ]
    assert len(checked) == 11


def test_a_template_with_one_more_fixed_line_or_one_changed_word_fails_the_check():
    lines = md_lines()
    template = (TEMPLATES / "item-subtask.md").read_text(encoding="utf-8")
    assert missing_fixed_lines(template, lines) == []
    extra = template.replace(
        "\n\nAcceptance criteria:", "\n\nOne more fixed line.\n\nAcceptance criteria:"
    )
    assert missing_fixed_lines(extra, lines) == ["One more fixed line."]
    changed = template.replace("All instructions,", "All the instructions,")
    assert len(missing_fixed_lines(changed, lines)) == 1
    heading = template.replace("### {{PERSON}}:", "### {{PERSON}} -")
    assert missing_fixed_lines(heading, lines)


def test_the_header_values_of_every_item_are_the_ones_on_the_list_line_of_the_scrubbed_preview(
    replay, profile
):
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    line = next(x for x in text.splitlines() if x.startswith("List:"))
    tags = " and ".join(profile.tags["common"])
    assert (
        f"Status {profile.status}, priority {profile.priority_word}, tags {tags}"
        in line
    )
    assert f"Department {profile.department['name']}, due {profile.due}" in line
    # the replay's header line of each item says the same in the words of section 15
    desc = replay.preview_json()["rows"][0]["body"]
    assert desc["status"] == profile.status and desc["priority"] == 2
    preview_md = (replay.run_dir / "preview.md").read_text(encoding="utf-8")
    assert (
        f"Department {profile.department['name']}, due 15 January 2027 at 10:00 UTC"
        in preview_md
    )


def test_the_issue_lines_of_every_task_are_lines_of_the_scrubbed_preview(replay):
    lines = set(md_lines())
    seen = 0
    for row in replay.preview_json()["rows"]:
        if row["kind"] != "task":
            continue
        for line in row["body"]["markdown_description"].splitlines():
            if line.startswith("- web #"):
                assert line in lines
                seen += 1
    assert seen == 129


# ---------------------------------------------------------------------------------- the second case
def test_with_the_iteration_4_receipt_imported_as_the_runs_own_iteration_nothing_is_created(
    tmp_path, capsys, monkeypatch, profile
):
    made = Replay.for_profile(
        profile,
        tmp_path,
        capsys,
        monkeypatch,
        imports=[entry_four()],
        receipts=[FOUR],
    )
    done = made.go()
    assert OK_LINE.match(done.line).groups() == ("17", "0", "17")
    out = made.preview_json()
    assert out["rows"] == [] and len(out["unchanged"]) == 17
    assert {m for m, _ in made.requests()} == {"GET"}
    assert made.fake.writes() == []
    # every item is mapped to the id its receipt names, as an imported item
    mapping = json.loads(
        (made.state_root / "sample-iteration-4" / "mapping.json").read_text("utf-8")
    )
    assert len(mapping["items"]) == 17


# ---------------------------------------------------------------------------------- the opt-in case
def layout(value):
    """The key names, list lengths and value types of a JSON value, and none of its values."""
    if isinstance(value, dict):
        return {k: layout(v) for k, v in value.items()}
    if isinstance(value, list):
        return [layout(v) for v in value]
    return type(value).__name__


@pytest.mark.skipif(
    not os.environ.get(REAL_DIR_VARIABLE),
    reason=(
        f"{REAL_DIR_VARIABLE} is not set: the opt-in case compares the replay with the real Iteration 4 "
        "preview file (DV-D4), which only the builder holds; the ordinary suite skips it"
    ),
)
def test_opt_in_the_replay_equals_the_real_preview_file_in_the_six_field_families(
    tmp_path, capsys, monkeypatch, scrubbed
):
    """Compares with the real file by booleans only: no value of the file is in an assertion message or a report."""
    found = sorted(
        Path(os.environ[REAL_DIR_VARIABLE]).glob("*-iteration-4-*-preview.json")
    )
    single = len(found) == 1
    assert single, (
        "the folder holds no single Iteration 4 preview file (*-iteration-4-*-preview.json)"
    )
    real = json.loads(found[0].read_text(encoding="utf-8"))
    same_layout = layout(real) == layout(scrubbed)
    assert same_layout, (
        "the real preview file has another layout than the scrubbed copy"
    )
    profile = Profile(real)
    made = Replay.for_profile(profile, tmp_path, capsys, monkeypatch)
    made.go()
    families = compare(profile, made.preview_json(), made.desired())
    differ = sorted(k for k, ok in families.items() if not ok)
    assert not differ, "the replay differs from the real preview file in: " + ", ".join(
        differ
    )
    assert sorted(families) == sorted(FAMILIES)
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## FILE tests/skills/iteration_clickup/test_real_planning_run.py
```
"""The C-1 verbs on a planning run folder made by the real planning skill (design section 18, C-1 acceptance 5; B8).

``planrun.build_real_i1_run`` replays the planning skill's first increment offline in a child process and records the plan
approval with that skill's own ``ruling approve`` verb. This file runs ``intake``, ``read``, ``derive``, ``texts`` (the
stand-in worker of ``replay_kit``, with the fake planning driver answering ``ok``), ``preview`` and ``finish`` on a copy
of that folder, on the fake ClickUp and a fake GitHub reader, and asserts a pass: Task 7 recorded that the real folder
passes the intake test, so a refusal here would be a change of the planning skill that this skill must follow.

The replay takes about fifteen seconds, so the folder is made once for the module. When it cannot be made offline the
module skips with the exact reason (``RealRunUnavailable``), as ``test_inputs_contract.py`` does. Every id, name and url
is made up (the planning skill's replay data is invented).
"""

import hashlib
import json
import shutil
import sys

import pytest
import yaml

from . import planrun
from .loader import load_lib
from .replay_kit import Replay

inputs = load_lib("inputs")


@pytest.fixture(scope="module")
def real_run(tmp_path_factory):
    base = tmp_path_factory.mktemp("real-i1")
    try:
        return planrun.build_real_i1_run(base)
    except planrun.RealRunUnavailable as exc:
        pytest.skip(str(exc))


def iteration_id(run):
    return json.loads((run / "facts.json").read_text(encoding="utf-8"))["iteration"][
        "id"
    ]


def copy_of(run, tmp_path):
    """A copy of the folder under the same name (the approval line holds the run's folder name)."""
    target = tmp_path / "copy" / run.name
    shutil.copytree(run, target)
    return target


def hashes(root):
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


def lib_modules():
    return {
        name: id(module)
        for name, module in sys.modules.items()
        if name == "lib" or name.startswith("lib.")
    }


def test_the_real_folder_passes_the_intake_test_because_it_carries_the_plan_approval(
    real_run, tmp_path
):
    iid = iteration_id(real_run)
    assert inputs.intake_test(real_run, iid) is None
    rows = (real_run / "approvals.tsv").read_text(encoding="utf-8").splitlines()
    head, *data = [r.split("\t") for r in rows]
    line = data[-1][head.index("line")]
    assert line == f"approved ap-{real_run.name}-plan-{inputs.plan_hash(real_run)[:12]}"
    assert (
        data[-1][head.index("approver")] and data[-1][head.index("channel")] == "chat"
    )
    # the paired negatives: no approval row, and another iteration id
    bare = copy_of(real_run, tmp_path)
    (bare / "approvals.tsv").write_text(rows[0] + "\n", encoding="utf-8")
    assert inputs.intake_test(bare, iid) == inputs.COND_APPROVED
    assert inputs.intake_test(real_run, iid + "-other") == inputs.COND_ITERATION


def test_intake_read_derive_texts_preview_and_finish_pass_on_the_real_folder(
    real_run, tmp_path, capsys, monkeypatch
):
    run = copy_of(real_run, tmp_path)
    iid = iteration_id(run)
    plan = inputs.plan_projection(run, iid)
    wanted = len(plan["tasks"]) + len(plan["features"])
    assert (len(plan["features"]), len(plan["tasks"])) == (5, 12)
    before, modules = hashes(run), lib_modules()
    work = tmp_path / "work"
    work.mkdir()
    replay = Replay(work, capsys, monkeypatch, plan_run=run, iteration_id=iid)

    intake = replay.intake()
    assert intake.code == 0 and intake.line.startswith("ITERCLICK intake ok run=")
    assert replay.verb("read").code == 0
    derive = replay.verb("derive")
    assert derive.code == 0 and "features=5 tasks=12 issues=129" in derive.line
    assert replay.verb("texts", "--prepare").code == 0
    replay.fill_stub()
    checked = replay.verb("texts", "--check")
    assert checked.code == 0 and checked.line.endswith(f"result=pass items={wanted}")
    preview = replay.verb("preview")
    assert preview.code == 0 and f"items={wanted} creates={wanted}" in preview.line
    assert len(replay.desired()["items"]) == wanted

    done = replay.finish()
    assert done.code == 5 and done.line.startswith("ITERCLICK finish wait ")
    block = done.block
    assert block["outcome"] == "awaiting-approval" and block["step"] == "S9"
    assert sum(block["counts"][k] for k in ("create", "unchanged")) == wanted
    assert block["counts"]["create"] == wanted

    # the contract file is the one thing written in the planning run folder
    contract = run / "clickup" / "return-contract.yaml"
    assert contract.is_file()
    written = yaml.safe_load(contract.read_text(encoding="utf-8"))
    assert written["iteration_clickup_return"] == block
    assert written["worker_status"] == "partial"
    after = hashes(run)
    assert set(after) - set(before) == {"clickup/return-contract.yaml"}
    assert {k: after[k] for k in before} == before
    # reads only, and the planning skill's package `lib` is the one it was
    assert {m for m, _ in replay.requests()} == {"GET"}
    assert replay.fake.writes() == []
    assert lib_modules() == modules
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
689c689
<         marker = f"IronbellyOrg done.\nSync record: {KEY} {kind} task0004"
---
>         marker = f"Sample-org done.\nSync record: {KEY} {kind} task0004"
## FILE tests/skills/iteration_clickup/test_rollover_worked_example.py
```
"""The Iteration 3 items against the Iteration 4 plan (design section 8 "Worked example", C-1 acceptance 2).

The scrubbed Iteration 3 receipt (``fixtures/receipts/iteration3-shape.json``: one parent item, a person item of twelve
stories and a person item of two, all with bare issue numbers) is imported through a ``receipt_imports`` entry with a
``default_repo``, and the verbs run on the Iteration 4 shaped plan, the Iteration 3 handoff folder as the previous
handoff and a fake GitHub reader that gives each issue its state.

The made-up plan has the same shape as the published one (5 features, 12 tasks, 129 stories), but its story numbers are
1 to 129, so ``renumber`` gives eight of its stories the numbers of the receipt's stories. The twelve stories of the
larger item then end like the twelve of the design's table, with these made-up states (the design's counts, not its
numbers): four closed as completed (one of them in the new plan), one closed as not planned, seven open in the new
plan under other people on three tasks. The smaller item's two stories are closed as completed. Nothing here is a
real issue, person or task id.
"""

import json
import re
from collections import Counter

import pytest

from . import planrun
from .loader import load_lib
from .replay_kit import HANDOFF, THREE, Gh, Replay, entry_three, renumber, shaped_plan
from .runs import EARLIER_KEY, OWN_KEY

inputs = load_lib("inputs")
rollover = load_lib("rollover")

WEB = "sample-org/web"
PARENT, BIG, SMALL = "task0301", "task0302", "task0303"
# old issue number -> (outcome, rule that fired) for the twelve stories of the big item and the two of the small one
RR = ("rolled-over-reassigned", 10)
DONE = ("done", 6)
OUTCOMES = {
    301: RR,
    302: DONE,
    303: RR,
    304: RR,
    305: RR,
    306: RR,
    307: RR,
    308: DONE,
    309: ("cancelled", 7),
    310: DONE,
    311: DONE,
    552: RR,
    321: DONE,
    322: DONE,
}
# the plan story each old number takes (task id, index in the task's story list); the others are absent from the plan
IN_PLAN = {
    301: ("worker-safety-ceri", 0),
    305: ("worker-safety-ceri", 1),
    552: ("worker-safety-ceri", 2),
    302: ("worker-safety-wren", 0),
    303: ("worker-safety-wren", 1),
    304: ("worker-safety-wren", 2),
    306: ("tooling-wren", 0),
    307: ("tooling-wren", 1),
}
CLOSED = {f"{WEB}#{n}": "completed" for n in (302, 308, 310, 311, 321, 322)}
CLOSED[f"{WEB}#309"] = "not_planned"
# the three new tasks the old items' open stories go to, as the link token the push makes real
LINKS = {
    ("worker-safety", "ceri"): '<link of ["task", "worker-safety", "ceri"]>',
    ("worker-safety", "wren"): '<link of ["task", "worker-safety", "wren"]>',
    ("tooling", "wren"): '<link of ["task", "tooling", "wren"]>',
}
PERSON_OF = {"ceri": "Ceri", "wren": "Wren"}
LINE = re.compile(
    r"^sample-org/web #(\d+): (done \(closed on GitHub\)|cancelled \(closed on GitHub as not planned\)"
    r"|continues in Iteration 4 with (\w+) on (<link of \[.*\]>))\.$"
)


def number_of(ref):
    return int(ref.rsplit("#", 1)[1])


def build(tmp_path, capsys, monkeypatch, entry=None, closed=None):
    """The replay of the Iteration 4 shaped plan against the Iteration 3 receipt as the previous iteration."""
    plan_run = shaped_plan(tmp_path / "plan-run")
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    tasks = {t["id"]: t["stories"] for t in plan["tasks"]}
    renumber(
        plan_run,
        {number_of(tasks[t][i]): n for n, (t, i) in IN_PLAN.items()},
    )
    return Replay(
        tmp_path,
        capsys,
        monkeypatch,
        plan_run=plan_run,
        imports=[entry or entry_three()],
        receipts=[THREE],
        gh=Gh(closed=CLOSED if closed is None else closed),
        previous=HANDOFF / "iteration-3",
    )


@pytest.fixture
def world(tmp_path, capsys, monkeypatch):
    made = build(tmp_path, capsys, monkeypatch)
    made.done = made.go()
    made.rollover = made.load("rollover.json")
    made.changes = made.load("changes.json")
    made.by_number = {
        s["number"]: s
        for s in made.rollover["stories"]
        if s["repository"] == WEB and s["old_item"]
    }
    return made


# ------------------------------------------------------------------------------ the old items
def test_the_receipt_gives_one_parent_item_and_two_person_items_with_the_default_repository(
    world,
):
    mapping = json.loads(
        (world.state_root / EARLIER_KEY / "mapping.json").read_text(encoding="utf-8")
    )
    items = {i["clickup_id"]: i for i in mapping["items"]}
    assert {k: i["kind"] for k, i in items.items()} == {
        PARENT: "legacy-parent",
        BIG: "legacy-task",
        SMALL: "legacy-task",
    }
    assert (len(items[BIG]["issues"]), len(items[SMALL]["issues"])) == (12, 2)
    assert items[PARENT]["issues"] == []
    assert {i["parent_clickup_id"] for i in (items[BIG], items[SMALL])} == {PARENT}
    # a bare number took the default repository and says so
    for item in (items[BIG], items[SMALL]):
        assert set(item["repo_sources"].values()) == {"default-repo"}
        assert all(ref.startswith(f"{WEB}#") for ref in item["issues"])
    index = [
        json.loads(x)
        for x in (world.state_root / "iterations.jsonl").read_text("utf-8").splitlines()
    ]
    assert [(x["ev"], x["key"]) for x in index] == [
        ("new", OWN_KEY),
        ("imported", EARLIER_KEY),
    ]
    assert world.run_dir.parent.parent.name == OWN_KEY


def test_the_replay_reads_only_and_ends_at_a_preview_with_three_closing_rows(world):
    assert {m for m, _ in world.requests()} == {"GET"}
    assert world.fake.writes() == []
    assert "creates=17 unchanged=0 updates=0 changes=3" in world.done.line
    assert [r["task_id"] for r in world.changes["rows"]] == [BIG, SMALL, PARENT]
    assert {r["kind"] for r in world.changes["rows"]} == {"close"}


# ------------------------------------------------------------------------------ the story rows
def test_each_story_of_the_two_person_items_has_its_outcome_and_the_rule_that_fired(
    world,
):
    assert len(world.by_number) == 14
    for number, (word, rule) in OUTCOMES.items():
        story = world.by_number[number]
        assert (story["word"], story["rule"]) == (word, rule), number
        assert story["unresolved"] is False
        assert story["old_item"] == (SMALL if number in (321, 322) else BIG)
    big = Counter(s["word"] for n, s in world.by_number.items() if s["old_item"] == BIG)
    assert big == {"done": 4, "cancelled": 1, "rolled-over-reassigned": 7}
    small = Counter(
        s["word"] for n, s in world.by_number.items() if s["old_item"] == SMALL
    )
    assert small == {"done": 2}


def test_every_story_row_names_the_rule_that_fired_in_the_data_and_in_the_text(world):
    text = (world.run_dir / "rollover.md").read_text(encoding="utf-8")
    for story in world.rollover["stories"]:
        assert isinstance(story["rule"], int) and 1 <= story["rule"] <= 12
        assert story["word"]
    lines = [x for x in text.splitlines() if x.startswith("- ") and "(rule " in x]
    assert len(lines) == len(world.rollover["stories"]) == 142
    # one line for each story, in the order of the rows, each naming its own rule
    for story, line in zip(world.rollover["stories"], lines, strict=True):
        name = (
            story["ref"].replace("#", " #")
            if story["ref"]
            else f"Issue number {story['number']}"
        )
        assert line.startswith(f"- {name}"), name
        assert f"{story['word']} (rule {story['rule']}:" in line


def test_a_story_that_the_plan_holds_and_github_shows_closed_is_done_and_named_as_a_finding(
    world,
):
    assert world.rollover["closed_planned"] == [
        {"story": f"{WEB}#302", "task": "worker-safety-wren"}
    ]
    assert world.by_number[302]["new_task"] == "worker-safety-wren"
    assert world.by_number[302]["link"] is None
    preview = (world.run_dir / "preview.md").read_text(encoding="utf-8")
    assert "already closed on GitHub" in preview
    # the finding stays outside the item's entry: the entry's bytes are the template's
    task = next(
        r
        for r in world.load("preview.json")["rows"]
        if r["item_key"] == ["task", "worker-safety", "wren"]
    )
    assert "already closed" not in task["body"]["markdown_description"]


def test_a_bare_number_in_two_repositories_is_matched_to_the_default_repository_only(
    world,
):
    rows = [s for s in world.rollover["stories"] if s["number"] == 552]
    assert {s["repository"] for s in rows} == {WEB, "sample-org/tools"}
    here = next(s for s in rows if s["repository"] == WEB)
    other = next(s for s in rows if s["repository"] == "sample-org/tools")
    assert (here["old_item"], here["word"], here["new_task"]) == (
        BIG,
        "rolled-over-reassigned",
        "worker-safety-ceri",
    )
    assert (other["old_item"], other["new_task"], other["word"]) == (
        None,
        None,
        "dropped",
    )
    big = next(i for i in world.rollover["items"] if i["clickup_id"] == BIG)
    assert f"{WEB}#552" in big["stories"]
    assert "sample-org/tools#552" not in big["stories"]
    # the previous handoff holds both files and its own record says which repository took the default
    previous = world.load("inputs/previous-projection.json")
    files = {s["file"]: s for s in previous["stories"]}
    assert files["552.md"]["repo_source"] == "default-repo"
    assert files["552.md"]["ref"] == f"{WEB}#552"
    assert files["tools-552.md"]["ref"] == "sample-org/tools#552"


def test_without_a_default_repository_no_bare_number_is_matched_and_nothing_closes(
    tmp_path, capsys, monkeypatch
):
    entry = {k: v for k, v in entry_three().items() if k != "default_repo"}
    made = build(tmp_path, capsys, monkeypatch, entry=entry)
    assert made.intake().code == 0
    assert made.verb("read").code == 0
    assert made.verb("derive").code == 0
    items = made.load("rollover.json")["items"]
    assert {i["action"] for i in items} == {"leave"}
    assert all(i["stories"] == [] for i in items)
    assert not any(
        s["old_item"]
        for s in made.load("rollover.json")["stories"]
        if s["number"] == 552
    )


# ------------------------------------------------------------------------------ the three closing rows
def comment_lines(world, task_id):
    row = next(r for r in world.changes["rows"] if r["task_id"] == task_id)
    lines = row["comment"]["text"].split("\n")
    marker = f"Sync record: {OWN_KEY} close {task_id}"
    assert lines[-2:] == ["Time logged on this task stays here.", marker]
    assert row["comment"]["marker"] == marker
    return row, lines


def test_the_big_item_closes_with_four_done_one_cancelled_and_seven_continues_lines(
    world,
):
    row, lines = comment_lines(world, BIG)
    stories = lines[:-2]
    assert len(stories) == 12
    kinds = Counter()
    for line in stories:
        found = LINE.match(line)
        assert found, "a comment line has another shape than the design's"
        number, what, person, link = found.groups()
        kinds[what.split(" ")[0]] += 1
        if person:
            feature, owner = IN_PLAN[int(number)][0].rsplit("-", 1)
            assert (person, link) == (PERSON_OF[owner], LINKS[(feature, owner)])
    assert kinds == {"done": 4, "cancelled": 1, "continues": 7}
    assert row["new"] == {"status": "Closed"}
    assert row["iteration_key"] == EARLIER_KEY
    # the lines name three new tasks in all: two of one feature (one for each person) and one of another
    named = {m for line in stories for m in LINKS.values() if m in line}
    assert named == set(LINKS.values())


def test_the_big_items_open_stories_go_to_two_people_so_no_reassign_is_offered(
    world, monkeypatch
):
    big = next(i for i in world.rollover["items"] if i["clickup_id"] == BIG)
    assert big["action"] == "close" and big["reassign"] is None
    assert "reassign" not in {r["kind"] for r in world.changes["rows"]}
    people = {
        s["plan_person"]
        for s in world.rollover["stories"]
        if s["old_item"] == BIG and s["word"] == "rolled-over-reassigned"
    }
    assert people == {"ceri", "wren"}
    # the same review, asked again with a reassign ruling and the write allowed, still refuses it
    seen = {}
    original = rollover.review

    def spy(*args, **kwargs):
        seen["args"] = args
        return original(*args, **kwargs)

    monkeypatch.setattr(rollover, "review", spy)
    assert world.verb("derive").code == 0
    previous, plan, github, clickup, _, vocabulary = seen["args"]
    ruling = [{"kind": "reassign", "key": BIG, "n": 1}]
    again = original(
        previous, plan, github, clickup, ruling, vocabulary, reassign_allowed=True
    )
    row = next(i for i in again["items"] if i["clickup_id"] == BIG)
    assert row["action"] == "leave" and row["reassign"] is None
    assert "more than one person" in row["reason"]


def test_the_small_item_closes_with_two_done_lines(world):
    row, lines = comment_lines(world, SMALL)
    assert lines[:-2] == [
        "sample-org/web #321: done (closed on GitHub).",
        "sample-org/web #322: done (closed on GitHub).",
    ]
    assert row["requires"] == []


def test_the_parent_closes_last_with_a_comment_naming_the_three_new_tasks(world):
    rows = world.changes["rows"]
    parent = rows[-1]
    assert parent["task_id"] == PARENT and rows.index(parent) == 2
    assert parent["requires"][-2:] == [rows[0]["action"], rows[1]["action"]]
    assert parent["comment"]["text"] == (
        "Iteration 3 ended; its 2 tasks are closed; open work continues in Iteration 4 on "
        f"{LINKS[('worker-safety', 'ceri')]}, {LINKS[('worker-safety', 'wren')]} and "
        f"{LINKS[('tooling', 'wren')]}.\n"
        f"Sync record: {OWN_KEY} close {PARENT}"
    )
    # each new task a link names is made by a create row the closing rows wait for
    creates = {
        tuple(r["item_key"][1:]): r["action"]
        for r in world.load("preview.json")["rows"]
        if r["kind"] == "task"
    }
    for key in LINKS:
        assert creates[key] in parent["requires"]
        assert creates[key] in rows[0]["requires"]
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
62,63c62,63
<                 "name": "Sample iteration 9: Coordinators and watchers",
<                 "feature": "Coordinators and watchers",
---
>                 "name": "Sample iteration 9: Lanterns and harbors",
>                 "feature": "Lanterns and harbors",
69,70c69,70
<                 "name": "Ada: iteration 9, Coordinators and watchers (2 issues)",
<                 "feature": "Coordinators and watchers",
---
>                 "name": "Ada: iteration 9, Lanterns and harbors (2 issues)",
>                 "feature": "Lanterns and harbors",
72c72
<                 "parent": "Sample iteration 9: Coordinators and watchers",
---
>                 "parent": "Sample iteration 9: Lanterns and harbors",
77,78c77,78
<                 "name": "Ben: iteration 9, Coordinators and watchers (1 issue)",
<                 "feature": "Coordinators and watchers",
---
>                 "name": "Ben: iteration 9, Lanterns and harbors (1 issue)",
>                 "feature": "Lanterns and harbors",
80c80
<                 "parent": "Sample iteration 9: Coordinators and watchers",
---
>                 "parent": "Sample iteration 9: Lanterns and harbors",
164c164
<         "<!-- item: Sample iteration 9: Coordinators and watchers -->",
---
>         "<!-- item: Sample iteration 9: Lanterns and harbors -->",
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_clickup/fixtures/golden/item-feature.md b/tests/skills/iteration_clickup/fixtures/golden/item-feature.md
index c703a238d..ecf92173e 100644
--- a/tests/skills/iteration_clickup/fixtures/golden/item-feature.md
+++ b/tests/skills/iteration_clickup/fixtures/golden/item-feature.md
@@ -1,4 +1,4 @@
-### Sample iteration 9: Coordinators and watchers
+### Sample iteration 9: Lanterns and harbors
 
 No assignee; time is logged on the person tasks below. Status to do, priority high, tags ai, internal, story, Department AI, due 15 January 2027 at 10:00 UTC.
 
diff --git a/tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md b/tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
index c65eec4fe..1cb9fc2a6 100644
--- a/tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
+++ b/tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
@@ -1,6 +1,6 @@
-### Cy: iteration 9, Coordinators and watchers (2 issues)
+### Cy: iteration 9, Lanterns and harbors (2 issues)
 
-Assignee: Cy. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
+Assignee: Cy. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
 
 Reports are how the team sees what finished. This work keeps the report and the board in step.
 
diff --git a/tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md b/tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
index e39447718..853e7aa96 100644
--- a/tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
+++ b/tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
@@ -1,6 +1,6 @@
-### Ben: iteration 9, Coordinators and watchers (4 issues)
+### Ben: iteration 9, Lanterns and harbors (4 issues)
 
-Assignee: Ben. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
+Assignee: Ben. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
 
 Retries are how a stopped job starts again. This work fixes the delay between tries and the places that give up too early.
 
diff --git a/tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md b/tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
index 9d88573ff..df6327dd7 100644
--- a/tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
+++ b/tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
@@ -1,6 +1,6 @@
-### Ada: iteration 9, Coordinators and watchers (1 issue)
+### Ada: iteration 9, Lanterns and harbors (1 issue)
 
-Assignee: Ada. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
+Assignee: Ada. Parent: Sample iteration 9: Lanterns and harbors. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.
 
 The status line is the one place a person sees what the coordinator did last. This work makes it show the last run.
 
diff --git a/tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json b/tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
index 463a32e4c..19a044a2d 100644
--- a/tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
+++ b/tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
@@ -1,37 +1,37 @@
-{"_provenance": "The shape of the published Iteration 4 plan (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: theme names are the shortened published titles, every issue title, body, login and number is generated by planrun.py and invented, so no issue text, person or token of the real run is in it. The three people are invented first names (their ids sort in the order of the three people of the design table); per-theme story counts were chosen so the per-person, per-feature counts are the ones of that table (45, 60 and 24 stories; 12 tasks).",
+{"_provenance": "The shape of the published Iteration 4 plan (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: feature and theme names are invented words (the published ones were replaced), every issue title, body, login and number is generated by planrun.py and invented, so no issue text, person or token of the real run is in it. The three people are invented first names (their ids sort in the order of the three people of the design table); per-theme story counts were chosen so the per-person, per-feature counts are the ones of that table (45, 60 and 24 stories; 12 tasks).",
  "people": [
   {"id": "ceri", "name": "Ceri", "login": "ceri-sample", "role": "approver"},
   {"id": "rhea", "name": "Rhea", "login": "rhea-sample", "role": "member"},
   {"id": "wren", "name": "Wren", "login": "wren-sample", "role": "member"}],
  "features": [
-  {"id": "coordinators", "name": "Coordinators and watchers", "meaning": "Coordinator skills and the issue watcher run claimed work end to end.",
+  {"id": "coordinators", "name": "Lanterns and harbors", "meaning": "Lamps and harbor lookouts carry sailed cargo from dock to dock.",
    "themes": [
-    {"name": "coordinator skill build", "owner": "rhea", "stories": 16},
-    {"name": "issue watcher follow-ups and sandbox fixtures", "owner": "ceri", "stories": 18},
-    {"name": "coordinator operation: sweep, wake, restart", "owner": "wren", "stories": 3},
-    {"name": "claim, approval and hand-off pipeline", "owner": "wren", "stories": 3}]},
-  {"id": "worker-safety", "name": "Worker safety and review quality", "meaning": "Workers stay inside their limits and reviews find real defects.",
+    {"name": "lantern wick build", "owner": "rhea", "stories": 16},
+    {"name": "harbor lookout follow-ups and sand tray fixtures", "owner": "ceri", "stories": 18},
+    {"name": "lantern operation: trim, light, relight", "owner": "wren", "stories": 3},
+    {"name": "mooring, signoff and hand-over line", "owner": "wren", "stories": 3}]},
+  {"id": "worker-safety", "name": "Bridges and inspection quality", "meaning": "Builders stay inside their limits and surveys find real cracks.",
    "themes": [
-    {"name": "worker safety", "owner": "ceri", "stories": 11},
-    {"name": "review panel and spec-panel variants", "owner": "ceri", "stories": 10},
-    {"name": "reflect and workflow review", "owner": "wren", "stories": 4},
-    {"name": "troubleshoot, Jev preflight, confidence check", "owner": "wren", "stories": 3}]},
-  {"id": "platform", "name": "Platform, Orca and infrastructure", "meaning": "The workspace platform and the machines under it.",
+    {"name": "bridge safety", "owner": "ceri", "stories": 11},
+    {"name": "survey panel and sketch-panel variants", "owner": "ceri", "stories": 10},
+    {"name": "mirror and route review", "owner": "wren", "stories": 4},
+    {"name": "repair, dock preflight, certainty check", "owner": "wren", "stories": 3}]},
+  {"id": "platform", "name": "Foundations, engines and plumbing", "meaning": "The base floor and the machines under it.",
    "themes": [
-    {"name": "workspace platform", "owner": "rhea", "stories": 8},
-    {"name": "Orca and the IronOrca repo", "owner": "rhea", "stories": 8},
-    {"name": "upstream monitoring and Orca currency", "owner": "ceri", "stories": 9},
-    {"name": "Proxmox and the claude-pve wrapper", "owner": "ceri", "stories": 9}]},
-  {"id": "tooling", "name": "Developer tooling, release and harness", "meaning": "Local tooling, CI, releases and the evaluation harness.",
+    {"name": "floor plan base", "owner": "rhea", "stories": 8},
+    {"name": "Whale and the Whalepen repo", "owner": "rhea", "stories": 8},
+    {"name": "upstream watching and whale currency", "owner": "ceri", "stories": 9},
+    {"name": "Mason and the brick-gate wrapper", "owner": "ceri", "stories": 9}]},
+  {"id": "tooling", "name": "Workshop tools, shipping and rigging", "meaning": "Local gear, checks, shipping and the scoring rig.",
    "themes": [
-    {"name": "closeout, worktrees, agent roster, local tooling", "owner": "rhea", "stories": 4},
-    {"name": "IronFlow repo, CI and harness packaging", "owner": "rhea", "stories": 4},
-    {"name": "release process and 6.0.0 leftovers", "owner": "ceri", "stories": 2},
-    {"name": "eval framework", "owner": "wren", "stories": 11}]},
-  {"id": "knowledge", "name": "Company knowledge and reporting", "meaning": "What people see and the knowledge base behind it.",
+    {"name": "wrap-up, side benches, crew roster, local gear", "owner": "rhea", "stories": 4},
+    {"name": "Foundry repo, checks and rig packaging", "owner": "rhea", "stories": 4},
+    {"name": "shipping process and old leftovers", "owner": "ceri", "stories": 2},
+    {"name": "scoring framework", "owner": "wren", "stories": 11}]},
+  {"id": "knowledge", "name": "Library shelves and summaries", "meaning": "What visitors see and the shelves behind it.",
    "themes": [
-    {"name": "person-facing views", "owner": "rhea", "stories": 3},
-    {"name": "Ironeye reporting", "owner": "rhea", "stories": 2},
-    {"name": "Ironbrain knowledge base", "owner": "ceri", "stories": 1}]}],
+    {"name": "visitor-facing views", "owner": "rhea", "stories": 3},
+    {"name": "Hawkview reporting", "owner": "rhea", "stories": 2},
+    {"name": "Cairn knowledge base", "owner": "ceri", "stories": 1}]}],
  "related_pair": [5, 6],
  "totals": {"stories": 129, "themes": 19, "features": 5, "tasks": 12, "by_owner": {"rhea": 45, "ceri": 60, "wren": 24}}}
diff --git a/tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json b/tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
index b0aa80606..7dcbf0e7a 100644
--- a/tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
+++ b/tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
@@ -4,8 +4,8 @@
       "feature",
       "coordinators"
     ],
-    "name": "Sample iteration 4: Coordinators and watchers",
-    "markdown_description": "This feature groups the planned work on Coordinators and watchers. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Ceri 18, Rhea 16, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"coordinators\", null]"
+    "name": "Sample iteration 4: Lanterns and harbors",
+    "markdown_description": "This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Ceri 18, Rhea 16, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"coordinators\", null]"
   },
   {
     "key": [
@@ -13,8 +13,8 @@
       "coordinators",
       "rhea"
     ],
-    "name": "Rhea: iteration 4, Coordinators and watchers (16 issues)",
-    "markdown_description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: coordinator skill build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: coordinator skill build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: coordinator skill build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: coordinator skill build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: coordinator skill build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: coordinator skill build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: coordinator skill build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: coordinator skill build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: coordinator skill build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: coordinator skill build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: coordinator skill build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: coordinator skill build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: coordinator skill build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: coordinator skill build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: coordinator skill build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"rhea\"]\n\n- Time for this work is logged on this task"
+    "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
+    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"rhea\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -22,8 +22,8 @@
       "coordinators",
       "ceri"
     ],
-    "name": "Ceri: iteration 4, Coordinators and watchers (18 issues)",
-    "markdown_description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: issue watcher follow-ups and sandbox fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: issue watcher follow-ups and sandbox fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: issue watcher follow-ups and sandbox fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: issue watcher follow-ups and sandbox fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: issue watcher follow-ups and sandbox fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: issue watcher follow-ups and sandbox fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: issue watcher follow-ups and sandbox fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: issue watcher follow-ups and sandbox fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: issue watcher follow-ups and sandbox fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: issue watcher follow-ups and sandbox fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: issue watcher follow-ups and sandbox fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: issue watcher follow-ups and sandbox fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: issue watcher follow-ups and sandbox fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: issue watcher follow-ups and sandbox fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: issue watcher follow-ups and sandbox fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: issue watcher follow-ups and sandbox fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: issue watcher follow-ups and sandbox fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: issue watcher follow-ups and sandbox fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"ceri\"]\n\n- Time for this work is logged on this task"
+    "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
+    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"ceri\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -31,16 +31,16 @@
       "coordinators",
       "wren"
     ],
-    "name": "Wren: iteration 4, Coordinators and watchers (6 issues)",
-    "markdown_description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: coordinator operation: sweep, wake, restart story 0 - https://github.com/sample-org/web/issues/35\n- web #36: coordinator operation: sweep, wake, restart story 1 - https://github.com/sample-org/web/issues/36\n- web #37: coordinator operation: sweep, wake, restart story 2 - https://github.com/sample-org/web/issues/37\n- web #38: claim, approval and hand-off pipeline story 0 - https://github.com/sample-org/web/issues/38\n- web #39: claim, approval and hand-off pipeline story 1 - https://github.com/sample-org/web/issues/39\n- web #40: claim, approval and hand-off pipeline story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"wren\"]\n\n- Time for this work is logged on this task"
+    "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
+    "markdown_description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35\n- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36\n- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37\n- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38\n- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39\n- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"coordinators\", \"wren\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
       "feature",
       "worker-safety"
     ],
-    "name": "Sample iteration 4: Worker safety and review quality",
-    "markdown_description": "This feature groups the planned work on Worker safety and review quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"worker-safety\", null]"
+    "name": "Sample iteration 4: Bridges and inspection quality",
+    "markdown_description": "This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"worker-safety\", null]"
   },
   {
     "key": [
@@ -48,8 +48,8 @@
       "worker-safety",
       "ceri"
     ],
-    "name": "Ceri: iteration 4, Worker safety and review quality (21 issues)",
-    "markdown_description": "This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: worker safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: worker safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: worker safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: worker safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: worker safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: worker safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: worker safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: worker safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: worker safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: worker safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: worker safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: review panel and spec-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: review panel and spec-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: review panel and spec-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: review panel and spec-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: review panel and spec-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: review panel and spec-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: review panel and spec-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: review panel and spec-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: review panel and spec-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: review panel and spec-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"ceri\"]\n\n- Time for this work is logged on this task"
+    "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
+    "markdown_description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"ceri\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -57,16 +57,16 @@
       "worker-safety",
       "wren"
     ],
-    "name": "Wren: iteration 4, Worker safety and review quality (7 issues)",
-    "markdown_description": "This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: reflect and workflow review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: reflect and workflow review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: reflect and workflow review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: reflect and workflow review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: troubleshoot, Jev preflight, confidence check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: troubleshoot, Jev preflight, confidence check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: troubleshoot, Jev preflight, confidence check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"wren\"]\n\n- Time for this work is logged on this task"
+    "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
+    "markdown_description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"worker-safety\", \"wren\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
       "feature",
       "platform"
     ],
-    "name": "Sample iteration 4: Platform, Orca and infrastructure",
-    "markdown_description": "This feature groups the planned work on Platform, Orca and infrastructure. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Ceri 18, Rhea 16). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"platform\", null]"
+    "name": "Sample iteration 4: Foundations, engines and plumbing",
+    "markdown_description": "This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Ceri 18, Rhea 16). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"platform\", null]"
   },
   {
     "key": [
@@ -74,8 +74,8 @@
       "platform",
       "rhea"
     ],
-    "name": "Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)",
-    "markdown_description": "This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: workspace platform story 0 - https://github.com/sample-org/web/issues/69\n- web #70: workspace platform story 1 - https://github.com/sample-org/web/issues/70\n- web #71: workspace platform story 2 - https://github.com/sample-org/web/issues/71\n- web #72: workspace platform story 3 - https://github.com/sample-org/web/issues/72\n- web #73: workspace platform story 4 - https://github.com/sample-org/web/issues/73\n- web #74: workspace platform story 5 - https://github.com/sample-org/web/issues/74\n- web #75: workspace platform story 6 - https://github.com/sample-org/web/issues/75\n- web #76: workspace platform story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Orca and the IronOrca repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Orca and the IronOrca repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Orca and the IronOrca repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Orca and the IronOrca repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Orca and the IronOrca repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Orca and the IronOrca repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Orca and the IronOrca repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Orca and the IronOrca repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"rhea\"]\n\n- Time for this work is logged on this task"
+    "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
+    "markdown_description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69\n- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70\n- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71\n- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72\n- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73\n- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74\n- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75\n- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"rhea\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -83,16 +83,16 @@
       "platform",
       "ceri"
     ],
-    "name": "Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)",
-    "markdown_description": "This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream monitoring and Orca currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream monitoring and Orca currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream monitoring and Orca currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream monitoring and Orca currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream monitoring and Orca currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream monitoring and Orca currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream monitoring and Orca currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream monitoring and Orca currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream monitoring and Orca currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Proxmox and the claude-pve wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Proxmox and the claude-pve wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Proxmox and the claude-pve wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Proxmox and the claude-pve wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Proxmox and the claude-pve wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Proxmox and the claude-pve wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Proxmox and the claude-pve wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Proxmox and the claude-pve wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Proxmox and the claude-pve wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"ceri\"]\n\n- Time for this work is logged on this task"
+    "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
+    "markdown_description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"platform\", \"ceri\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
       "feature",
       "tooling"
     ],
-    "name": "Sample iteration 4: Developer tooling, release and harness",
-    "markdown_description": "This feature groups the planned work on Developer tooling, release and harness. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Ceri 2, Rhea 8, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"tooling\", null]"
+    "name": "Sample iteration 4: Workshop tools, shipping and rigging",
+    "markdown_description": "This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Ceri 2, Rhea 8, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"tooling\", null]"
   },
   {
     "key": [
@@ -100,8 +100,8 @@
       "tooling",
       "rhea"
     ],
-    "name": "Rhea: iteration 4, Developer tooling, release and harness (8 issues)",
-    "markdown_description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: closeout, worktrees, agent roster, local tooling story 0 - https://github.com/sample-org/web/issues/103\n- web #104: closeout, worktrees, agent roster, local tooling story 1 - https://github.com/sample-org/web/issues/104\n- web #105: closeout, worktrees, agent roster, local tooling story 2 - https://github.com/sample-org/web/issues/105\n- web #106: closeout, worktrees, agent roster, local tooling story 3 - https://github.com/sample-org/web/issues/106\n- web #107: IronFlow repo, CI and harness packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: IronFlow repo, CI and harness packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: IronFlow repo, CI and harness packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: IronFlow repo, CI and harness packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"rhea\"]\n\n- Time for this work is logged on this task"
+    "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
+    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103\n- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104\n- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105\n- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106\n- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"rhea\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -109,8 +109,8 @@
       "tooling",
       "ceri"
     ],
-    "name": "Ceri: iteration 4, Developer tooling, release and harness (2 issues)",
-    "markdown_description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: release process and 6.0.0 leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: release process and 6.0.0 leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"ceri\"]\n\n- Time for this work is logged on this task"
+    "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
+    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"ceri\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -118,16 +118,16 @@
       "tooling",
       "wren"
     ],
-    "name": "Wren: iteration 4, Developer tooling, release and harness (11 issues)",
-    "markdown_description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: eval framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: eval framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: eval framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: eval framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: eval framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: eval framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: eval framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: eval framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: eval framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: eval framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: eval framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"wren\"]\n\n- Time for this work is logged on this task"
+    "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
+    "markdown_description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"tooling\", \"wren\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
       "feature",
       "knowledge"
     ],
-    "name": "Sample iteration 4: Company knowledge and reporting",
-    "markdown_description": "This feature groups the planned work on Company knowledge and reporting. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Ceri 1, Rhea 5). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"knowledge\", null]"
+    "name": "Sample iteration 4: Library shelves and summaries",
+    "markdown_description": "This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Ceri 1, Rhea 5). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"feature\", \"knowledge\", null]"
   },
   {
     "key": [
@@ -135,8 +135,8 @@
       "knowledge",
       "rhea"
     ],
-    "name": "Rhea: iteration 4, Company knowledge and reporting (5 issues)",
-    "markdown_description": "This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: person-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: person-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: person-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Ironeye reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Ironeye reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"rhea\"]\n\n- Time for this work is logged on this task"
+    "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
+    "markdown_description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"rhea\"]\n\n- Time for this work is logged on this task"
   },
   {
     "key": [
@@ -144,7 +144,7 @@
       "knowledge",
       "ceri"
     ],
-    "name": "Ceri: iteration 4, Company knowledge and reporting (1 issue)",
-    "markdown_description": "This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Ironbrain knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"ceri\"]\n\n- Time for this work is logged on this task"
+    "name": "Ceri: iteration 4, Library shelves and summaries (1 issue)",
+    "markdown_description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- Every listed story is finished or has a note saying what is left\n\nSync reference: [\"sample\", \"sample-iteration-4\", \"task\", \"knowledge\", \"ceri\"]\n\n- Time for this work is logged on this task"
   }
 ]
diff --git a/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json b/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
index 06ff3c679..5bff9fbf5 100644
--- a/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
+++ b/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
@@ -27,8 +27,8 @@
     {
       "local_id": "it4-story-a",
       "item_type": "story",
-      "name": "Sample iteration 4: Coordinators and watchers",
-      "description": "This feature groups the planned work on Coordinators and watchers. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Rhea 16, Ceri 18, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
+      "name": "Sample iteration 4: Lanterns and harbors",
+      "description": "This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.\n\n40 GitHub issues in this feature (Rhea 16, Ceri 18, Wren 6). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
       "status": "to do",
       "priority": "high",
       "tags": [
@@ -50,8 +50,8 @@
         {
           "local_id": "it4-task-a-rhea",
           "item_type": "subtask",
-          "name": "Rhea: iteration 4, Coordinators and watchers (16 issues)",
-          "description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: coordinator skill build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: coordinator skill build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: coordinator skill build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: coordinator skill build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: coordinator skill build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: coordinator skill build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: coordinator skill build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: coordinator skill build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: coordinator skill build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: coordinator skill build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: coordinator skill build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: coordinator skill build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: coordinator skill build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: coordinator skill build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: coordinator skill build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
+          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1\n- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2\n- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3\n- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4\n- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5\n- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6\n- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7\n- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8\n- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9\n- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10\n- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11\n- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12\n- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13\n- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14\n- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15\n- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -95,8 +95,8 @@
         {
           "local_id": "it4-task-a-ceri",
           "item_type": "subtask",
-          "name": "Ceri: iteration 4, Coordinators and watchers (18 issues)",
-          "description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: issue watcher follow-ups and sandbox fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: issue watcher follow-ups and sandbox fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: issue watcher follow-ups and sandbox fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: issue watcher follow-ups and sandbox fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: issue watcher follow-ups and sandbox fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: issue watcher follow-ups and sandbox fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: issue watcher follow-ups and sandbox fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: issue watcher follow-ups and sandbox fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: issue watcher follow-ups and sandbox fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: issue watcher follow-ups and sandbox fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: issue watcher follow-ups and sandbox fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: issue watcher follow-ups and sandbox fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: issue watcher follow-ups and sandbox fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: issue watcher follow-ups and sandbox fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: issue watcher follow-ups and sandbox fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: issue watcher follow-ups and sandbox fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: issue watcher follow-ups and sandbox fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: issue watcher follow-ups and sandbox fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
+          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17\n- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18\n- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19\n- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20\n- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21\n- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22\n- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23\n- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24\n- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25\n- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26\n- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27\n- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28\n- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29\n- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30\n- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31\n- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32\n- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33\n- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -142,8 +142,8 @@
         {
           "local_id": "it4-task-a-wren",
           "item_type": "subtask",
-          "name": "Wren: iteration 4, Coordinators and watchers (6 issues)",
-          "description": "This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: coordinator operation: sweep, wake, restart story 0 - https://github.com/sample-org/web/issues/35\n- web #36: coordinator operation: sweep, wake, restart story 1 - https://github.com/sample-org/web/issues/36\n- web #37: coordinator operation: sweep, wake, restart story 2 - https://github.com/sample-org/web/issues/37\n- web #38: claim, approval and hand-off pipeline story 0 - https://github.com/sample-org/web/issues/38\n- web #39: claim, approval and hand-off pipeline story 1 - https://github.com/sample-org/web/issues/39\n- web #40: claim, approval and hand-off pipeline story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
+          "description": "This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (6):\n- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35\n- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36\n- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37\n- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38\n- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39\n- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -179,8 +179,8 @@
     {
       "local_id": "it4-story-b",
       "item_type": "story",
-      "name": "Sample iteration 4: Worker safety and review quality",
-      "description": "This feature groups the planned work on Worker safety and review quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
+      "name": "Sample iteration 4: Bridges and inspection quality",
+      "description": "This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.\n\n28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
       "status": "to do",
       "priority": "high",
       "tags": [
@@ -202,8 +202,8 @@
         {
           "local_id": "it4-task-b-ceri",
           "item_type": "subtask",
-          "name": "Ceri: iteration 4, Worker safety and review quality (21 issues)",
-          "description": "This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: worker safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: worker safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: worker safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: worker safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: worker safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: worker safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: worker safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: worker safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: worker safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: worker safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: worker safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: review panel and spec-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: review panel and spec-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: review panel and spec-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: review panel and spec-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: review panel and spec-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: review panel and spec-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: review panel and spec-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: review panel and spec-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: review panel and spec-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: review panel and spec-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
+          "description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (21):\n- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41\n- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42\n- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43\n- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44\n- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45\n- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46\n- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47\n- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48\n- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49\n- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50\n- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51\n- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52\n- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53\n- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54\n- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55\n- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56\n- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57\n- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58\n- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59\n- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60\n- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -252,8 +252,8 @@
         {
           "local_id": "it4-task-b-wren",
           "item_type": "subtask",
-          "name": "Wren: iteration 4, Worker safety and review quality (7 issues)",
-          "description": "This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: reflect and workflow review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: reflect and workflow review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: reflect and workflow review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: reflect and workflow review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: troubleshoot, Jev preflight, confidence check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: troubleshoot, Jev preflight, confidence check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: troubleshoot, Jev preflight, confidence check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
+          "description": "This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (7):\n- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62\n- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63\n- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64\n- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65\n- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66\n- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67\n- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -290,8 +290,8 @@
     {
       "local_id": "it4-story-c",
       "item_type": "story",
-      "name": "Sample iteration 4: Platform, Orca and infrastructure",
-      "description": "This feature groups the planned work on Platform, Orca and infrastructure. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Rhea 16, Ceri 18). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
+      "name": "Sample iteration 4: Foundations, engines and plumbing",
+      "description": "This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.\n\n34 GitHub issues in this feature (Rhea 16, Ceri 18). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
       "status": "to do",
       "priority": "high",
       "tags": [
@@ -313,8 +313,8 @@
         {
           "local_id": "it4-task-c-rhea",
           "item_type": "subtask",
-          "name": "Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)",
-          "description": "This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: workspace platform story 0 - https://github.com/sample-org/web/issues/69\n- web #70: workspace platform story 1 - https://github.com/sample-org/web/issues/70\n- web #71: workspace platform story 2 - https://github.com/sample-org/web/issues/71\n- web #72: workspace platform story 3 - https://github.com/sample-org/web/issues/72\n- web #73: workspace platform story 4 - https://github.com/sample-org/web/issues/73\n- web #74: workspace platform story 5 - https://github.com/sample-org/web/issues/74\n- web #75: workspace platform story 6 - https://github.com/sample-org/web/issues/75\n- web #76: workspace platform story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Orca and the IronOrca repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Orca and the IronOrca repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Orca and the IronOrca repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Orca and the IronOrca repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Orca and the IronOrca repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Orca and the IronOrca repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Orca and the IronOrca repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Orca and the IronOrca repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
+          "description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (16):\n- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69\n- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70\n- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71\n- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72\n- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73\n- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74\n- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75\n- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76\n- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77\n- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78\n- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79\n- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80\n- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81\n- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82\n- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83\n- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -358,8 +358,8 @@
         {
           "local_id": "it4-task-c-ceri",
           "item_type": "subtask",
-          "name": "Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)",
-          "description": "This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream monitoring and Orca currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream monitoring and Orca currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream monitoring and Orca currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream monitoring and Orca currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream monitoring and Orca currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream monitoring and Orca currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream monitoring and Orca currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream monitoring and Orca currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream monitoring and Orca currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Proxmox and the claude-pve wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Proxmox and the claude-pve wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Proxmox and the claude-pve wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Proxmox and the claude-pve wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Proxmox and the claude-pve wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Proxmox and the claude-pve wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Proxmox and the claude-pve wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Proxmox and the claude-pve wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Proxmox and the claude-pve wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
+          "description": "This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (18):\n- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85\n- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86\n- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87\n- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88\n- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89\n- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90\n- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91\n- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92\n- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93\n- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94\n- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95\n- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96\n- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97\n- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98\n- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99\n- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100\n- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101\n- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -407,8 +407,8 @@
     {
       "local_id": "it4-story-d",
       "item_type": "story",
-      "name": "Sample iteration 4: Developer tooling, release and harness",
-      "description": "This feature groups the planned work on Developer tooling, release and harness. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Rhea 8, Ceri 2, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
+      "name": "Sample iteration 4: Workshop tools, shipping and rigging",
+      "description": "This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.\n\n21 GitHub issues in this feature (Rhea 8, Ceri 2, Wren 11). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
       "status": "to do",
       "priority": "high",
       "tags": [
@@ -430,8 +430,8 @@
         {
           "local_id": "it4-task-d-rhea",
           "item_type": "subtask",
-          "name": "Rhea: iteration 4, Developer tooling, release and harness (8 issues)",
-          "description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: closeout, worktrees, agent roster, local tooling story 0 - https://github.com/sample-org/web/issues/103\n- web #104: closeout, worktrees, agent roster, local tooling story 1 - https://github.com/sample-org/web/issues/104\n- web #105: closeout, worktrees, agent roster, local tooling story 2 - https://github.com/sample-org/web/issues/105\n- web #106: closeout, worktrees, agent roster, local tooling story 3 - https://github.com/sample-org/web/issues/106\n- web #107: IronFlow repo, CI and harness packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: IronFlow repo, CI and harness packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: IronFlow repo, CI and harness packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: IronFlow repo, CI and harness packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
+          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (8):\n- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103\n- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104\n- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105\n- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106\n- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107\n- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108\n- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109\n- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -467,8 +467,8 @@
         {
           "local_id": "it4-task-d-ceri",
           "item_type": "subtask",
-          "name": "Ceri: iteration 4, Developer tooling, release and harness (2 issues)",
-          "description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: release process and 6.0.0 leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: release process and 6.0.0 leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
+          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (2):\n- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111\n- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -497,8 +497,8 @@
         {
           "local_id": "it4-task-d-wren",
           "item_type": "subtask",
-          "name": "Wren: iteration 4, Developer tooling, release and harness (11 issues)",
-          "description": "This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: eval framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: eval framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: eval framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: eval framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: eval framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: eval framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: eval framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: eval framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: eval framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: eval framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: eval framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
+          "description": "This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (11):\n- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113\n- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114\n- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115\n- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116\n- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117\n- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118\n- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119\n- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120\n- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121\n- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122\n- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -539,8 +539,8 @@
     {
       "local_id": "it4-story-e",
       "item_type": "story",
-      "name": "Sample iteration 4: Company knowledge and reporting",
-      "description": "This feature groups the planned work on Company knowledge and reporting. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Rhea 5, Ceri 1). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
+      "name": "Sample iteration 4: Library shelves and summaries",
+      "description": "This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.\n\n6 GitHub issues in this feature (Rhea 5, Ceri 1). Each person has their own task below so time is tracked per person.\n\nAcceptance criteria:\n- Every task below is closed\n- Anything left over is written on its GitHub issue",
       "status": "to do",
       "priority": "high",
       "tags": [
@@ -562,8 +562,8 @@
         {
           "local_id": "it4-task-e-rhea",
           "item_type": "subtask",
-          "name": "Rhea: iteration 4, Company knowledge and reporting (5 issues)",
-          "description": "This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: person-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: person-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: person-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Ironeye reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Ironeye reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
+          "description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issues (5):\n- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124\n- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125\n- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126\n- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127\n- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128\n\nAcceptance criteria:\n- Each linked issue is finished and closed, or has a short comment saying what is left and why\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
@@ -596,8 +596,8 @@
         {
           "local_id": "it4-task-e-ceri",
           "item_type": "subtask",
-          "name": "Ceri: iteration 4, Company knowledge and reporting (1 issue)",
-          "description": "This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Ironbrain knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
+          "name": "Ceri: iteration 4, Library shelves and summaries (1 issue)",
+          "description": "This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.\n\nAll instructions, results and discussion are on the GitHub issues linked below.\n\nGitHub issue (1):\n- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129\n\nAcceptance criteria:\n- The stories of this task are looked at together before the iteration ends\n- Time for this work is logged on this task",
           "status": "to do",
           "priority": "high",
           "tags": [
diff --git a/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md b/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
index 82c75a057..9f43a5247 100644
--- a/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
+++ b/tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
@@ -4,9 +4,9 @@ List: Sample sprint list (id 9000103). Status to do, priority high, tags ai and
 
 5 feature items and 12 person tasks. Time is logged on the person tasks.
 
-## Sample iteration 4: Coordinators and watchers
+## Sample iteration 4: Lanterns and harbors
 
-This feature groups the planned work on Coordinators and watchers. It matters because the team needs one place to see how that work is going.
+This feature groups the planned work on Lanterns and harbors. It matters because the team needs one place to see how that work is going.
 
 40 GitHub issues in this feature (Rhea 16, Ceri 18, Wren 6). Each person has their own task below so time is tracked per person.
 
@@ -14,94 +14,94 @@ Acceptance criteria:
 - Every task below is closed
 - Anything left over is written on its GitHub issue
 
-### Rhea: iteration 4, Coordinators and watchers (16 issues)
+### Rhea: iteration 4, Lanterns and harbors (16 issues)
 
 Assignee: Rhea Marsh
 
-This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (16):
-- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1
-- web #2: coordinator skill build story 1 - https://github.com/sample-org/web/issues/2
-- web #3: coordinator skill build story 2 - https://github.com/sample-org/web/issues/3
-- web #4: coordinator skill build story 3 - https://github.com/sample-org/web/issues/4
-- web #5: coordinator skill build story 4 - https://github.com/sample-org/web/issues/5
-- web #6: coordinator skill build story 5 - https://github.com/sample-org/web/issues/6
-- web #7: coordinator skill build story 6 - https://github.com/sample-org/web/issues/7
-- web #8: coordinator skill build story 7 - https://github.com/sample-org/web/issues/8
-- web #9: coordinator skill build story 8 - https://github.com/sample-org/web/issues/9
-- web #10: coordinator skill build story 9 - https://github.com/sample-org/web/issues/10
-- web #11: coordinator skill build story 10 - https://github.com/sample-org/web/issues/11
-- web #12: coordinator skill build story 11 - https://github.com/sample-org/web/issues/12
-- web #13: coordinator skill build story 12 - https://github.com/sample-org/web/issues/13
-- web #14: coordinator skill build story 13 - https://github.com/sample-org/web/issues/14
-- web #15: coordinator skill build story 14 - https://github.com/sample-org/web/issues/15
-- web #16: coordinator skill build story 15 - https://github.com/sample-org/web/issues/16
+- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1
+- web #2: lantern wick build story 1 - https://github.com/sample-org/web/issues/2
+- web #3: lantern wick build story 2 - https://github.com/sample-org/web/issues/3
+- web #4: lantern wick build story 3 - https://github.com/sample-org/web/issues/4
+- web #5: lantern wick build story 4 - https://github.com/sample-org/web/issues/5
+- web #6: lantern wick build story 5 - https://github.com/sample-org/web/issues/6
+- web #7: lantern wick build story 6 - https://github.com/sample-org/web/issues/7
+- web #8: lantern wick build story 7 - https://github.com/sample-org/web/issues/8
+- web #9: lantern wick build story 8 - https://github.com/sample-org/web/issues/9
+- web #10: lantern wick build story 9 - https://github.com/sample-org/web/issues/10
+- web #11: lantern wick build story 10 - https://github.com/sample-org/web/issues/11
+- web #12: lantern wick build story 11 - https://github.com/sample-org/web/issues/12
+- web #13: lantern wick build story 12 - https://github.com/sample-org/web/issues/13
+- web #14: lantern wick build story 13 - https://github.com/sample-org/web/issues/14
+- web #15: lantern wick build story 14 - https://github.com/sample-org/web/issues/15
+- web #16: lantern wick build story 15 - https://github.com/sample-org/web/issues/16
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Ceri: iteration 4, Coordinators and watchers (18 issues)
+### Ceri: iteration 4, Lanterns and harbors (18 issues)
 
 Assignee: Ceri Dunmore
 
-This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (18):
-- web #17: issue watcher follow-ups and sandbox fixtures story 0 - https://github.com/sample-org/web/issues/17
-- web #18: issue watcher follow-ups and sandbox fixtures story 1 - https://github.com/sample-org/web/issues/18
-- web #19: issue watcher follow-ups and sandbox fixtures story 2 - https://github.com/sample-org/web/issues/19
-- web #20: issue watcher follow-ups and sandbox fixtures story 3 - https://github.com/sample-org/web/issues/20
-- web #21: issue watcher follow-ups and sandbox fixtures story 4 - https://github.com/sample-org/web/issues/21
-- web #22: issue watcher follow-ups and sandbox fixtures story 5 - https://github.com/sample-org/web/issues/22
-- web #23: issue watcher follow-ups and sandbox fixtures story 6 - https://github.com/sample-org/web/issues/23
-- web #24: issue watcher follow-ups and sandbox fixtures story 7 - https://github.com/sample-org/web/issues/24
-- web #25: issue watcher follow-ups and sandbox fixtures story 8 - https://github.com/sample-org/web/issues/25
-- web #26: issue watcher follow-ups and sandbox fixtures story 9 - https://github.com/sample-org/web/issues/26
-- web #27: issue watcher follow-ups and sandbox fixtures story 10 - https://github.com/sample-org/web/issues/27
-- web #28: issue watcher follow-ups and sandbox fixtures story 11 - https://github.com/sample-org/web/issues/28
-- web #29: issue watcher follow-ups and sandbox fixtures story 12 - https://github.com/sample-org/web/issues/29
-- web #30: issue watcher follow-ups and sandbox fixtures story 13 - https://github.com/sample-org/web/issues/30
-- web #31: issue watcher follow-ups and sandbox fixtures story 14 - https://github.com/sample-org/web/issues/31
-- web #32: issue watcher follow-ups and sandbox fixtures story 15 - https://github.com/sample-org/web/issues/32
-- web #33: issue watcher follow-ups and sandbox fixtures story 16 - https://github.com/sample-org/web/issues/33
-- web #34: issue watcher follow-ups and sandbox fixtures story 17 - https://github.com/sample-org/web/issues/34
+- web #17: harbor lookout follow-ups and sand tray fixtures story 0 - https://github.com/sample-org/web/issues/17
+- web #18: harbor lookout follow-ups and sand tray fixtures story 1 - https://github.com/sample-org/web/issues/18
+- web #19: harbor lookout follow-ups and sand tray fixtures story 2 - https://github.com/sample-org/web/issues/19
+- web #20: harbor lookout follow-ups and sand tray fixtures story 3 - https://github.com/sample-org/web/issues/20
+- web #21: harbor lookout follow-ups and sand tray fixtures story 4 - https://github.com/sample-org/web/issues/21
+- web #22: harbor lookout follow-ups and sand tray fixtures story 5 - https://github.com/sample-org/web/issues/22
+- web #23: harbor lookout follow-ups and sand tray fixtures story 6 - https://github.com/sample-org/web/issues/23
+- web #24: harbor lookout follow-ups and sand tray fixtures story 7 - https://github.com/sample-org/web/issues/24
+- web #25: harbor lookout follow-ups and sand tray fixtures story 8 - https://github.com/sample-org/web/issues/25
+- web #26: harbor lookout follow-ups and sand tray fixtures story 9 - https://github.com/sample-org/web/issues/26
+- web #27: harbor lookout follow-ups and sand tray fixtures story 10 - https://github.com/sample-org/web/issues/27
+- web #28: harbor lookout follow-ups and sand tray fixtures story 11 - https://github.com/sample-org/web/issues/28
+- web #29: harbor lookout follow-ups and sand tray fixtures story 12 - https://github.com/sample-org/web/issues/29
+- web #30: harbor lookout follow-ups and sand tray fixtures story 13 - https://github.com/sample-org/web/issues/30
+- web #31: harbor lookout follow-ups and sand tray fixtures story 14 - https://github.com/sample-org/web/issues/31
+- web #32: harbor lookout follow-ups and sand tray fixtures story 15 - https://github.com/sample-org/web/issues/32
+- web #33: harbor lookout follow-ups and sand tray fixtures story 16 - https://github.com/sample-org/web/issues/33
+- web #34: harbor lookout follow-ups and sand tray fixtures story 17 - https://github.com/sample-org/web/issues/34
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Wren: iteration 4, Coordinators and watchers (6 issues)
+### Wren: iteration 4, Lanterns and harbors (6 issues)
 
 Assignee: Wren
 
-This work covers the stories listed below for Coordinators and watchers. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Lanterns and harbors. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (6):
-- web #35: coordinator operation: sweep, wake, restart story 0 - https://github.com/sample-org/web/issues/35
-- web #36: coordinator operation: sweep, wake, restart story 1 - https://github.com/sample-org/web/issues/36
-- web #37: coordinator operation: sweep, wake, restart story 2 - https://github.com/sample-org/web/issues/37
-- web #38: claim, approval and hand-off pipeline story 0 - https://github.com/sample-org/web/issues/38
-- web #39: claim, approval and hand-off pipeline story 1 - https://github.com/sample-org/web/issues/39
-- web #40: claim, approval and hand-off pipeline story 2 - https://github.com/sample-org/web/issues/40
+- web #35: lantern operation: trim, light, relight story 0 - https://github.com/sample-org/web/issues/35
+- web #36: lantern operation: trim, light, relight story 1 - https://github.com/sample-org/web/issues/36
+- web #37: lantern operation: trim, light, relight story 2 - https://github.com/sample-org/web/issues/37
+- web #38: mooring, signoff and hand-over line story 0 - https://github.com/sample-org/web/issues/38
+- web #39: mooring, signoff and hand-over line story 1 - https://github.com/sample-org/web/issues/39
+- web #40: mooring, signoff and hand-over line story 2 - https://github.com/sample-org/web/issues/40
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-## Sample iteration 4: Worker safety and review quality
+## Sample iteration 4: Bridges and inspection quality
 
-This feature groups the planned work on Worker safety and review quality. It matters because the team needs one place to see how that work is going.
+This feature groups the planned work on Bridges and inspection quality. It matters because the team needs one place to see how that work is going.
 
 28 GitHub issues in this feature (Ceri 21, Wren 7). Each person has their own task below so time is tracked per person.
 
@@ -109,67 +109,67 @@ Acceptance criteria:
 - Every task below is closed
 - Anything left over is written on its GitHub issue
 
-### Ceri: iteration 4, Worker safety and review quality (21 issues)
+### Ceri: iteration 4, Bridges and inspection quality (21 issues)
 
 Assignee: Ceri Dunmore
 
-This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (21):
-- web #41: worker safety story 0 - https://github.com/sample-org/web/issues/41
-- web #42: worker safety story 1 - https://github.com/sample-org/web/issues/42
-- web #43: worker safety story 2 - https://github.com/sample-org/web/issues/43
-- web #44: worker safety story 3 - https://github.com/sample-org/web/issues/44
-- web #45: worker safety story 4 - https://github.com/sample-org/web/issues/45
-- web #46: worker safety story 5 - https://github.com/sample-org/web/issues/46
-- web #47: worker safety story 6 - https://github.com/sample-org/web/issues/47
-- web #48: worker safety story 7 - https://github.com/sample-org/web/issues/48
-- web #49: worker safety story 8 - https://github.com/sample-org/web/issues/49
-- web #50: worker safety story 9 - https://github.com/sample-org/web/issues/50
-- web #51: worker safety story 10 - https://github.com/sample-org/web/issues/51
-- web #52: review panel and spec-panel variants story 0 - https://github.com/sample-org/web/issues/52
-- web #53: review panel and spec-panel variants story 1 - https://github.com/sample-org/web/issues/53
-- web #54: review panel and spec-panel variants story 2 - https://github.com/sample-org/web/issues/54
-- web #55: review panel and spec-panel variants story 3 - https://github.com/sample-org/web/issues/55
-- web #56: review panel and spec-panel variants story 4 - https://github.com/sample-org/web/issues/56
-- web #57: review panel and spec-panel variants story 5 - https://github.com/sample-org/web/issues/57
-- web #58: review panel and spec-panel variants story 6 - https://github.com/sample-org/web/issues/58
-- web #59: review panel and spec-panel variants story 7 - https://github.com/sample-org/web/issues/59
-- web #60: review panel and spec-panel variants story 8 - https://github.com/sample-org/web/issues/60
-- web #61: review panel and spec-panel variants story 9 - https://github.com/sample-org/web/issues/61
+- web #41: bridge safety story 0 - https://github.com/sample-org/web/issues/41
+- web #42: bridge safety story 1 - https://github.com/sample-org/web/issues/42
+- web #43: bridge safety story 2 - https://github.com/sample-org/web/issues/43
+- web #44: bridge safety story 3 - https://github.com/sample-org/web/issues/44
+- web #45: bridge safety story 4 - https://github.com/sample-org/web/issues/45
+- web #46: bridge safety story 5 - https://github.com/sample-org/web/issues/46
+- web #47: bridge safety story 6 - https://github.com/sample-org/web/issues/47
+- web #48: bridge safety story 7 - https://github.com/sample-org/web/issues/48
+- web #49: bridge safety story 8 - https://github.com/sample-org/web/issues/49
+- web #50: bridge safety story 9 - https://github.com/sample-org/web/issues/50
+- web #51: bridge safety story 10 - https://github.com/sample-org/web/issues/51
+- web #52: survey panel and sketch-panel variants story 0 - https://github.com/sample-org/web/issues/52
+- web #53: survey panel and sketch-panel variants story 1 - https://github.com/sample-org/web/issues/53
+- web #54: survey panel and sketch-panel variants story 2 - https://github.com/sample-org/web/issues/54
+- web #55: survey panel and sketch-panel variants story 3 - https://github.com/sample-org/web/issues/55
+- web #56: survey panel and sketch-panel variants story 4 - https://github.com/sample-org/web/issues/56
+- web #57: survey panel and sketch-panel variants story 5 - https://github.com/sample-org/web/issues/57
+- web #58: survey panel and sketch-panel variants story 6 - https://github.com/sample-org/web/issues/58
+- web #59: survey panel and sketch-panel variants story 7 - https://github.com/sample-org/web/issues/59
+- web #60: survey panel and sketch-panel variants story 8 - https://github.com/sample-org/web/issues/60
+- web #61: survey panel and sketch-panel variants story 9 - https://github.com/sample-org/web/issues/61
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Wren: iteration 4, Worker safety and review quality (7 issues)
+### Wren: iteration 4, Bridges and inspection quality (7 issues)
 
 Assignee: Wren
 
-This work covers the stories listed below for Worker safety and review quality. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Bridges and inspection quality. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (7):
-- web #62: reflect and workflow review story 0 - https://github.com/sample-org/web/issues/62
-- web #63: reflect and workflow review story 1 - https://github.com/sample-org/web/issues/63
-- web #64: reflect and workflow review story 2 - https://github.com/sample-org/web/issues/64
-- web #65: reflect and workflow review story 3 - https://github.com/sample-org/web/issues/65
-- web #66: troubleshoot, Jev preflight, confidence check story 0 - https://github.com/sample-org/web/issues/66
-- web #67: troubleshoot, Jev preflight, confidence check story 1 - https://github.com/sample-org/web/issues/67
-- web #68: troubleshoot, Jev preflight, confidence check story 2 - https://github.com/sample-org/web/issues/68
+- web #62: mirror and route review story 0 - https://github.com/sample-org/web/issues/62
+- web #63: mirror and route review story 1 - https://github.com/sample-org/web/issues/63
+- web #64: mirror and route review story 2 - https://github.com/sample-org/web/issues/64
+- web #65: mirror and route review story 3 - https://github.com/sample-org/web/issues/65
+- web #66: repair, dock preflight, certainty check story 0 - https://github.com/sample-org/web/issues/66
+- web #67: repair, dock preflight, certainty check story 1 - https://github.com/sample-org/web/issues/67
+- web #68: repair, dock preflight, certainty check story 2 - https://github.com/sample-org/web/issues/68
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-## Sample iteration 4: Platform, Orca and infrastructure
+## Sample iteration 4: Foundations, engines and plumbing
 
-This feature groups the planned work on Platform, Orca and infrastructure. It matters because the team needs one place to see how that work is going.
+This feature groups the planned work on Foundations, engines and plumbing. It matters because the team needs one place to see how that work is going.
 
 34 GitHub issues in this feature (Rhea 16, Ceri 18). Each person has their own task below so time is tracked per person.
 
@@ -177,73 +177,73 @@ Acceptance criteria:
 - Every task below is closed
 - Anything left over is written on its GitHub issue
 
-### Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)
+### Rhea: iteration 4, Foundations, engines and plumbing (16 issues)
 
 Assignee: Rhea Marsh
 
-This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (16):
-- web #69: workspace platform story 0 - https://github.com/sample-org/web/issues/69
-- web #70: workspace platform story 1 - https://github.com/sample-org/web/issues/70
-- web #71: workspace platform story 2 - https://github.com/sample-org/web/issues/71
-- web #72: workspace platform story 3 - https://github.com/sample-org/web/issues/72
-- web #73: workspace platform story 4 - https://github.com/sample-org/web/issues/73
-- web #74: workspace platform story 5 - https://github.com/sample-org/web/issues/74
-- web #75: workspace platform story 6 - https://github.com/sample-org/web/issues/75
-- web #76: workspace platform story 7 - https://github.com/sample-org/web/issues/76
-- web #77: Orca and the IronOrca repo story 0 - https://github.com/sample-org/web/issues/77
-- web #78: Orca and the IronOrca repo story 1 - https://github.com/sample-org/web/issues/78
-- web #79: Orca and the IronOrca repo story 2 - https://github.com/sample-org/web/issues/79
-- web #80: Orca and the IronOrca repo story 3 - https://github.com/sample-org/web/issues/80
-- web #81: Orca and the IronOrca repo story 4 - https://github.com/sample-org/web/issues/81
-- web #82: Orca and the IronOrca repo story 5 - https://github.com/sample-org/web/issues/82
-- web #83: Orca and the IronOrca repo story 6 - https://github.com/sample-org/web/issues/83
-- web #84: Orca and the IronOrca repo story 7 - https://github.com/sample-org/web/issues/84
+- web #69: floor plan base story 0 - https://github.com/sample-org/web/issues/69
+- web #70: floor plan base story 1 - https://github.com/sample-org/web/issues/70
+- web #71: floor plan base story 2 - https://github.com/sample-org/web/issues/71
+- web #72: floor plan base story 3 - https://github.com/sample-org/web/issues/72
+- web #73: floor plan base story 4 - https://github.com/sample-org/web/issues/73
+- web #74: floor plan base story 5 - https://github.com/sample-org/web/issues/74
+- web #75: floor plan base story 6 - https://github.com/sample-org/web/issues/75
+- web #76: floor plan base story 7 - https://github.com/sample-org/web/issues/76
+- web #77: Whale and the Whalepen repo story 0 - https://github.com/sample-org/web/issues/77
+- web #78: Whale and the Whalepen repo story 1 - https://github.com/sample-org/web/issues/78
+- web #79: Whale and the Whalepen repo story 2 - https://github.com/sample-org/web/issues/79
+- web #80: Whale and the Whalepen repo story 3 - https://github.com/sample-org/web/issues/80
+- web #81: Whale and the Whalepen repo story 4 - https://github.com/sample-org/web/issues/81
+- web #82: Whale and the Whalepen repo story 5 - https://github.com/sample-org/web/issues/82
+- web #83: Whale and the Whalepen repo story 6 - https://github.com/sample-org/web/issues/83
+- web #84: Whale and the Whalepen repo story 7 - https://github.com/sample-org/web/issues/84
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)
+### Ceri: iteration 4, Foundations, engines and plumbing (18 issues)
 
 Assignee: Ceri Dunmore
 
-This work covers the stories listed below for Platform, Orca and infrastructure. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Foundations, engines and plumbing. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (18):
-- web #85: upstream monitoring and Orca currency story 0 - https://github.com/sample-org/web/issues/85
-- web #86: upstream monitoring and Orca currency story 1 - https://github.com/sample-org/web/issues/86
-- web #87: upstream monitoring and Orca currency story 2 - https://github.com/sample-org/web/issues/87
-- web #88: upstream monitoring and Orca currency story 3 - https://github.com/sample-org/web/issues/88
-- web #89: upstream monitoring and Orca currency story 4 - https://github.com/sample-org/web/issues/89
-- web #90: upstream monitoring and Orca currency story 5 - https://github.com/sample-org/web/issues/90
-- web #91: upstream monitoring and Orca currency story 6 - https://github.com/sample-org/web/issues/91
-- web #92: upstream monitoring and Orca currency story 7 - https://github.com/sample-org/web/issues/92
-- web #93: upstream monitoring and Orca currency story 8 - https://github.com/sample-org/web/issues/93
-- web #94: Proxmox and the claude-pve wrapper story 0 - https://github.com/sample-org/web/issues/94
-- web #95: Proxmox and the claude-pve wrapper story 1 - https://github.com/sample-org/web/issues/95
-- web #96: Proxmox and the claude-pve wrapper story 2 - https://github.com/sample-org/web/issues/96
-- web #97: Proxmox and the claude-pve wrapper story 3 - https://github.com/sample-org/web/issues/97
-- web #98: Proxmox and the claude-pve wrapper story 4 - https://github.com/sample-org/web/issues/98
-- web #99: Proxmox and the claude-pve wrapper story 5 - https://github.com/sample-org/web/issues/99
-- web #100: Proxmox and the claude-pve wrapper story 6 - https://github.com/sample-org/web/issues/100
-- web #101: Proxmox and the claude-pve wrapper story 7 - https://github.com/sample-org/web/issues/101
-- web #102: Proxmox and the claude-pve wrapper story 8 - https://github.com/sample-org/web/issues/102
+- web #85: upstream watching and whale currency story 0 - https://github.com/sample-org/web/issues/85
+- web #86: upstream watching and whale currency story 1 - https://github.com/sample-org/web/issues/86
+- web #87: upstream watching and whale currency story 2 - https://github.com/sample-org/web/issues/87
+- web #88: upstream watching and whale currency story 3 - https://github.com/sample-org/web/issues/88
+- web #89: upstream watching and whale currency story 4 - https://github.com/sample-org/web/issues/89
+- web #90: upstream watching and whale currency story 5 - https://github.com/sample-org/web/issues/90
+- web #91: upstream watching and whale currency story 6 - https://github.com/sample-org/web/issues/91
+- web #92: upstream watching and whale currency story 7 - https://github.com/sample-org/web/issues/92
+- web #93: upstream watching and whale currency story 8 - https://github.com/sample-org/web/issues/93
+- web #94: Mason and the brick-gate wrapper story 0 - https://github.com/sample-org/web/issues/94
+- web #95: Mason and the brick-gate wrapper story 1 - https://github.com/sample-org/web/issues/95
+- web #96: Mason and the brick-gate wrapper story 2 - https://github.com/sample-org/web/issues/96
+- web #97: Mason and the brick-gate wrapper story 3 - https://github.com/sample-org/web/issues/97
+- web #98: Mason and the brick-gate wrapper story 4 - https://github.com/sample-org/web/issues/98
+- web #99: Mason and the brick-gate wrapper story 5 - https://github.com/sample-org/web/issues/99
+- web #100: Mason and the brick-gate wrapper story 6 - https://github.com/sample-org/web/issues/100
+- web #101: Mason and the brick-gate wrapper story 7 - https://github.com/sample-org/web/issues/101
+- web #102: Mason and the brick-gate wrapper story 8 - https://github.com/sample-org/web/issues/102
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-## Sample iteration 4: Developer tooling, release and harness
+## Sample iteration 4: Workshop tools, shipping and rigging
 
-This feature groups the planned work on Developer tooling, release and harness. It matters because the team needs one place to see how that work is going.
+This feature groups the planned work on Workshop tools, shipping and rigging. It matters because the team needs one place to see how that work is going.
 
 21 GitHub issues in this feature (Rhea 8, Ceri 2, Wren 11). Each person has their own task below so time is tracked per person.
 
@@ -251,74 +251,74 @@ Acceptance criteria:
 - Every task below is closed
 - Anything left over is written on its GitHub issue
 
-### Rhea: iteration 4, Developer tooling, release and harness (8 issues)
+### Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)
 
 Assignee: Rhea Marsh
 
-This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (8):
-- web #103: closeout, worktrees, agent roster, local tooling story 0 - https://github.com/sample-org/web/issues/103
-- web #104: closeout, worktrees, agent roster, local tooling story 1 - https://github.com/sample-org/web/issues/104
-- web #105: closeout, worktrees, agent roster, local tooling story 2 - https://github.com/sample-org/web/issues/105
-- web #106: closeout, worktrees, agent roster, local tooling story 3 - https://github.com/sample-org/web/issues/106
-- web #107: IronFlow repo, CI and harness packaging story 0 - https://github.com/sample-org/web/issues/107
-- web #108: IronFlow repo, CI and harness packaging story 1 - https://github.com/sample-org/web/issues/108
-- web #109: IronFlow repo, CI and harness packaging story 2 - https://github.com/sample-org/web/issues/109
-- web #110: IronFlow repo, CI and harness packaging story 3 - https://github.com/sample-org/web/issues/110
+- web #103: wrap-up, side benches, crew roster, local gear story 0 - https://github.com/sample-org/web/issues/103
+- web #104: wrap-up, side benches, crew roster, local gear story 1 - https://github.com/sample-org/web/issues/104
+- web #105: wrap-up, side benches, crew roster, local gear story 2 - https://github.com/sample-org/web/issues/105
+- web #106: wrap-up, side benches, crew roster, local gear story 3 - https://github.com/sample-org/web/issues/106
+- web #107: Foundry repo, checks and rig packaging story 0 - https://github.com/sample-org/web/issues/107
+- web #108: Foundry repo, checks and rig packaging story 1 - https://github.com/sample-org/web/issues/108
+- web #109: Foundry repo, checks and rig packaging story 2 - https://github.com/sample-org/web/issues/109
+- web #110: Foundry repo, checks and rig packaging story 3 - https://github.com/sample-org/web/issues/110
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Ceri: iteration 4, Developer tooling, release and harness (2 issues)
+### Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)
 
 Assignee: Ceri Dunmore
 
-This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (2):
-- web #111: release process and 6.0.0 leftovers story 0 - https://github.com/sample-org/web/issues/111
-- web #112: release process and 6.0.0 leftovers story 1 - https://github.com/sample-org/web/issues/112
+- web #111: shipping process and old leftovers story 0 - https://github.com/sample-org/web/issues/111
+- web #112: shipping process and old leftovers story 1 - https://github.com/sample-org/web/issues/112
 
 Acceptance criteria:
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Wren: iteration 4, Developer tooling, release and harness (11 issues)
+### Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)
 
 Assignee: Wren
 
-This work covers the stories listed below for Developer tooling, release and harness. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Workshop tools, shipping and rigging. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (11):
-- web #113: eval framework story 0 - https://github.com/sample-org/web/issues/113
-- web #114: eval framework story 1 - https://github.com/sample-org/web/issues/114
-- web #115: eval framework story 2 - https://github.com/sample-org/web/issues/115
-- web #116: eval framework story 3 - https://github.com/sample-org/web/issues/116
-- web #117: eval framework story 4 - https://github.com/sample-org/web/issues/117
-- web #118: eval framework story 5 - https://github.com/sample-org/web/issues/118
-- web #119: eval framework story 6 - https://github.com/sample-org/web/issues/119
-- web #120: eval framework story 7 - https://github.com/sample-org/web/issues/120
-- web #121: eval framework story 8 - https://github.com/sample-org/web/issues/121
-- web #122: eval framework story 9 - https://github.com/sample-org/web/issues/122
-- web #123: eval framework story 10 - https://github.com/sample-org/web/issues/123
+- web #113: scoring framework story 0 - https://github.com/sample-org/web/issues/113
+- web #114: scoring framework story 1 - https://github.com/sample-org/web/issues/114
+- web #115: scoring framework story 2 - https://github.com/sample-org/web/issues/115
+- web #116: scoring framework story 3 - https://github.com/sample-org/web/issues/116
+- web #117: scoring framework story 4 - https://github.com/sample-org/web/issues/117
+- web #118: scoring framework story 5 - https://github.com/sample-org/web/issues/118
+- web #119: scoring framework story 6 - https://github.com/sample-org/web/issues/119
+- web #120: scoring framework story 7 - https://github.com/sample-org/web/issues/120
+- web #121: scoring framework story 8 - https://github.com/sample-org/web/issues/121
+- web #122: scoring framework story 9 - https://github.com/sample-org/web/issues/122
+- web #123: scoring framework story 10 - https://github.com/sample-org/web/issues/123
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-## Sample iteration 4: Company knowledge and reporting
+## Sample iteration 4: Library shelves and summaries
 
-This feature groups the planned work on Company knowledge and reporting. It matters because the team needs one place to see how that work is going.
+This feature groups the planned work on Library shelves and summaries. It matters because the team needs one place to see how that work is going.
 
 6 GitHub issues in this feature (Rhea 5, Ceri 1). Each person has their own task below so time is tracked per person.
 
@@ -326,36 +326,36 @@ Acceptance criteria:
 - Every task below is closed
 - Anything left over is written on its GitHub issue
 
-### Rhea: iteration 4, Company knowledge and reporting (5 issues)
+### Rhea: iteration 4, Library shelves and summaries (5 issues)
 
 Assignee: Rhea Marsh
 
-This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issues (5):
-- web #124: person-facing views story 0 - https://github.com/sample-org/web/issues/124
-- web #125: person-facing views story 1 - https://github.com/sample-org/web/issues/125
-- web #126: person-facing views story 2 - https://github.com/sample-org/web/issues/126
-- web #127: Ironeye reporting story 0 - https://github.com/sample-org/web/issues/127
-- web #128: Ironeye reporting story 1 - https://github.com/sample-org/web/issues/128
+- web #124: visitor-facing views story 0 - https://github.com/sample-org/web/issues/124
+- web #125: visitor-facing views story 1 - https://github.com/sample-org/web/issues/125
+- web #126: visitor-facing views story 2 - https://github.com/sample-org/web/issues/126
+- web #127: Hawkview reporting story 0 - https://github.com/sample-org/web/issues/127
+- web #128: Hawkview reporting story 1 - https://github.com/sample-org/web/issues/128
 
 Acceptance criteria:
 - Each linked issue is finished and closed, or has a short comment saying what is left and why
 - The stories of this task are looked at together before the iteration ends
 - Time for this work is logged on this task
 
-### Ceri: iteration 4, Company knowledge and reporting (1 issue)
+### Ceri: iteration 4, Library shelves and summaries (1 issue)
 
 Assignee: Ceri Dunmore
 
-This work covers the stories listed below for Company knowledge and reporting. It keeps the plan for the iteration moving.
+This work covers the stories listed below for Library shelves and summaries. It keeps the plan for the iteration moving.
 
 All instructions, results and discussion are on the GitHub issues linked below.
 
 GitHub issue (1):
-- web #129: Ironbrain knowledge base story 0 - https://github.com/sample-org/web/issues/129
+- web #129: Cairn knowledge base story 0 - https://github.com/sample-org/web/issues/129
 
 Acceptance criteria:
 - The stories of this task are looked at together before the iteration ends
diff --git a/tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json b/tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
index c3c0a5227..c15c478d6 100644
--- a/tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
+++ b/tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
@@ -12,7 +12,7 @@
     {
       "clickup_id": "task0401",
       "url": "https://app.clickup.com/t/task0401",
-      "name": "Sample iteration 4: Coordinators and watchers",
+      "name": "Sample iteration 4: Lanterns and harbors",
       "parent": null,
       "assignees": [],
       "issues": [],
@@ -21,7 +21,7 @@
     {
       "clickup_id": "task0402",
       "url": "https://app.clickup.com/t/task0402",
-      "name": "Rhea: iteration 4, Coordinators and watchers (16 issues)",
+      "name": "Rhea: iteration 4, Lanterns and harbors (16 issues)",
       "parent": "task0401",
       "assignees": [
         "Rhea Marsh"
@@ -49,7 +49,7 @@
     {
       "clickup_id": "task0403",
       "url": "https://app.clickup.com/t/task0403",
-      "name": "Ceri: iteration 4, Coordinators and watchers (18 issues)",
+      "name": "Ceri: iteration 4, Lanterns and harbors (18 issues)",
       "parent": "task0401",
       "assignees": [
         "Ceri Dunmore"
@@ -79,7 +79,7 @@
     {
       "clickup_id": "task0404",
       "url": "https://app.clickup.com/t/task0404",
-      "name": "Wren: iteration 4, Coordinators and watchers (6 issues)",
+      "name": "Wren: iteration 4, Lanterns and harbors (6 issues)",
       "parent": "task0401",
       "assignees": [
         "Wren"
@@ -97,7 +97,7 @@
     {
       "clickup_id": "task0405",
       "url": "https://app.clickup.com/t/task0405",
-      "name": "Sample iteration 4: Worker safety and review quality",
+      "name": "Sample iteration 4: Bridges and inspection quality",
       "parent": null,
       "assignees": [],
       "issues": [],
@@ -106,7 +106,7 @@
     {
       "clickup_id": "task0406",
       "url": "https://app.clickup.com/t/task0406",
-      "name": "Ceri: iteration 4, Worker safety and review quality (21 issues)",
+      "name": "Ceri: iteration 4, Bridges and inspection quality (21 issues)",
       "parent": "task0405",
       "assignees": [
         "Ceri Dunmore"
@@ -139,7 +139,7 @@
     {
       "clickup_id": "task0407",
       "url": "https://app.clickup.com/t/task0407",
-      "name": "Wren: iteration 4, Worker safety and review quality (7 issues)",
+      "name": "Wren: iteration 4, Bridges and inspection quality (7 issues)",
       "parent": "task0405",
       "assignees": [
         "Wren"
@@ -158,7 +158,7 @@
     {
       "clickup_id": "task0408",
       "url": "https://app.clickup.com/t/task0408",
-      "name": "Sample iteration 4: Platform, Orca and infrastructure",
+      "name": "Sample iteration 4: Foundations, engines and plumbing",
       "parent": null,
       "assignees": [],
       "issues": [],
@@ -167,7 +167,7 @@
     {
       "clickup_id": "task0409",
       "url": "https://app.clickup.com/t/task0409",
-      "name": "Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)",
+      "name": "Rhea: iteration 4, Foundations, engines and plumbing (16 issues)",
       "parent": "task0408",
       "assignees": [
         "Rhea Marsh"
@@ -195,7 +195,7 @@
     {
       "clickup_id": "task0410",
       "url": "https://app.clickup.com/t/task0410",
-      "name": "Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)",
+      "name": "Ceri: iteration 4, Foundations, engines and plumbing (18 issues)",
       "parent": "task0408",
       "assignees": [
         "Ceri Dunmore"
@@ -225,7 +225,7 @@
     {
       "clickup_id": "task0411",
       "url": "https://app.clickup.com/t/task0411",
-      "name": "Sample iteration 4: Developer tooling, release and harness",
+      "name": "Sample iteration 4: Workshop tools, shipping and rigging",
       "parent": null,
       "assignees": [],
       "issues": [],
@@ -234,7 +234,7 @@
     {
       "clickup_id": "task0412",
       "url": "https://app.clickup.com/t/task0412",
-      "name": "Rhea: iteration 4, Developer tooling, release and harness (8 issues)",
+      "name": "Rhea: iteration 4, Workshop tools, shipping and rigging (8 issues)",
       "parent": "task0411",
       "assignees": [
         "Rhea Marsh"
@@ -254,7 +254,7 @@
     {
       "clickup_id": "task0413",
       "url": "https://app.clickup.com/t/task0413",
-      "name": "Ceri: iteration 4, Developer tooling, release and harness (2 issues)",
+      "name": "Ceri: iteration 4, Workshop tools, shipping and rigging (2 issues)",
       "parent": "task0411",
       "assignees": [
         "Ceri Dunmore"
@@ -268,7 +268,7 @@
     {
       "clickup_id": "task0414",
       "url": "https://app.clickup.com/t/task0414",
-      "name": "Wren: iteration 4, Developer tooling, release and harness (11 issues)",
+      "name": "Wren: iteration 4, Workshop tools, shipping and rigging (11 issues)",
       "parent": "task0411",
       "assignees": [
         "Wren"
@@ -291,7 +291,7 @@
     {
       "clickup_id": "task0415",
       "url": "https://app.clickup.com/t/task0415",
-      "name": "Sample iteration 4: Company knowledge and reporting",
+      "name": "Sample iteration 4: Library shelves and summaries",
       "parent": null,
       "assignees": [],
       "issues": [],
@@ -300,7 +300,7 @@
     {
       "clickup_id": "task0416",
       "url": "https://app.clickup.com/t/task0416",
-      "name": "Rhea: iteration 4, Company knowledge and reporting (5 issues)",
+      "name": "Rhea: iteration 4, Library shelves and summaries (5 issues)",
       "parent": "task0415",
       "assignees": [
         "Rhea Marsh"
@@ -317,7 +317,7 @@
     {
       "clickup_id": "task0417",
       "url": "https://app.clickup.com/t/task0417",
-      "name": "Ceri: iteration 4, Company knowledge and reporting (1 issues)",
+      "name": "Ceri: iteration 4, Library shelves and summaries (1 issues)",
       "parent": "task0415",
       "assignees": [
         "Ceri Dunmore"
diff --git a/tests/skills/iteration_clickup/test_derive.py b/tests/skills/iteration_clickup/test_derive.py
index aade67c15..9f6a55f6c 100644
--- a/tests/skills/iteration_clickup/test_derive.py
+++ b/tests/skills/iteration_clickup/test_derive.py
@@ -35,8 +35,8 @@ DUE = 1_797_760_800_000
 LISTING = ("GET", "/team/{workspace_id}/task")
 FEATURE = ["feature", "coordinators"]
 TASK = ["task", "coordinators", "rhea"]
-FEATURE_NAME = "Sample iteration 4: Coordinators and watchers"
-TASK_NAME = "Rhea: iteration 4, Coordinators and watchers (16 issues)"
+FEATURE_NAME = "Sample iteration 4: Lanterns and harbors"
+TASK_NAME = "Rhea: iteration 4, Lanterns and harbors (16 issues)"
 LINE = journal.recovery_line(TEAM, OWN_KEY, "task", "coordinators", "rhea")
 LIVE_REF = f"{WEB}#1"
 
@@ -281,7 +281,7 @@ def test_an_item_holds_its_fields_its_fixed_lines_and_no_mapping_yet(
     assert task["fixed"]["recovery_line"] == LINE
     assert task["fixed"]["issue_count"] == 16
     assert task["fixed"]["issue_lines"][0] == (
-        "- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1"
+        "- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1"
     )
     assert feature["fixed"]["recovery_line"] == journal.recovery_line(
         TEAM, OWN_KEY, "feature", "coordinators", None
diff --git a/tests/skills/iteration_clickup/test_item_templates.py b/tests/skills/iteration_clickup/test_item_templates.py
index 69b064535..f6bb33107 100644
--- a/tests/skills/iteration_clickup/test_item_templates.py
+++ b/tests/skills/iteration_clickup/test_item_templates.py
@@ -21,7 +21,7 @@ TEMPLATES = SKILL / "templates" / "build"
 SUBTASK = (TEMPLATES / "item-subtask.md").read_text(encoding="utf-8")
 PARENT = (TEMPLATES / "item-parent.md").read_text(encoding="utf-8")
 DUE = "15 January 2027 at 10:00 UTC"
-HEAD = "Sample iteration 9: Coordinators and watchers"
+HEAD = "Sample iteration 9: Lanterns and harbors"
 SYNC_PREFIX = 'Sync reference: ["sample", "sample-iteration-9", '
 TIME_LINE = "- Time for this work is logged on this task"
 
@@ -61,7 +61,7 @@ WEB12 = story("other-org/web#12", "Remove the old banner")
 def task(person_id, person, stories):
     return {
         "key": ["task", "coordinators", person_id],
-        "feature": "Coordinators and watchers",
+        "feature": "Lanterns and harbors",
         "person": person,
         "parent": HEAD,
         "stories": stories,
@@ -70,7 +70,7 @@ def task(person_id, person, stories):
 
 FEATURE_ITEM = {
     "key": ["feature", "coordinators"],
-    "feature": "Coordinators and watchers",
+    "feature": "Lanterns and harbors",
     "stories": [API7, API30, WEB2],
     "person_counts": [["Ada", 2], ["Ben", 1]],
 }
@@ -100,7 +100,7 @@ CY_BLOCK = {
 # One case per golden: (golden file, template, item, block, the value each marker takes, written out by hand).
 SHARED = {
     "ITERATION": "iteration 9",
-    "FEATURE": "Coordinators and watchers",
+    "FEATURE": "Lanterns and harbors",
     "STATUS": "to do",
     "PRIORITY": "high",
     "DEPARTMENT": "AI",
@@ -322,10 +322,8 @@ def test_name_and_description_are_line_one_and_line_five_onward(case):
 
 def test_the_name_lines_follow_the_two_patterns_of_the_team_file():
     assert run("feature")["name"] == HEAD
-    assert run("one")["name"] == "Ada: iteration 9, Coordinators and watchers (1 issue)"
-    assert (
-        run("many")["name"] == "Ben: iteration 9, Coordinators and watchers (4 issues)"
-    )
+    assert run("one")["name"] == "Ada: iteration 9, Lanterns and harbors (1 issue)"
+    assert run("many")["name"] == "Ben: iteration 9, Lanterns and harbors (4 issues)"
 
 
 # --------------------------------------------------------------------------- the Sync reference paragraph
@@ -388,7 +386,7 @@ def test_the_iteration_title_is_used_with_its_first_letter_in_lower_case():
     assert run("many", facts=facts)["name"].startswith("Ben: iteration 9, ")
     assert run("feature", facts=dict(FACTS, iteration_title="iteration 9"))[
         "name"
-    ].endswith("iteration 9: Coordinators and watchers")
+    ].endswith("iteration 9: Lanterns and harbors")
 
 
 def test_a_value_that_looks_like_a_marker_is_never_filled_a_second_time():
diff --git a/tests/skills/iteration_clickup/test_rollover_rules.py b/tests/skills/iteration_clickup/test_rollover_rules.py
index d6318c2f2..606f5eb75 100644
--- a/tests/skills/iteration_clickup/test_rollover_rules.py
+++ b/tests/skills/iteration_clickup/test_rollover_rules.py
@@ -686,7 +686,7 @@ def test_an_item_closed_by_hand_gets_already_correct_and_no_status_write():
     closed = {"task0004": live("task0004", [ALICE], word="Done by hand", kind="done")}
     # a marker of this iteration, of either kind, means the comment is there: nothing is left to write
     for kind in ("close", "comment"):
-        marker = f"IronbellyOrg done.\nSync record: {KEY} {kind} task0004"
+        marker = f"Sample-org done.\nSync record: {KEY} {kind} task0004"
         result = lone_item(
             {ref(1): gh("closed", "completed")},
             closed,
diff --git a/tests/skills/iteration_clickup/test_texts.py b/tests/skills/iteration_clickup/test_texts.py
index a315817ee..09d878d2a 100644
--- a/tests/skills/iteration_clickup/test_texts.py
+++ b/tests/skills/iteration_clickup/test_texts.py
@@ -59,25 +59,25 @@ def make_desired():
         "items": [
             {
                 "key": FEATURE,
-                "name": "Sample iteration 9: Coordinators and watchers",
-                "feature": "Coordinators and watchers",
+                "name": "Sample iteration 9: Lanterns and harbors",
+                "feature": "Lanterns and harbors",
                 "stories": [API7, API30, WEB2],
                 "person_counts": [["Ada", 2], ["Ben", 1]],
             },
             {
                 "key": ADA,
-                "name": "Ada: iteration 9, Coordinators and watchers (2 issues)",
-                "feature": "Coordinators and watchers",
+                "name": "Ada: iteration 9, Lanterns and harbors (2 issues)",
+                "feature": "Lanterns and harbors",
                 "person": "Ada",
-                "parent": "Sample iteration 9: Coordinators and watchers",
+                "parent": "Sample iteration 9: Lanterns and harbors",
                 "stories": [API7, API30],
             },
             {
                 "key": BEN,
-                "name": "Ben: iteration 9, Coordinators and watchers (1 issue)",
-                "feature": "Coordinators and watchers",
+                "name": "Ben: iteration 9, Lanterns and harbors (1 issue)",
+                "feature": "Lanterns and harbors",
                 "person": "Ben",
-                "parent": "Sample iteration 9: Coordinators and watchers",
+                "parent": "Sample iteration 9: Lanterns and harbors",
                 "stories": [WEB2],
             },
         ],
@@ -161,7 +161,7 @@ def test_make_stub_has_the_first_line_and_one_block_per_item_key_in_order():
     )
     assert lines[1:5] == [
         '## ["feature", "coordinators"]',
-        "<!-- item: Sample iteration 9: Coordinators and watchers -->",
+        "<!-- item: Sample iteration 9: Lanterns and harbors -->",
         "{{RF_PLACEHOLDER:what_why}}",
         "{{RF_PLACEHOLDER:acceptance}}",
     ]
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T23.AC5 at=tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json:256 anchor="no real id, name, login or url is copied into the repository" chk=y,y,n,y family=real-names-in-fixtures fix=rename the story-group names, repository names and feature names in the fixtures to made-up words consistently (planning shape copy, scrubbed preview json and md, golden, receipts and handoff fixtures, tests) and correct deviations.md covers="no real id, name, login or url is copied into the repository" first=A1 origin=new: the product and feature names Jev preflight, IronOrca, claude-pve, Ironeye, Ironbrain, IronFlow repo and the Iteration 4 feature names are the real Iteration 4 preview's own wording and are in the scrubbed fixtures; the id scan checks digits only; deviations.md:182 says every name was replaced. (parent Read-back: the quoted words are byte-present in the plan Constraints; the same strings are also in tracked docs and in I-1's recorded shape file at the start, but the cap is lifted by covers= so the finding stands as blocking.)
Saved-probe re-check hit locations (may be empty): tests/skills/iteration_clickup/test_request_parity.py:1 (a C-0 file, left alone)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
