---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildIncrementI1-20261212-053710
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Build increment I-1 (Plan to the approval brief) of the iteration planning skill

Source: ./source.md
Goal: A replay of a recorded team and iteration reaches `approval-brief.md` with every check green and a PASS plan review, through a registered `/sc:iteration-plan` command, its router skill, its driver script, its worker agent and guard, and its tests, and nothing in the increment writes to GitHub.

## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.

## Phase 1: Config, data files and shared library

## Task 1: Create the closed data files

Create these files under `<skill>/data/`, each valid JSON written from design section 9 ("Data files") and the sections it names: `vocabulary.json` (every closed value list: ruling kinds including the four of section 7.1, the two of section 7.2 and `move`; write kinds; card fields; reasons; the four finding categories; theme-to-feature reasons `listed`, `meaning`, `none`, `approver-choice`; and `unbuilt_waves`, the list 8, 11, 12 that `intake` turns into record lines), `thresholds.json` (`quiet_seconds` 90, `worker_deadline_minutes` 20, batch 14, slice 24, `overlap_title_words` 3, the watcher limits 80 warn and 100 stop per login, and for the brief only 1 start per cycle and 50 per 24 hours), `error-codes.json` (all 37 codes of design section 12 with wave, when, effect and exit code; the router and `refs/errors.md` must later equal it both ways), `tsv-schemas.json` (columns and closed values of every run-folder TSV that I-1 writes, including `rulings.tsv`, `approvals.tsv` with its channel and relay columns, `apply-plan.tsv` with the fourteen columns of the `plan-writes` row of design section 8, and `workers.tsv`; the `apply-journal.tsv` schema is not built in I-1), `qa-reads.json` (the live reads and the run files each review target needs, for the `links` and `plan` targets only, from the "Reads per target" table of design section 8), and `release-pieces.json` (Status words, refused Status words, Pipeline levels, launch routes, the watcher's nine skip words plus this skill's own `blocked`, per-story write order, and the closed Pipeline reasons `pipeline-ruling`, `needs-plan-approval`, `bug`, `complex-or-large-feature`, `feature`, `facts-unreadable`; values copied from `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` and `src/superclaude/cli/issue_watch/predicates.py`, read as text, never imported). Do not create `data/witnesses/` (increment I-3).

Acceptance criteria:
- Each of the six files loads with `json.load`; `error-codes.json` has exactly 37 distinct `E-ITER-` codes including `E-ITER-WATCH-NOT-READY` and `E-ITER-NO-REVIEW-ENGINE`; `vocabulary.json` holds `unbuilt_waves` equal to 8, 11, 12.
- `thresholds.json` holds the numbers named above and no capacity, weight or model setting.
- `release-pieces.json` Status, Pipeline and skip-word lists equal the constants of the two repository files named above when compared as text (the comparison test itself is Task 22).

## Task 2: Build the config loader and the example team file

Depends on: Task 1

Create `<skill>/scripts/lib/config.py` (pure, standard library only) and `<skill>/templates/team.example.json`, and `tests/skills/iteration_plan/__init__.py` plus `test_config.py`. Implement design section 6 in full: closed keys with the key path in every `E-ITER-CONFIG-INVALID` refusal, the 64 KB regular-file limit, the pointer file of DV8 followed one level only (`{"schema": "iteration-plan-pointer/1", "config_path": ...}`, absolute or `~/`-led path, a pointer chain, an extra key or a relative path refused, a missing target is `E-ITER-CONFIG-MISSING`), no built-in defaults (a missing file is `E-ITER-CONFIG-MISSING`), the `writer` who must be the approver, the `release` object required when any repository has `watched: true`, `release.status_word` limited to its six words, the `features` and `tasks` fields (a feature id `other` refused, a theme in two features refused, two (feature id, person id) pairs with the same joined task id refused, including the fixed `other`), `launch`, `watched`, `branch_issue_pattern`, `clickup_skill` and `publish_skill` (pattern or `none`; defaults held in one constant in this file), `publish_monitor` (integer 0 to 3, default 3), `run_root`, and `writes` with both link kinds defaulting to `false`. Until increment I-3 a config that switches a blocked-by kind on is `E-ITER-CONFIG-INVALID`. The shipped example is a placeholder refused as shipped; the sample in design section 6 becomes a test fixture at `tests/skills/iteration_plan/fixtures/team-sample.json`.

Acceptance criteria:
- `test_config.py` passes with a refusal case beside a passing case for every rule listed above, including the example refused as shipped, a `writer` who is not the approver, a watched repository with no `release` object, `release.status_word` outside its six words, the pointer cases, `other` as a feature id, a theme in two features, the colliding task ids (`a-b` with `c` against `a` with `b-c`), `clickup_skill` and `publish_skill` outside their pattern beside `none` and the default, and `publish_monitor` of 4, -1 and `"3"` beside 0 and 3.
- A config with `writes` switching `blocked-by` or `blocked-by-remove` to `true` is refused with `E-ITER-CONFIG-INVALID`.
- `grep` of the module and of `templates/team.example.json` finds no real login, organization, repository or branch name.

## Task 3: Build the key, table, render and branch-role modules

Depends on: Task 1

Create `<skill>/scripts/lib/keys.py` (the only code that builds or parses `<KEY>-<number>` display keys and issue identities by repository node id and number, design section 7 "Identity"), `<skill>/scripts/lib/tables.py` (the only TSV reader and writer, driven by `data/tsv-schemas.json`, closed values enforced, [REQ 8.4]), `<skill>/scripts/lib/render.py` (owner-facing names and times from the configured time zone with a label, never a bare issue number, no em dashes; [REQ 8.5]) and `<skill>/scripts/lib/branches.py` (branch roles `daily`, `staging`, `release` resolved from a repository identity file, else the config `branches` map which is refused once an identity file exists, else an approver ruling; the live default branch never resolves a role; design D10 and [REQ 4.6, 4.7]). Create `test_keys.py` and `test_branches.py`.

Acceptance criteria:
- `test_keys.py` shows a key never resolves against another repository, a bare number is refused, and a display key never selects an API target.
- `test_branches.py` shows a role never comes from the live default branch, a config map is refused once an identity file exists, and an unresolved role yields the signal for the `E-ITER-ROLE-UNRESOLVED` wait with the default branch shown as a fact only.
- `tables.py` rejects a row with a value outside a closed list and a file whose header differs from `tsv-schemas.json`; `render.py` has a function that rejects an em dash and a bare issue number, which `test_render_status.py` exercises in Task 26.

## Task 4: Build the run-state module

Depends on: Task 1, Task 3

Create `<skill>/scripts/lib/state.py` and `test_state.py`: the run folder `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/` with `slug()` for safe paths, the exclusive `run.lock` (`E-ITER-RUN-LOCKED`, moved only by `--take-over`, released only by `status --final`), SHA-256 input and output hashes per wave, hashed receipts that `state.json` is rebuilt from, the generation counter, one `ends_<wave>()` per wave, stale-wave detection for `--resume`, `backup/before-<verb>-<n>/` copies, `E-ITER-OVERWRITE-REFUSED` for a worker-started file overwritten without `--rebuild`, the install-folder hash record and check of design section 8 ("Install-folder hashes": the skill's `scripts/`, `data/` and `templates/`, the chosen agent copy, the guard script and the config file; a difference stops the run and every later verb refuses; `--amend-config` resets the config baseline), and the unbuilt-wave rule (`ends_8()`, `ends_11()` and `ends_12()` hold only with the line `wave <n> not built in this version` in `record.md`). The input list of wave 9 includes `apply-plan.tsv`, so a later change to that file marks wave 9 and wave 10 stale (the plan review's candidate holds it, design section 10); `live` and `plan-writes` are registered under wave 10 for their own end checks. The plan hash of design section 10 covers an empty `handoff/` folder.

Acceptance criteria:
- `test_state.py` covers staleness and wave end checks, the lock and take-over, backups, safe paths, `quiet` timing from `thresholds.json`, the install-folder hash stop (changed script, agent copy, guard script or config file each stop the run with `E-ITER-OVERWRITE-REFUSED` and every later verb refuses; `--amend-config` resets the config baseline), the removal of a wave's pointers and bindings at its end, and the unbuilt-wave line making `ends_11()` hold.
- A changed `apply-plan.tsv` marks wave 9 and wave 10 stale and leaves waves 0 to 8 current; a resumed run recomputes hashes and continues at the first unfinished or stale wave.

## Task 5: Build the GitHub read module and the fake `gh`

Depends on: Task 3

Create `<skill>/scripts/lib/gh.py` with read calls only: every call carries `--repo <configured repo>` or the configured organization and Project number, three read tries then `E-ITER-GH-READ` (exit 3), no token ever printed, no Orca call, and an injectable fake transport. It has no write call of any kind. Create `tests/skills/iteration_plan/conftest.py` with the fake `gh` transport and recorded-fixture loader (fixtures in `tests/skills/iteration_plan/fixtures/recorded/`, each with a provenance line and scrubbed of tokens and real names), and `test_gh.py`.

Acceptance criteria:
- `test_gh.py` shows every repository call carries `--repo <config repo>`, every Project call carries the configured organization and Project number, and the test denies a bare `gh pr`, `gh issue` and `gh repo set-default` and any host or repository other than the configured one.
- A read that fails three times raises `E-ITER-GH-READ` and nothing is written; a scan of `gh.py` finds no `POST`, `PATCH`, `PUT`, `DELETE` or issue-field mutation.
- The fake transport is the only transport any test in `tests/skills/iteration_plan/` uses by default.

## Task 6: Build the rulings module

Depends on: Task 1, Task 3, Task 4

Create `<skill>/scripts/lib/rulings.py` (append-only `rulings.tsv`) and `test_rulings.py`. Implement [REQ 7.9] and design sections 7.1 and 7.2: every kind in `data/vocabulary.json`, approver-only kinds recorded only with the approver's quoted words and `--by` checked against the config (`E-ITER-RULING-INVALID`, exit 4 for a missing approver quote), the four kinds `pipeline` (Worktree, Full or Full Submit, never `None`), `release-status` (backlog, research, spec, plan, debug, ready), `launch` (watcher or manual) and `assignee-remove` (a login assigned to the issue its key names), the two kinds `feature` (a configured feature id or `other`, reason `approver-choice`) and `task-merge` (a host task id the brief proposed, reason `small-task`), the `move` kind as a valid approver-only ruling that is only recorded (its Iteration row and addendum are I-3), the retired `assignee-keep` refused, `goal` keyed by person id, and `config-change` rulings. A ruling changes the plan hash and marks its dependent waves stale (a `feature` or `task-merge` ruling resumes at wave 7).

Acceptance criteria:
- `test_rulings.py` shows each kind refusing a value outside its list (a `pipeline` ruling of `None`, an `assignee-remove` naming a login not assigned to that issue, a `feature` ruling naming no configured feature, a `task-merge` ruling naming a host the brief did not propose), a missing approver quote refused, and `assignee-keep` refused; each beside a passing case; a `move` ruling is accepted and recorded.
- Appending a ruling changes the plan hash computed by `state.py`; rulings are never rewritten in place.

## Phase 2: The driver, intake and snapshot waves

## Task 7: Build the driver core

Depends on: Task 4, Task 5, Task 6

Create `<skill>/scripts/iterplan.py`: one argparse program with a verb per mechanical step, exit codes 0 to 5 as design section 8, one `ITERPLAN <verb> <status> key=value ...` line per verb, logging to `record.md`, a hashed receipt per verb, holding the run lock for every verb after `intake`, `--rebuild` backups, and the shared verbs `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list`, and `quiet <file>` (still for 90 seconds or the 20-minute deadline passed, thresholds from `data/thresholds.json`). Each later verb task registers its verb in this file. Create `test_shared_code_import.py`.

Acceptance criteria:
- `test_shared_code_import.py` runs the driver by the `uv run --no-project python` form from a different working directory and shows `scripts/lib/` imports resolve.
- Every verb prints exactly one `ITERPLAN` line, a verb outside the I-1 set exits 2 saying it is not built in this version, and a verb run without holding the lock exits 4 with `E-ITER-RUN-LOCKED`.
- `ruling add` and `ruling list` work against a temporary run folder and are covered by `test_rulings.py` cases added in this task.

## Task 8: Build the intake verb (wave 0)

Depends on: Task 2, Task 3, Task 7

Register `intake [--config P] [--iteration "T"]` and `intake --amend` in `iterplan.py` and create `<skill>/templates/record.md` (class A, stub-first, first line `Status: incomplete`) and `tests/skills/iteration_plan/test_intake.py`. Implement design section 5 wave 0, section 6 and section 11.2: validate the config, check the `gh` login against the `writer` (`E-ITER-WRITER`), repositories and the Project live (`E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`), pick the next Iteration by start date when none is given, resolve branch roles through `lib/branches.py`, for each watched repository resolve the `release` names live by name (trigger label exists, Status and Pipeline fields and options, the `Approved` field and option) and record the watcher facts and the approver rule `yes`, `no` or `unknown` per repository, check that the shared review engine runs (`superclaude --version` exits 0 and `superclaude review --help` lists `merge`, `ledger` and `fixcheck`, else `E-ITER-NO-REVIEW-ENGINE`), write `facts.json` (both config paths and the team file hash), copy the team file to `config.lock.json`, create the run folder and exclusive lock, record the models in `record.md`, and write into `record.md` one line `wave <n> not built in this version` for each wave in `unbuilt_waves` of `data/vocabulary.json` (8, 11 and 12). `--amend` records each changed key as a `config-change` ruling and marks stale only the waves that key feeds, as design section 6 lists.

Acceptance criteria:
- `test_intake.py` uses the fake `gh` and a fake `superclaude` command and shows: a clean intake exits 0 and leaves a lock, `facts.json`, `config.lock.json` and a stub `record.md` that carries the three unbuilt-wave lines, so `ends_8()`, `ends_11()` and `ends_12()` hold on a real run; a writer mismatch exits 4 with `E-ITER-WRITER`; a missing review engine exits 2 with `E-ITER-NO-REVIEW-ENGINE`; an unresolved branch role ends in the exit-5 wait; a missing trigger label makes that repository not watcher-ready; the approver rule is `yes`, `no` and `unknown` in the three corresponding fixtures.
- `intake --amend` marks wave 10 onward stale for a `release` change and wave 13 only for a `clickup_skill` change.
- The intake output contains no token and no un-scrubbed real name.

## Task 9: Build the snapshot verbs (wave 1)

Depends on: Task 5, Task 7

Register `pull`, `carryover` and `ongoing` in `iterplan.py` ([REQ 3.1] wave 1 and [REQ 7.5]): `pull` takes a paged snapshot that counts as current only when a second live count agrees (`E-ITER-SNAPSHOT-COUNT`) and writes `keys.tsv`; `pull --refresh` is not built. `carryover` lists the open issues of the ending iteration with what each still needs; for an issue carrying `/sc:closeout`'s not-done note (the comment marked `<!-- sc:closeout pr=<n> verdict=not_done -->`, template `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`) it copies the "What remains" list and the "Why" into `carryover.tsv` and marks "needs status note: no". `ongoing` lists picked-up work (assignees, pull requests, and remote branches matching `branch_issue_pattern` from the config or the repository identity file; with none, no branch names are read). Create `test_pull_and_refresh.py` (snapshot counts and carry-over only) and `test_ongoing_live.py` (exact issue-number matching; any branch string in a fixture is built from the fixture config's pattern, never typed).

Acceptance criteria:
- `test_pull_and_refresh.py` shows a snapshot whose second count differs fails with `E-ITER-SNAPSHOT-COUNT`, `carryover` copies the remaining list and reason of a not-done note and marks "needs status note: no", beside an issue with no note and one whose marker names another verdict.
- `test_ongoing_live.py` shows issue number 12 does not match a branch built for issue number 123 and does match one built for 12 from the configured pattern, and that with no pattern no branch is read.
- `ends_1()` holds only when `keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the snapshot count agrees.

## Phase 3: The worker agent, its guard and the worker verb

## Task 10: Build the worker guard hook and its install line

Depends on: Task 1

Create `src/superclaude/hooks/scripts/iterplan-worker-guard.sh` (executable) by design section 8 ("Edit is confined by a guard", pointer files and bindings), modeled on `src/superclaude/hooks/scripts/estimate-agent-guard.sh`: a `PreToolUse` guard for `Read|Grep|Glob|Edit` that reads the worker's pointer file from `~/.local/state/superclaude/iteration-plan/pointers/`, binds a worker's `agent_id` to one pointer by an exclusive-create `.binding` file on a first call that is a Read of the prompt file, resolves every path (symlinks followed, `..` refused), allows `Edit` only on that worker's own existing stub while its first line is `Status: incomplete`, allows `Read`, `Grep` and `Glob` only on the files its pointer lists and under the skill's own `templates/` and `data/`, refuses secret-named files and credential folders with the lists `SECRET_GLOBS` (with the added `credentials` and `secrets` names), `EXCLUDED_DIRS` and `SECRET_DIRS` copied from the estimator guard, fails closed with exit 2 when the pointer, the binding, `jq`, GNU `realpath`, `find` or `timeout` is missing, and appends one line per decision to `guard/<worker id>.log` in the run folder. Add `"iterplan-worker-guard.sh"` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` (the list is read by `_copy_scripts` at the loop over `_FRESHNESS_SCRIPTS` and by the `verify-sync` target of the Makefile) and add the name to the seeded script list of `tests/cli/test_install_hooks.py` beside `estimate-agent-guard.sh`. Create `tests/hooks/test_iterplan_worker_guard.py` and `tests/hooks/test_iterplan_guard_lists.py`.

Acceptance criteria:
- `test_iterplan_worker_guard.py` runs the real script on JSON payloads against a fixture run folder: an `Edit` of the skill's `scripts/lib/gh.py`, of the config file, of another worker's stub, of a `..` path and of a symlink leaving the run folder are each refused, while an `Edit` of the worker's own stub passes; a missing pointer refuses every call; also refused, each beside a passing case: a first call that is not a Read of the prompt file, a second `agent_id` binding to a bound pointer, two pointers naming one prompt file, a `Grep` with no `path`, a Read of the pointer folder, a Read of a secret-named file, a Read of an unlisted run file, an `Edit` of a stub whose first line is `Status: complete`.
- `test_iterplan_guard_lists.py` compares, as text, the block defining `SECRET_GLOBS`, `EXCLUDED_DIRS` and `SECRET_DIRS` in the new guard with the estimator guard's (the estimator guard and its tests stay unchanged), and a copy of the new guard with one entry removed fails it.
- `make verify-sync` still passes its `_FRESHNESS_SCRIPTS` check, and `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py` pass.

## Task 11: Create the worker agent and its registration pins

Depends on: Task 10

Create `src/superclaude/agents/iterplan-worker.md`: frontmatter `tools: Read, Grep, Glob, Edit` only, no `permissionMode` line, one `model:` line, a `maxTurns` budget, and exactly one `PreToolUse` hook (matcher `Read|Grep|Glob|Edit`, command `~/.claude/hooks/iterplan-worker-guard.sh`, `onFailure: block`), laid out like `src/superclaude/agents/issue-estimator.md`; a body that serves the five prompt kinds (card, merge, links, re-check, qa; it says the re-check kind has no template in this version, its template arrives with wave R), wraps issue text as untrusted data and says the worker fills only its own stub with `Edit` and creates no file (design D8, DV4, DV7 and section 8). Choose the `model:` value the design leaves open, from `tests/skills/test_model_alias_policy.py` (its `ISSUE_WORKER_PINS` at the top and the every-agent-states-one-`model:` test): use an alias or gateway id that test accepts, and add a row to `ISSUE_WORKER_PINS` only if a tier is pinned. Add the body pin for `iterplan-worker` to `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` (that test requires a pin for every agent file; the design notes a pin change needs the yes of the owner of issue 769, so record this pin as a review item for the maintainers in the pull request). Register the agent in `src/superclaude/agents/README.md`, `docs/developer-guide/agent-dispositions.md` (one row, update the counts), `docs/user-guide/agents.md` (beside the `issue-judge-*` agents) and, when a tier is pinned, `docs/reference/model-aliases.md`. Create no copy under `plugins/superclaude/agents/`. Then run `make sync-dev`.

Acceptance criteria:
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_model_alias_policy.py` passes with the new agent present, and the file lists exactly the four tools and the hook block.
- The agent file is not in `RETIRED_AGENTS` of `src/superclaude/cli/install_retired_data.py`, and `iterplan-worker` appears in the four docs named above.
- The reviewer notes for the pull request list the body pin as needing the issue 769 owner's approval.

## Task 12: Build the worker verb and its guard preflight

Depends on: Task 4, Task 7, Task 10, Task 11

Register `worker --stub <file> --id <worker id>` and `worker --take-over` in `iterplan.py` and create `tests/skills/iteration_plan/test_worker_preflight.py`. Implement design section 8: the preflight, modeled on `preflight()` and `declares_guard()` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, takes `--root` and checks (a) the installed guard script is an executable file, (b) `jq`, GNU `realpath` accepting `-m`, `find` and `timeout` are on the PATH, (c) the agent copy Claude Code would use is the user-level file when the checkout has no project copy, or a project copy byte-identical to the user-level file or to the shipped source copy in a checkout of this project (a plugin-only copy, a differing project copy and no copy are stops), and (d) that copy's frontmatter lists exactly the four tools, no extra or duplicate key, no `permissionMode`, `mcpServers` or `skills`, and a `hooks` block equal line by line to the shipped one. It writes nothing and returns whether workers may run, which copy would serve them and the cause when not. The home folder it reads is taken from the `HOME` environment variable so that a test can point it at a temporary home. Before the first pointer file of each worker wave (waves 2, 3, 4 and 9) the verb runs it; a refusal stops the wave with `E-ITER-WORKER-STALLED` (exit 4). The verb writes each worker's pointer file (run id, wave, run folder, stub paths, prompt file, input files, skill base), removes the previous pointer and binding of a replaced stub, records the driver-written file hashes and the install-folder hashes at wave start, and implements the wave-end filled-stub check (every byte outside the fill markers `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` unchanged; a foreign or new run file stops the wave with `E-ITER-OVERWRITE-REFUSED` and restores the file from `backup/before-<verb>-<n>/`; a worker whose calls left no line in `guard/<worker id>.log` fails the wave). `--take-over` restubs and moves the lock.

Acceptance criteria:
- `test_worker_preflight.py` shows each stop starting no worker and naming its cause, each beside a passing case: guard script absent, not executable, `jq` absent, a project copy that differs from the user-level file, a plugin-only copy, a copy with `Bash` added, a copy with `Write` added, a copy with the hook block removed, a copy with `permissionMode` added; and a user-level copy with no project copy and a byte-identical project copy both pass.
- A filled stub whose text outside the fill markers changed fails the check; a stub still holding a fill marker is a failed job, replaced once, then `E-ITER-WORKER-STALLED`.
- Pointer and binding files are removed at the wave's end, and a test points `HOME` at a temporary folder holding an installed guard and agent copy and gets a passing preflight.

## Phase 4: Cards, themes and cross-issue analysis (waves 2 to 4)

## Task 13: Build the card wave

Depends on: Task 3, Task 9, Task 12

Register `prepare` and `check cards` in `iterplan.py`; create `<skill>/templates/card-file.md` (class A, stub-first) and `<skill>/templates/prompts/prompt-card.md` (class P, marker `@@NAME@@`, no heartbeat step per DV7, issue text wrapped as untrusted data). `prepare` writes issue input files `inputs/<KEY>.md` (it reads `keys.tsv` from Task 9), batches of at most 14, card stubs `cards/batch-<nn>.md` with their hashes and the card prompts, one worker stub per batch through the `worker` verb. `check cards` checks card fields, keys, areas, capabilities, open questions and gates per [REQ 5.2] and design D6 (a worker answer that reaches an owner hold, permission, spend or removal is refused), flips the stub's first line only after `quiet` exits 0, and ends wave 2 (`ends_2()`). Start `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` with the card cases.

Acceptance criteria:
- The test file shows a valid card batch passes and each of these fails: a card naming a tag outside `capability_tags`, an area with no owner, a key that resolves to another repository, a worker answer to a gated question, a filled stub changed outside its markers, a missing file, and a file still a stub.
- `prepare` refuses a prompt with an `@@` left, and a batch has at most 14 issues.
- Templates carry only their class's marker and no hard-coded name.

## Task 14: Build the theme wave with features

Depends on: Task 13

Extend `iterplan.py` with `prepare merge` and `check buckets`; create `<skill>/templates/buckets.md` (class A) and `<skill>/templates/prompts/prompt-merge.md` (class P, mode `merge` only; mode `place` is wave R and not built). `prepare merge` pastes the config's `features` (id, name, meaning, listed themes) into the merge prompt and the `buckets.md` stub. Implement design section 7.2 ("Each theme gets one feature"): each theme carries a closed `feature` (a configured id or `other`) and `feature_reason` (`listed` with no worker choice, `meaning` with one line of evidence, `none`). `check buckets` fails unless every issue is in one theme, every theme has exactly one feature, a listed theme has its listed feature with the reason `listed`, every reason is from the closed list, a `meaning` reason carries evidence, a theme is in `other` exactly when its reason is `none`, dependency lines parse by the grammar of [REQ 5.6] (kinds `hard`, `partial`, `conditional`, `completion`, `after-state`, `planned-order`, each with evidence), there is no cycle (`E-ITER-CYCLE`) and no theme exceeds the size limit (`E-ITER-THEME-TOO-LARGE`, not a stop). Extend `test_checks_cards_buckets_links.py`.

Acceptance criteria:
- The tests show each rule above failing beside a passing case: a theme with no feature or two, a listed theme in another feature, a reason outside the list, a `meaning` reason with no evidence, a theme in `other` whose reason is not `none`, an unparsable dependency line, a cycle, an oversized theme.
- The merge prompt contains every configured feature's id, name, meaning and listed themes and no `@@` marker.
- `ends_3()` holds only after `check buckets` exits 0 and the file is quiet.

## Task 15: Build the cross-issue analysis wave

Depends on: Task 14

Extend `iterplan.py` with `pairs`, `check links` and `apply links [--dry-run]` ([REQ 7.5], design wave 4); create `<skill>/templates/links-report.md` (class A) and `<skill>/templates/prompts/prompt-links.md` (class P). `pairs` produces candidate pairs and slices of whole themes (slice size 24 and `overlap_title_words` 3 from `thresholds.json`), or records a `no-pairs` line; link workers fill one `plan/links/links-<nn>.md` per slice; `check links` checks link types, adjustments and keys and refuses any adjustment that decides a gate; `apply links` writes the link reports into plan files only (never to GitHub), repeat-safe, and `--dry-run` changes nothing. `ends_4()` holds on a `no-pairs` record with no ledger; when link slices exist it also requires the links review ledger of Task 24 (until Task 24 exists the check covers every slice passing with `apply links` repeat-safe). Extend `test_checks_cards_buckets_links.py`.

Acceptance criteria:
- Tests show `no-pairs` ending the wave with no ledger, link type and key errors failing, an adjustment that decides a gate failing, `apply links --dry-run` changing no file, and a second `apply links` changing nothing.
- No code path in this task calls `gh` for a write; `apply links` touches only files in the run folder.

## Phase 5: Selection, assignment and the work map (waves 5 to 7)

## Task 16: Build selection

Depends on: Task 6, Task 9, Task 15

Extend `iterplan.py` with `select` and create `test_select.py`. Implement design section 7 "Selection" and `[REQ 5.4]`: 16 rules, first match wins (`closed`; owner rulings and carry-over `owner-excluded`, `moved`, `owner-added`, `carried-over`, reading `carryover.tsv` and `ongoing.tsv` from Task 9; then `other-iteration`, `release-milestone`, `held-outside-team`, `umbrella`, `close-candidate` or `stale` as proposals only, `hold`, `too-large`, `not-now`, `question-too-large`; else a tier `ready`, `after-dependency` or `answered-in-work`), then `no-writer` and `behind-left-out` repeated to a fixpoint; hard-dependency closure; an empty selection is valid and an owner minimum is only reported; each result carries one closed reason; the `select` output writes `select.tsv` and ends wave 5 (G6). A time or capacity figure is never a reason (rule 12).

Acceptance criteria:
- `test_select.py` shows in plus out equals every open in-scope issue, no closed issue in, one case per rule and per closed reason, the fixpoint, an umbrella never selected without an `umbrella-real-work` ruling, an empty selection passing, and `behind-left-out` for a story whose `hard` prerequisite is out.
- An `include` ruling gives reason `owner-added` before rule 4 applies, and a recorded `move` ruling gives reason `moved` (the story leaves this plan; nothing is written to the board).

## Task 17: Build assignment

Depends on: Task 16

Extend `iterplan.py` with `assign` and create `test_assign.py`. Implement design section 7 "Assignment", "Whole themes, shares, light load" and "The leaving person" with `[REQ 6]`: a candidate is `active`, has write access to the story's repository (the stricter of config and live read; a failed read is `unknown` and listed under "Access not verified"), holds the card's `needs`, and passes the light profile when `light`; first match wins over seven rules (owner `person` ruling, work already picked up, area owner, an eligible GitHub assignee, a `same-owner` pair follows its higher member, the theme's approved owner, the light rule); rule 6 gives a whole theme to one person with the split rule named per split; proposed theme owners by most stories through rules 1 to 4, else lowest ratio of stories held to `share`; the light rule moves only fitting rule-6 stories up to the lower of `max_share_percent` and `max_stories`; a leaving or left person is never a candidate and the skill removes nobody (D27): the old assignee stays until an `assignee-remove` ruling. Writes `assignment.tsv`, ends wave 6 (G7). No time or capacity figure is used.

Acceptance criteria:
- `test_assign.py` shows one passing and one failing case per rule, a whole theme staying with one person unless a split rule fires and the split naming its rule, the light profile limits holding, a story with no candidate yielding `E-ITER-NO-OWNER` (not a stop), a leaving person receiving no story and their assignment ignored by the rules, and an unreadable access read listed as `unknown`.
- A story whose issue still has a leaving person's login assigned is recorded with its start-check flag and a note that ruling `assignee-remove` would clear it.

## Task 18: Build the work map

Depends on: Task 17

Extend `iterplan.py` with `build map`; create `<skill>/templates/build/plan-record.md` and `<skill>/templates/build/overview.md` (class B, marker `{{NAME}}`, no Status line). Implement design sections 7 ("Order and lanes", the sort key list of `[REQ 5.5]` with the DV9 wording) and 7.2: `plan/map.json` with per-owner topological lanes over `hard`, `partial`, `planned-order` and `merge-scope` edges and cross-owner edges as "between people" start checks, the generation counter rising when `map.json` changes, the write intents, the theme-to-feature record with each theme's feature and reason, and the tasks (one per (person, feature) pair that holds a story, id `<feature id>-<person id>`, derived only from the assignment, the theme-to-feature record and approved `task-merge` rulings; `tasks.min_stories` above 0 proposes merging a smaller task into the same person's largest task, a tie going to the feature listed first with `other` last, and the merge happens only on the ruling, with the host task listing `merged_from` and counts still adding up), `PLAN.md` in the 12 sections of the plan-record row of `[REQ 8.2]` (its section 4 listing the tasks and its section 6 each theme's feature and reason and suggested `features[].themes` additions), and `overview/<person id>.md`. The plan hash covers an empty `handoff/` folder. Create `test_map.py` (map and task cases).

Acceptance criteria:
- `test_map.py` shows lanes are topological per owner, one task per person and feature with a story, a `task-merge` proposal only above `tasks.min_stories` and only into the person's largest task, a merge only with the ruling, and story and feature counts that still add up after a merge.
- `PLAN.md` and each overview render owner-facing text through `render.py` with no bare issue number.
- Rebuilding with unchanged inputs leaves `map.json` byte-equal and the generation unchanged.

## Task 19: Build the producer self-check

Depends on: Task 18

Extend `iterplan.py` with `check map` and extend `test_map.py`. Implement MAP-1 to MAP-24 of `[REQ 7.6]` (lanes, owners, access, gates, assignees, dashes, bare numbers, time figures used as reasons (MAP-21), branch names and rulings) with MAP-12 in its DV13 form (every other assignee of a story stays unless an approved `assignee-remove` ruling names it, and its story file carries the claim's start check while it stays; since story files are not built in I-1, check the start-check flag in `map.json`), plus MAP-25 (exactly one task per (person, feature) pair that holds a story, ids unique, derived only from the allowed inputs, each merged task named in its host's `merged_from` and no other) and MAP-26 (every theme in exactly one feature with a reason from the closed list, a listed theme in its listed feature unless a `feature` ruling moved it, a theme in `other` only with `none` or `approver-choice`) of design section 8. It runs before any review and ends wave 7 (G8).

Acceptance criteria:
- `test_map.py` holds one failing fixture per MAP check from MAP-1 to MAP-26, each beside a passing map, including a time figure used as a reason failing MAP-21.
- `check map` exits 1 on any failure and 0 on the clean replay fixture.

## Phase 6: The release read side (wave 10)

## Task 20: Build the live check verb

Depends on: Task 8, Task 9, Task 18

Extend `iterplan.py` with `live` (wave 10, [REQ 7.5] and design section 8): re-read every planned key with each story's board membership, Iteration value and assignees (the current values `plan-writes` compares), and for each `watcher` story its labels, Pipeline, Status and `Approved` value, the trigger label's latest `labeled` event time, its open blockers (`repos/<owner>/<name>/issues/<number>/dependencies/blocked_by`; a read GitHub refuses is recorded as `unknown`, never as no blocker), the state of each of its `hard` prerequisites in the plan, and each owner's count of open trigger-labelled issues; it reads the watcher facts and the approver rule that `intake` recorded in `facts.json` (Task 8); include the carry-over and ongoing reads; rewrite the plan projection only on change; send the run back to selection on drift (`E-ITER-LIVE-DRIFT`) and make a stale read `E-ITER-LIVE-STALE`. `live` and `plan-writes` are run again before every round of the review of the `plan` target (Task 23). Add cases to `test_ongoing_live.py`.

Acceptance criteria:
- Tests with the fake `gh` show a blocked-by read that fails recorded as `unknown`, an open blocker recorded, a drifted Iteration producing `E-ITER-LIVE-DRIFT`, the per-owner trigger-label count, and an unchanged re-read rewriting nothing.
- `live` performs only read calls (a scan of the calls it makes against the fake transport records no write).

## Task 21: Build the write plan

Depends on: Task 6, Task 20

Extend `iterplan.py` with `plan-writes` and create `test_never_overwrite.py` (planning cases) and `test_release_order.py` (rule cases). Implement design sections 7.1 and 11.1 on the read side only: for each story the launch route (the owner's `people[].launch`, changed by a `launch` ruling, forced `manual` when its repository is not `watched` or not watcher-ready, or when the story is deferred by the trigger-label cap of 80 per owner from `thresholds.json`), the Status word (`release.status_word` or a `release-status` ruling, never a refused word, written only from empty or `Backlog`), and the Pipeline level by the seven rules in order (a `pipeline` ruling; `Full Submit` only by ruling; plan-approval need from card gate or architecture change gives `Worktree`; bug gives `Full`; a `Complex` or `L` or `XL` feature gives `Worktree`; any other feature gives `Full`; unreadable facts give `Worktree`, checked before the bug rule; never `None`), each with its closed reason. `apply-plan.tsv` carries one row per write intent of the ten kinds with the fourteen columns, planned only for a piece not set yet, plus one re-read row (`observed before` equal to `desired`) for each of the other pieces already at the planned value, plus one `left-alone` row for each piece set to another value with `blocks approved` `yes` or `no` (the assignee, the Pipeline including `None` and the Status block `Approved`; the Iteration does not), plus an `assignee-remove` row only from an approver's `assignee-remove` ruling with the assignee judged on the set that remains after the ruled removals (the owner's add planned after them when nobody remains). An issue already approved gets none of the four watcher pieces (no label, Pipeline, Status or `approved` row), not a re-read row for `Approved`. No Iteration write over a set value is planned in I-1, a recorded `move` ruling included (its row and addendum are I-3). A story gets no `approved` row, and is listed as "start left to a person", when any of these holds: a left-alone value that blocks `Approved`, its planned Status is `backlog` (the Status word is `backlog` by config or ruling; the story keeps its watcher route and the brief says so), an open blocker, an `after-dependency` story with an open prerequisite, a failed blocker read, a writer-owned story, or a repository whose approver rule is not `yes`. A selected story whose Iteration is left alone (carried over, or `owner-added` with another iteration on the board) is named in `escalations` with "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`". `plan-writes` writes only `apply-plan.tsv`, rewrites it only when an input changed (a repeat run with unchanged inputs leaves it byte-equal) and plans `blocked-by` kinds never in I-1.

Acceptance criteria:
- `test_never_overwrite.py` shows, for each of board add, Iteration, assignee, trigger label, Pipeline and Status: a piece not set yet is planned, a piece at the planned value gets a re-read row and nothing to write, a piece set to another value gets a `left-alone` row with the right `blocks approved` value, each beside a passing case; an issue already approved gets none of the four watcher pieces and no re-read row for `Approved`; a `pipeline` or `release-status` ruling naming the set value makes it a re-read row; a leaving person's story with no ruling keeps the old login, gets no `approved` row and is listed with "ruling `assignee-remove` would clear it", and with an `assignee-remove` ruling gets the ruled removal then the owner's add and an `approved` row; a recorded `move` ruling yields no Iteration write over a set value; the carried-over and `owner-added` escalation lines appear beside a story whose Iteration was empty.
- `test_release_order.py` holds one case per Pipeline rule and per closed reason, the Status-only-from-empty-or-`Backlog` rule, a story with planned Status `backlog` getting no `approved` row, `None` never planned, the launch-route forcing rules, the 81st trigger-labelled story of one owner deferred, and a repository whose approver rule is `no` or `unknown` and a writer-owned story each getting no `approved` row.
- `apply-plan.tsv` has exactly the fourteen columns of `data/tsv-schemas.json`, and a second `plan-writes` run on unchanged inputs leaves the file byte-equal.

## Task 22: Build the watcher name drift test

Depends on: Task 1, Task 2

Create `tests/skills/iteration_plan/test_names_match_watcher.py` as design section 14 describes, modeled on the helper-name comparison in `tests/skills/test_issue_prepare.py` (around its watcher-name checks): the `release` names of the example config fixture (`tests/skills/iteration_plan/fixtures/team-sample.json`, made in Task 2) equal `APPROVAL_FIELD_NAME` and `APPROVAL_FIELD_VALUE` of `src/superclaude/cli/issue_watch/predicates.py`, `DEFAULT_TRIGGER_LABEL` of `src/superclaude/cli/issue_watch/cycle.py`, and the Status and Pipeline field names as `fieldValueByName(name: "<name>")` in the watcher's items query; the Status vocabulary of `data/release-pieces.json` equals `ALLOWED_STATUSES` of `src/superclaude/cli/issue_watch/predicates.py` (line 435), and the Pipeline and stage vocabularies equal `READY_STATUS`, `STAGE_OF_STATUS` and `PIPELINE_ARGS` of `src/superclaude/cli/issue_watch/launch.py`; each of the nine watcher skip words of `data/release-pieces.json` is a row of `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` whose kind is `skip`, spelled the same; and the constants copied from `/sc:issue --prepare`'s helper equal `STATUS_WORDS`, `REFUSED_STATUS_WORDS`, `LEVEL_WORDS`, `APPROVAL_FIELD_NAME`, `APPROVAL_FIELD_VALUE` and `BUILTIN_TRIGGER_LABEL` of `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, all read as text and never imported or changed.

Acceptance criteria:
- The test passes against the current repository files and fails when one copied word in `data/release-pieces.json` is changed in a temporary copy (paired negative), including a skip word absent from `REASON_TABLE`.
- Neither the watcher files nor `issue_prepare.py` is modified (`git diff` of those paths is empty).

## Phase 7: The review loop on the shared review engine

## Task 23: Build the review round preparation

Depends on: Task 8, Task 12, Task 15, Task 21

Extend `iterplan.py` with `prepare qa --target plan|links` (the `handoffs` and `refresh` targets are not built and are refused with the not-built message). Create `<skill>/templates/qa-report.md` (class A; fill region ends with a `## Findings block` heading and one fenced `findings-v1` block), `<skill>/templates/prompts/prompt-qa.md` (class P), `<skill>/templates/prompts/qa-checks/links.txt` and `<skill>/templates/prompts/qa-checks/plan.txt`, and `<skill>/templates/build/fixmap.md` (class B, a `## Fix map` heading and a fenced `fixmap-v1` block). Implement design section 10 and `[REQ 9.3]` as changed by DV10: `prepare qa` runs the target's live reads into `qa/live/` from `data/qa-reads.json`, builds the round's joined candidate `qa/candidate-<target>-r<n>.md` (for `plan`: `PLAN.md` then `apply-plan.tsv`; for `links`: the link reports then `plan/link-dependencies.tsv`; each part under a heading naming its path), computes the ledger path `qa/<target>-<first 12 hex of the input hash>.ledger.json`, records that path and the round number in the run state and prints both on its `ITERPLAN` line, and never creates the ledger (the engine does: the first `superclaude review merge` creates it with the cap of 3, `src/superclaude/cli/review/merge_cmd.py` lines 43 to 49 and 101 to 108, and later rounds read the recorded path). For the `plan` target `prepare qa` refuses with `E-ITER-LIVE-STALE` (exit 4) when `apply-plan.tsv` is missing or older than the last build or ruling, so `live` and `plan-writes` must be run again before every round. From round 2 it builds the fix map `qa/<target>-fixmap-<n>.md` from the rulings that name ledger rows (`<target>:<ledger id>` as source), writes the qa stub and prompt (the prompt states the four categories, the anchor rule, one `prior` line per ledger row, and that a row judged open or regressed must be filed again as a finding anchored on its current text), and refuses at the cap with `E-ITER-REVIEW-CAP`. The reviewer never calls `gh`. A ruling inside the loop keeps the ledger; a change from outside the loop (an amended config, or a change `live` finds that is neither a ruling nor drift, such as an assignee or Status changed on GitHub) starts a new ledger named by the new input hash.

Acceptance criteria:
- A test in `tests/skills/iteration_plan/test_review_loop.py` (created here, completed in Task 24) shows the joined candidate of each target holds its parts under their path headings, the ledger path carries the 12-hex input hash and is recorded and printed with the round, `prepare qa` creates no ledger file, a ruling keeps the ledger while an amended config starts a new one, a plan-target `prepare qa` with no `apply-plan.tsv` or a stale one exits 4 with `E-ITER-LIVE-STALE` and a message that names the verbs to run (`live`, then `plan-writes`) beside a passing case (a resumed run that stops at wave 9 for this reason prints the same message), and a fourth round is refused with `E-ITER-REVIEW-CAP`.
- The check-list files hold no key, count or name (a line holding one fails the protocol test of Task 28), and `data/qa-reads.json` lists the plan target's reads: issue state and assignees of every planned key, comments of every card with a recommended answer, the access read of each planned owner, and every pull request a card names.

## Task 24: Build the review check and the ledger gate

Depends on: Task 6, Task 23

Extend `iterplan.py` with `check qa --target plan|links` and the reading side of the engine's ledger (the session runs `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` through Bash; the driver only builds paths and reads the JSON the engine writes, design section 10). `check qa` runs before every merge and checks: no fill marker left, the findings block present and closed, every category one of `safety`, `data-loss`, `missing-requirement`, `other`, every finding of the first three blocking, every `anchor` and `anchor2` a plain substring of the round's candidate, every `prior` line naming a ledger row, a `prior` line `open` or `regressed` refused when the block holds no finding whose anchor lies in that row's text, and the stub's recorded hashes equal to the current ones; it then flips the stub's first line. Implement the strictest-member rule (a ledger row counts at the strictest category of any member, read from each member's own report through the ledger's `members`), "accepted at the cap" (a ledger whose last round is PASS while any row is `deferred` is recorded so in `status`, the gate log and `record.md`, never PASS), `ends_4()` and `ends_9()` reading ledger rows as well as the stored verdict (`ends_4()` also holds on a `no-pairs` record with no ledger), and one shared helper that makes `brief` and `ruling approve` refuse while a ledger row whose strictest category is `missing-requirement`, `safety` or `data-loss` is not `resolved` (the later `apply` and `publish-prep` verbs will call the same helper; they are not registered in I-1). G10 requires the `plan` ledger only. Complete `test_review_loop.py` against the real `superclaude review` engine on fixture runs and add the strictest-member cases to `test_rulings.py`.

Acceptance criteria:
- `test_review_loop.py` shows, each beside a passing case: an anchor or `anchor2` not in the candidate, a fill marker left, a missing or unclosed findings block, a category outside the four, a non-blocking `safety` or `missing-requirement` finding, a `prior` line naming no row, and a `prior` line `open` with no finding anchored in that row's text each failing `check qa`; the merge refusing a report with no findings block; the fix map moving applied rows to `resolved_check`, a round that does not re-find them clearing them, and a round that files the finding again keeping the row open; every open `other` row deferred leaving a stored verdict of PASS recorded as accepted at the cap; no fourth round; a missing `superclaude` stopping wave 0 with `E-ITER-NO-REVIEW-ENGINE`.
- `test_rulings.py` calls the shared helper directly (no `brief` or `ruling approve`, which Task 25 builds) and shows it refusing on an unresolved row whose strictest category is `missing-requirement`, `safety` or `data-loss`, counting a row whose first member is `other` and whose other member is `safety` at `safety`, and passing a row whose members are all `other` and a `resolved` row.

## Phase 8: The brief, close and return, replay, router skill, command and registration

## Task 25: Build the approval brief and the approval ruling

Depends on: Task 18, Task 21, Task 24

Extend `iterplan.py` with `brief` and `ruling approve --message M --at T --by ID --channel chat|relay [--relayed-by NAME]`; create `<skill>/templates/build/approval-brief.md` (class B). Implement design sections 10 and 11 and DV1: `brief` builds `approval-brief.md` once review and live read are current and refuses with `E-ITER-LIVE-STALE` (exit 4) when the newest live read is not newer than the last build and its plan projection differs from the one the build used (REQ 7.5, merged-requirements.md line 513), with `E-ITER-REVIEW-STALE` (exit 4) when the hashes recorded when wave 9 ended differ from the current plan hash (detected by comparing those recorded hashes with the current ones), and with exit 5 and `E-ITER-REVIEW-CAP` while a Missing or Safety ledger row is not resolved, the wait text listing the blocking row ids as `<target>:<ledger id>` with each row's strictest-member category and ending with one `DECISION NEEDED:` line (design-spec.md lines 178, 615 and 782). It also refuses when its first line lacks the plan code, the models and the reviewer-model statement (D12, D25: every reviewer runs on the same model as the workers, independence rests on a fresh context and a different prompt, this differs from the review panel's rule of a different model class, and the person may decide otherwise), or when a `watcher` story is planned without the mandatory watcher paragraph (what `Approved` lets the watcher do, the coordinator must be running, `without approved`, the models, counts per write kind leaving re-read and `left-alone` rows out, each story's Pipeline level with its reason and the four card facts beside it (kind, size, gate, architecture change), the stories deferred by the cap, the stories held back by a prerequisite, the repositories not watcher-ready, the stories left to a person including a story whose planned Status is `backlog`), or when a "Left alone" section is missing while `apply-plan.tsv` holds a `left-alone` row (one line per piece: "already set to X; the plan wanted Y; left alone" with `blocks Approved`, and the other-assignee line naming the `assignee-remove` ruling). In I-1 the "what yes writes" part opens with "Approval records your go; nothing is written to GitHub until increment I-2", lists planned restricted rows (no handoff folder exists), names each story's launch route and says "claim it by hand" for a `manual` story, says a recorded `move` ruling moves nothing on the board in this version, and shows the features and tasks view of design section 11 (theme-to-feature table, themes in Other, `meaning` themes offered as `features[].themes` additions, task list per person, shared themes with their split rule, proposed task merges). `ruling approve` records an exact line `approved ap-<run id>-plan-<plan code>` with optional `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`, bound to the plan hash, with its channel and relay name, refusing anything else (`E-ITER-APPROVAL-REFUSED`), a non-approver (`E-ITER-NOT-APPROVER`), a stale hash (`E-ITER-APPROVAL-STALE`), a stale review (`E-ITER-REVIEW-STALE`), and an `accept-findings` naming a row whose strictest category is not `other`.

Acceptance criteria:
- A test file `tests/skills/iteration_plan/test_brief.py` shows `brief` refusing for each missing part named above and one separate test each for `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE` and the exit 5 review-cap wait with its row ids, strictest categories and `DECISION NEEDED:` line, each beside a passing brief, and the opening sentence about I-2 present.
- `test_rulings.py` additions show `ruling approve` accepting the exact line from channel `chat` and from `relay` with a name and quoted line, and refusing a paraphrase, a wrong plan code, a non-approver, and an `accept-findings` of a `safety` row; also `ruling approve` refusing on an unresolved Missing or Safety row, `accept-findings` refused before any `ledger defer` for a row whose first member is `other` and whose other member is `safety`, and `brief` refusing on such a row, each beside a row whose members are all `other` (moved from Task 24, M2).
- A ruling after approval changes the plan hash so the recorded approval no longer matches.

## Task 26: Build close and return (wave 13) and the status verb

Depends on: Task 4, Task 7, Task 8, Task 25

Extend `iterplan.py` with `status [--final]`; create `<skill>/templates/build/status.md` and `<skill>/templates/build/result.md` (class B). Implement design section 12: `status` runs every end check, says where to resume and writes one new `status/<stamp>.md` from live reads per call (the design lists the status verb under I-1 and per-call status reports under I-3 and contradicts itself, design-spec.md lines 110, 459, 925 and 927; build the verb with one report per call and record the choice in the result file); `status --final` closes the run, writes the record line "ClickUp: not called (not built in this version)" (the config loader already accepts `clickup_skill`), flips `record.md`'s first line last, releases the lock, and prints the nine-key block rendered from `templates/build/result.md` as the last output (keys `run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`); the block never names an agent or model. Outcome rules: `complete` when nothing waits on a person; `partial` with one-sentence `escalations` and a `next`, and with the escalation `wave <n> is not built` for each of waves 8, 11 and 12 in I-1 (their `ends_<wave>()` hold from the intake lines of Task 8); `stopped` with the `stop` code. `board` counts only written, unchanged, closed, restricted and mismatches, and no `left-alone` row counts as written, unchanged or a mismatch. Waits print no block and end with one line starting `DECISION NEEDED:`. Create `test_render_status.py` (it includes the check that `render.py` output holds no em dash and no bare issue number) and `tests/skills/test_iteration_plan_return_contract.py` with fixtures `normal.md`, `partial.md` and `early_stop.md`.

Acceptance criteria:
- `test_iteration_plan_return_contract.py` shows exactly nine keys in order, the block printed last and once, `partial` with the three `wave <n> is not built` escalations for an I-1 run whose `record.md` came from a real `intake`, `stopped` carrying its `E-ITER` code, a usage stop and `E-ITER-NOT-A-PERSON-SESSION` printing no block, and `clickup_skill` set to `none`, to an uninstalled skill and to a default each leaving the single line "ClickUp: not called" with the outcome unchanged.
- `test_render_status.py` shows no bare issue number and no em dash in `status` and `render.py` output, and a new status file per call.
- The block's `plan` is the 12-hex plan code or null.

## Task 27: Build the replay and the opt-in live tests

Depends on: Task 12, Task 19, Task 22, Task 26

Create recorded, scrubbed fixtures for an Iteration-4-shaped team and iteration (about 129 stories in 19 themes over 3 people and 5 features, as design section 7.3, with provenance lines) under `tests/skills/iteration_plan/fixtures/recorded/`, a worker-output fixture set for the card, merge, links and qa jobs, `tests/skills/iteration_plan/test_replay_fixture.py` and `tests/skills/iteration_plan/test_live_smoke.py`. The replay drives the driver through waves 0 to 10 offline with the fake `gh` until `approval-brief.md` exists with every check green and a PASS plan review, then `status --final` on it. To satisfy the worker preflight and the guard checks without a real worker (Task 12), the replay points `HOME` at a temporary home folder in which the shipped guard script and agent file are installed, runs the real guard script on a payload for each worker read and edit so that its `guard/<worker id>.log` lines are real, and has a test helper insert each fixture's text into the run's own stubs (a stub's text outside the fill markers stays unchanged, so the end-of-wave check passes). The test plays the session role: it runs `live` and `plan-writes` before each review round, takes the ledger path and round from the `prepare qa` result line (Task 23), and calls the real `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` commands (Task 24). The live smoke test is opt-in: skipped unless an environment variable named in the test is set, and when run it only reads GitHub and writes only a run folder; it is never run by this plan.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_replay_fixture.py` passes: the run reaches `approval-brief.md`, `check map` and every `check` verb exit 0, the plan ledger verdict is PASS with no `deferred` row, the derived counts equal the section 7.3 totals (129 stories, 19 themes, 5 features, 12 tasks), `apply-plan.tsv` rows are planned only, none written, and `record.md` carries the three unbuilt-wave lines.
- The replay run folder and the temporary home are temporary directories, nothing outside them changes, and the fake transport records zero write calls.
- `test_live_smoke.py` is collected and reported as skipped by default.

## Task 28: Create the router skill, its refs and the protocol test

Depends on: Task 27

Create `<skill>/SKILL.md` (frontmatter `name: sc:iteration-plan-protocol`, `allowed-tools: Read, Write, Edit, Bash, Task, Skill`, at most 127 lines, a router only: file-table pointer to `refs/files.md`, rules, wave table of design section 5, the four waits each ending with a `DECISION NEEDED:` line, the 37 error code names only, the result block, Will Do and Will Not Do) and the refs of design section 4 at no more than 60 lines each: `intake.md`, `snapshot.md`, `cards.md`, `themes.md`, `links.md`, `select.md`, `assign.md`, `map.md`, `review.md`, `approve.md`, `return-contract.md`, `dependencies.md`, `errors.md` (full table equal to `data/error-codes.json`) and `files.md` (equal to the folder in both directions, the I-1 file set), plus short refs `handoffs.md`, `apply.md`, `publish.md` and `refresh.md` of at most 25 lines each that say the wave is not built in this version and what the record line and wave 13 report (declared scaffolding, as the design's unbuilt-wave rule). The skill calls no Orca command, names no other skill or command fixed (the publish and ClickUp skills come only from `publish_skill` and `clickup_skill`, defaults in `lib/config.py`), and uses `Skill` only in the wave 12 publish step and wave 13 ClickUp step text, which in I-1 state only that the wave is not built. Create `tests/skills/test_iteration_plan_protocol.py` (modeled on `tests/skills/test_coordinator_protocol.py`) covering design section 14: layout and size caps, both-direction file and error-code tables, no source-tree or home path, no `orca` command (the coordinator's `ORCA_START_RE`), `check_no_literals`, stub-first class A templates (shape of `check_templates_stub_first`), class P no `@@` left, class B no Status line and no unfilled `{{NAME}}`, the rule that a `qa-checks/` line holding an issue key, a count or a name is refused (design-spec.md line 547) with its paired negative, the agent-file checks (exactly the four tools, no `permissionMode`, hook with matcher, command and `onFailure: block`, guard script exists, not in the retired list), the `Skill`-only-in-two-steps rule, and no fixed skill or command name in a ref. Paired negatives: a copy of the agent with `Bash` added fails, a copy without the hook fails, a copy without `onFailure: block` fails, a ref holding a fixed `/sc:` command fails, a third `Skill` call fails, a `qa-checks/` line holding a key fails. The protocol test holds no case about a publish call naming `--base` (that case is I-3, design-spec.md line 927).

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py` passes and each paired negative named above fails the check when applied to a copy.
- `wc -l` of `SKILL.md` is at most 127 and of every built ref at most 60 (unbuilt refs at most 25); the first-build line counts are recorded in the result file.
- `tests/skills/test_turn_end_marker.py` passes with the new skill present (the command file arrives in Task 29, and the full suite runs in Task 30).

## Task 29: Create the command file and its test

Depends on: Task 28

Create `src/superclaude/commands/iteration-plan.md` of at most 100 lines in the section order of `src/superclaude/commands/coordinator.md`: frontmatter opening with `---`, Triggers (explicit only), Usage (`--config`, `--iteration`, `--resume`, `--refresh`, `--status`, `--take-over`, `--amend-config`; no `--wave`, no `--unattended`), Outputs, Boundaries with Will and Will Not bullets equal word for word to the skill's Will Do and Will Not Do (`[REQ 1.2]` with the DV6 and DV9 changes), `## Activation` (`> Skill sc:iteration-plan-protocol`, "Do NOT proceed with protocol execution using only this command file", naming both the installed copy of `sc-iteration-plan-protocol/SKILL.md` in the user-level skills folder and the project copy in the project's skills folder, as `src/superclaude/commands/coordinator.md` names its own two paths), `## STOP rules (checked after Activation)` (any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`: usage and stop with no write; started as a worker: `E-ITER-NOT-A-PERSON-SESSION`, no block), and Related Commands. Create `tests/commands/test_iteration_plan_command.py` modeled on `tests/commands/test_coordinator_command.py`.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py` passes: section order, size cap, both activation paths, boundaries equal to the skill's, and the usage stops.
- The command file has no protocol logic and names no branch, login or repository.

## Task 30: Register the command and finish the increment

Depends on: Task 11, Task 28, Task 29

Do registration items 5 to 9 of design section 14 and the repository test edits that go with them. Add one "Other commands" row for `/sc:iteration-plan` to `src/superclaude/core/HOW-WE-WORK.md` after the `/sc:issue` row, ending like the `/sc:closeout` row with "For a person or a coordinator, never a worker.", then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; update `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` and `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`. Add `/sc:iteration-plan` to the never-as-worker bullet of `src/superclaude/core/WORKER-CONTRACT.md` and to `NEVER_AS_WORKER` and the expected bullet text in `tests/skills/test_worker_contract.py` (the bullet text is compared at the "never-as-worker" entry near the top of the file). Add a `CHANGELOG.md` entry, a row or section in `docs/user-guide/commands.md`, and `docs/designs/sc-iteration-plan.md` beside `docs/designs/sc-closeout.md` as a copy of the design that leaves out the grounding line (it holds an absolute worktree path) and the personal names. Create no plugin copy of the skill or command (D19) and no `.gitignore` entry. Run `make sync-dev`, `make verify-sync`, the scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit as an allowed form, then the new tests, `make test` and `make lint`.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_worker_contract.py` passes, and the routing-guide copy under `plugins/superclaude/skills/sc-recommend/refs/` is byte-identical to `src/superclaude/core/HOW-WE-WORK.md` (`cmp` exits 0).
- `make verify-sync` passes, `git status` shows nothing staged under the project's `.claude/` mirror folders, and the path scan has no hit in the new primitives that tells an agent to read another primitive by a `src/superclaude/` path.
- `make test` and `make lint` pass, or each remaining failure is shown to exist unchanged on a clean checkout of the base branch; the output is saved to `./artifacts/t30-test.log` and `./artifacts/t30-lint.log`.
