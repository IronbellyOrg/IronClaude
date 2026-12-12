# Reviewer brief 2

- spec_path: .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/source.md
- tasklist_path: .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md
- governing_design: .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md (section 15 is the I-1 row; sections 5 to 14 give the rules); requirement detail: .dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md
- mode: UC-1 (pre-execution) audit of a proposed tasklist against its driving spec; there is no diff
- reviewer_grounding_root: the live worktree (reviewer isolation is off for this run)
- persona_lens: qa: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that each task's acceptance criteria are observable and match what the task asks. (model class: haiku)
- output: return your findings as your final message; the orchestrator saves them to .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/artifacts/reflect-1/reviewer-cards/reviewer-2-card.yaml
- ask: audit whether the plan, if executed task by task by an implementer who sees only one task and the Constraints, delivers exactly increment I-1 of the design. Classify each divergence under the 4-category taxonomy, grade each by the review severity rule, ground each at file:line, and list any spec unit you could not verify.

## T1 card excerpt

#### Coverage (Step 1B)

- Pass 1 (regex IDs): 0 parsed requirements (the source has no R-, REQ-, SPEC- or T- tokens).
- Pass 2 (inference): 20 quote-pinned rows INF-001 to INF-020, each a verbatim span of `source.md:1`. Matrix and containment results: `artifacts/coverage-matrix.json`.
- Deterministic containment (single best task, threshold 0.6): 14 of 20 matched, `coverage_pct_union` 0.70, `S_dev_density` 0.30. The 6 unmatched rows are INF-002, INF-007, INF-011, INF-015, INF-018 and INF-020. Reading them against the plan: INF-002 (the I-1 builds list) is delivered across Tasks 10, 11 and 12 (plan lines 128-160); INF-007 (run folder, rulings, state, resume, lock) across Tasks 4, 6 and 7 (plan lines 60-103); INF-011 (the review loop) across Tasks 16 and 17 (plan lines 197-216); INF-015 (not building I-2, I-3, ClickUp) and INF-018 (no branch name typed) and INF-020 (the scope pointer) are Constraints (plan lines 19-27) with enforcement in Task 28's `check_no_literals` (plan lines 23 and 332). So the six misses are multi-task or constraint rows, which a single-task containment rule cannot match; they are not dropped requirements.
- `coverage_degraded: parsed-sparse` (inferred 20 > parsed 0), so no Tier-1 stop may fire.

#### Self-scores (before blind calibration)

- Citation grounding 0.85, coverage completeness 0.70, deviation-classification clarity 0.80, risk surface coverage 0.80, recommendation actionability 0.85.

#### Recommendations

- R1: Add to Task 16 and Task 23 an explicit order for `plan-writes` relative to `prepare qa --target plan` (name which verb runs first and what the review candidate holds), citing design-spec.md:607 and merged-requirements.md:773 and 779.
- R2: Add to Task 11 an acceptance line that the agent body names only prompt kinds whose templates exist in I-1.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-12T04:14:48Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/source.md:1-1

```text
Build increment I-1 (Plan to the approval brief) of the iteration planning skill, and nothing else. The governing design is .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md; the I-1 builds list is the I-1 row of the table in its section 15 (Build increments), plus 'What an unbuilt wave reports' and 'Registration in I-1' in that same section (registration items 5 to 9 of section 14). Read all of design-spec.md, but build only what the I-1 row names: the command, the router, the iterplan-worker agent with iterplan-worker-guard.sh and its install line and tests/hooks/test_iterplan_worker_guard.py, the guard preflight in the worker verb with tests/skills/iteration_plan/test_worker_preflight.py, install-folder hashes, iterplan.py and the library, the config loader and example (accepting publish_skill, publish_monitor and clickup_skill), waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, brief and ruling approve, wave 13 with the status verb, templates/build/result.md and tests/skills/test_iteration_plan_return_contract.py; run folder, rulings, state, resume, lock; static and script tests with a fake gh; the read side of the release pieces (DV6) including plan-writes for all ten kinds, the left-alone rows and Iteration escalation, test_names_match_watcher.py, the rule cases of test_release_order.py and the planning cases of test_never_overwrite.py; features and tasks of section 7.2; and the revision 3f review loop on the shared review engine for the links and plan targets with test_review_loop.py, test_rulings.py cases, the reviewer-model brief line, the guard's copied secret lists with test_iterplan_guard_lists.py, the carry-over read of /sc:closeout's not-done note and the widened test_names_match_watcher.py. Rulings that stand: the approver's move ruling stays, and any already-set Status other than empty, Backlog or the planned word blocks Approved. Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action journal) or I-3 (waves 8, 12, R, generators, handoffs, publish-prep, refresh, move ruling) or the nested ClickUp skill; unbuilt waves report 'wave <n> not built in this version' as section 15 says. I-1 writes nothing to GitHub; tests use a fake gh. Never hardcode a branch name into any skill or test: resolve the pull request base from the repo config. Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its byte copy, never-as-worker entry, changelog, user guide, design copy) belong in I-1.
```

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md:1-28

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildIncrementI1-20261212-041404
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Build increment I-1 (Plan to the approval brief) of the iteration planning skill

Source: ./source.md
Goal: A replay of a recorded team and iteration reaches `approval-brief.md` with every check green and a PASS plan review, through a registered `/sc:iteration-plan` command, its router skill, its driver script, its worker agent and guard, and its tests, and nothing in the increment writes to GitHub.

## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (Where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `ends_<wave>()` of waves 8, 11 and 12 holds only when `record.md` carries the one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built`. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Stays as designed and not reopened: the approver's `move` ruling stays a valid approver-only kind, and any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row (both are the design's working assumptions, section 7.1 and D27).
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.

```

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md:272-303

```markdown
## Task 23: Build the write plan

Depends on: Task 6, Task 22

Extend `iterplan.py` with `plan-writes` and create `test_never_overwrite.py` (planning cases) and `test_release_order.py` (rule cases). Implement design sections 7.1 and 11.1 on the read side only: for each story the launch route (the owner's `people[].launch`, changed by a `launch` ruling, forced `manual` when its repository is not `watched` or not watcher-ready, or when the story is deferred by the trigger-label cap of 80 per owner from `thresholds.json`), the Status word (`release.status_word` or a `release-status` ruling, never a refused word, written only from empty or `Backlog`), and the Pipeline level by the seven rules in order (a `pipeline` ruling; `Full Submit` only by ruling; plan-approval need from card gate or architecture change gives `Worktree`; bug gives `Full`; a `Complex` or `L` or `XL` feature gives `Worktree`; any other feature gives `Full`; unreadable facts give `Worktree`, checked before the bug rule; never `None`), each with its closed reason. `apply-plan.tsv` carries one row per write intent of the ten kinds with the fourteen columns, planned only for a piece not set yet, plus one re-read row (`observed before` equal to `desired`) for each piece already at the planned value, plus one `left-alone` row for each piece set to another value with `blocks approved` `yes` or `no` (the assignee, the Pipeline including `None` and the Status block `Approved`; the Iteration does not), plus an `assignee-remove` row only from an approver's `assignee-remove` ruling with the assignee judged on the set that remains after the ruled removals (the owner's add planned after them when nobody remains), plus the `iteration` row of a `move` ruling as the one Iteration row that may differ from a set value (the addendum in the other iteration's folder belongs to I-3 and is not built). A story with a left-alone value that blocks `Approved`, an open blocker, an `after-dependency` story with an open prerequisite, a failed blocker read, a writer-owned story, or a repository whose approver rule is not `yes` gets no `approved` row and is listed as "start left to a person". An issue already approved gets none of the four watcher pieces. A selected story whose Iteration is left alone (carried over, or `owner-added` with another iteration on the board) is named in `escalations` with "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`". `plan-writes` writes only `apply-plan.tsv` and plans `blocked-by` kinds never in I-1.

Acceptance criteria:
- `test_never_overwrite.py` shows, for each of board add, Iteration, assignee, trigger label, Pipeline, Status and `Approved`: a piece not set yet is planned, a piece at the planned value gets a re-read row and nothing to write, a piece set to another value gets a `left-alone` row with the right `blocks approved` value, each beside a passing case; a `pipeline` or `release-status` ruling naming the set value makes it a re-read row; a leaving person's story with no ruling keeps the old login, gets no `approved` row and is listed with "ruling `assignee-remove` would clear it", and with an `assignee-remove` ruling gets the ruled removal then the owner's add and an `approved` row; a `move` ruling's `iteration` row is the only Iteration write over a set value; the carried-over and `owner-added` escalation lines appear beside a story whose Iteration was empty.
- `test_release_order.py` holds one case per Pipeline rule and per closed reason, the Status-only-from-empty-or-`Backlog` rule, `None` never planned, the launch-route forcing rules, the 81st trigger-labelled story of one owner deferred, and a repository whose approver rule is `no` or `unknown` and a writer-owned story each getting no `approved` row.
- `apply-plan.tsv` has exactly the fourteen columns of `data/tsv-schemas.json`.

## Task 24: Build the watcher name drift test

Depends on: Task 1

Create `tests/skills/iteration_plan/test_names_match_watcher.py` as design section 14 describes, modeled on the helper-name comparison in `tests/skills/test_issue_prepare.py` (around its watcher-name checks): the `release` names of the example config fixture equal `APPROVAL_FIELD_NAME` and `APPROVAL_FIELD_VALUE` of `src/superclaude/cli/issue_watch/predicates.py`, `DEFAULT_TRIGGER_LABEL` of `src/superclaude/cli/issue_watch/cycle.py`, and the Status and Pipeline field names as `fieldValueByName(name: "<name>")` in the watcher's items query; the Status and Pipeline vocabularies of `data/release-pieces.json` equal `ALLOWED_STATUSES` and `READY_STATUS`, `STAGE_OF_STATUS` and `PIPELINE_ARGS` of `src/superclaude/cli/issue_watch/launch.py`; each of the nine watcher skip words of `data/release-pieces.json` is a row of `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` whose kind is `skip`, spelled the same; and the constants copied from `/sc:issue --prepare`'s helper equal `STATUS_WORDS`, `REFUSED_STATUS_WORDS`, `LEVEL_WORDS`, `APPROVAL_FIELD_NAME`, `APPROVAL_FIELD_VALUE` and `BUILTIN_TRIGGER_LABEL` of `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, all read as text and never imported or changed.

Acceptance criteria:
- The test passes against the current repository files and fails when one copied word in `data/release-pieces.json` is changed in a temporary copy (paired negative), including a skip word absent from `REASON_TABLE`.
- Neither the watcher files nor `issue_prepare.py` is modified (`git diff` of those paths is empty).

## Task 25: Build the approval brief and the approval ruling

Depends on: Task 17, Task 20, Task 23

Extend `iterplan.py` with `brief` and `ruling approve --message M --at T --by ID --channel chat|relay [--relayed-by NAME]`; create `<skill>/templates/build/approval-brief.md` (class B). Implement design sections 10 and 11 and DV1: `brief` builds `approval-brief.md` once review and live read are current and refuses when a blocking ledger row is not resolved, when its first line lacks the plan code, the models and the reviewer-model statement (D12, D25: every reviewer runs on the same model as the workers, independence rests on a fresh context and a different prompt, this differs from the review panel's rule of a different model class, and the person may decide otherwise), or when a `watcher` story is planned without the mandatory watcher paragraph (what `Approved` lets the watcher do, the coordinator must be running, `without approved`, the models, counts per write kind leaving re-read and `left-alone` rows out, each story's Pipeline level with its reason and the four card facts beside it (kind, size, gate, architecture change), the stories deferred by the cap, the stories held back by a prerequisite, the repositories not watcher-ready, the stories left to a person), or when a "Left alone" section is missing while `apply-plan.tsv` holds a `left-alone` row (one line per piece: "already set to X; the plan wanted Y; left alone" with `blocks Approved`, and the other-assignee line naming the `assignee-remove` ruling). In I-1 the "what yes writes" part opens with "Approval records your go; nothing is written to GitHub until increment I-2", lists planned restricted rows (no handoff folder exists), names each story's launch route and says "claim it by hand" for a `manual` story, and shows the features and tasks view of design section 11 (theme-to-feature table, themes in Other, `meaning` themes offered as `features[].themes` additions, task list per person, shared themes with their split rule, proposed task merges). `ruling approve` records an exact line `approved ap-<run id>-plan-<plan code>` with optional `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`, bound to the plan hash, with its channel and relay name, refusing anything else (`E-ITER-APPROVAL-REFUSED`), a non-approver (`E-ITER-NOT-APPROVER`), a stale hash and a stale review (`E-ITER-APPROVAL-STALE`, `E-ITER-REVIEW-STALE`), and an `accept-findings` naming a row whose strictest category is not `other`.

Acceptance criteria:
- A test file `tests/skills/iteration_plan/test_brief.py` shows `brief` refusing for each missing part named above, each beside a passing brief, and the opening sentence about I-2 present.
- `test_rulings.py` additions show `ruling approve` accepting the exact line from channel `chat` and from `relay` with a name and quoted line, and refusing a paraphrase, a wrong plan code, a non-approver, and an `accept-findings` of a `safety` row.
- A ruling after approval changes the plan hash so the recorded approval no longer matches.

```

### .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md:925-925

```markdown
| I-1 Plan to the approval brief | The command, the router, the worker agent `iterplan-worker` (D8) with its guard script `iterplan-worker-guard.sh`, the script's install line and `tests/hooks/test_iterplan_worker_guard.py`, the guard preflight in the `worker` verb with `tests/skills/iteration_plan/test_worker_preflight.py`, and the install-folder hashes (section 8), `iterplan.py` and the library, the config loader and its example, waves 0 to 7 (intake, snapshot, cards, themes, cross-issue analysis, selection, assignment, work map and producer self-check), wave 9 for the plan target, in wave 10 `live`, `plan-writes`, `brief` and `ruling approve`, and wave 13 (close and return) with the `status` verb, `templates/build/result.md` and the return-contract test `tests/skills/test_iteration_plan_return_contract.py`; the run folder, rulings, state, resume, lock; the static tests and the script tests with a fake `gh`; and the read side of the release pieces (DV6): the watcher facts and the approver rule read by `intake`, the readiness reads of `live`, the launch route, Status and Pipeline level rules of section 7.1 with their four ruling kinds (`assignee-remove` among them, D27), `plan-writes` for all ten kinds with the apply plan's fourteen columns, its `left-alone` rows, its re-read rows for pieces already at the planned value, the assignee judged after the ruled removals, the left-alone Iteration escalation and the brief's "Left alone" section (D27), and the brief's watcher paragraph, with `test_names_match_watcher.py`, the rule cases of `test_release_order.py` and the planning cases of `test_never_overwrite.py`; and the features and tasks of section 7.2 (the theme-to-feature fields of `buckets.md`, the task derivation, MAP-25, MAP-26, the `feature` and `task-merge` ruling kinds and the brief's table of them); and from revision 3f: the review loop on the shared review engine for the `links` and `plan` targets (the wave 0 engine check and `E-ITER-NO-REVIEW-ENGINE`, the joined candidates, `check qa`, the ledgers, the fix map and `fixmap.md`, `accept-findings` by the strictest member's category in its target's ledger (the strictest-member rule of section 10, with its cases in `test_rulings.py` and `test_review_loop.py`), the `prior`-line rule of `check qa`, the "accepted at the cap" record of a ledger with a `deferred` row, `test_review_loop.py`), the brief's reviewer-model line, the guard's copied secret lists with `test_iterplan_guard_lists.py`, the carry-over read of `/sc:closeout`'s not-done note, the widened `test_names_match_watcher.py`, and a config loader that accepts `publish_skill` and `publish_monitor` (D23 to D26) | A replay of a recorded team and iteration (fixtures) reaches `approval-brief.md` with every check green and a PASS review, and one opt-in live run against a real team reads GitHub and writes only the run folder | None. Wave 11 is not built, so an approval has no effect |
```

## Coverage slice

| Requirement | Matched task | Method | Best ratio |
|---|---|---|---|
| INF-001: Build increment I-1 (Plan to the approval brief) of the iteration plan | T25 | containment | 0.7273 |
| INF-002: build only what the I-1 row names: the command, the router, the iterpl | none (best T10) | none | 0.5714 |
| INF-003: the guard preflight in the worker verb with tests/skills/iteration_pla | T12 | containment | 1.0 |
| INF-004: install-folder hashes, iterplan.py and the library, the config loader  | T2 | containment | 0.6364 |
| INF-005: waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, b | T1 | containment | 0.6154 |
| INF-006: wave 13 with the status verb, templates/build/result.md and tests/skil | T26 | containment | 1.0 |
| INF-007: run folder, rulings, state, resume, lock; static and script tests with | none (best T8) | none | 0.5455 |
| INF-008: the read side of the release pieces (DV6) including plan-writes for al | T23 | containment | 0.6923 |
| INF-009: test_names_match_watcher.py, the rule cases of test_release_order.py a | T23 | containment | 0.8333 |
| INF-010: features and tasks of section 7.2 | T20 | containment | 1.0 |
| INF-011: the revision 3f review loop on the shared review engine for the links  | none (best T16) | none | 0.5833 |
| INF-012: the reviewer-model brief line, the guard's copied secret lists with te | T10 | containment | 0.6667 |
| INF-013: the carry-over read of /sc:closeout's not-done note and the widened te | T9 | containment | 0.7778 |
| INF-014: Rulings that stand: the approver's move ruling stays, and any already- | T23 | containment | 0.6875 |
| INF-015: Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action jou | none (best T26) | none | 0.3478 |
| INF-016: unbuilt waves report 'wave <n> not built in this version' as section 1 | T26 | containment | 0.6 |
| INF-017: I-1 writes nothing to GitHub; tests use a fake gh. | T25 | containment | 0.625 |
| INF-018: Never hardcode a branch name into any skill or test: resolve the pull  | none (best T16) | none | 0.5 |
| INF-019: Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its by | T30 | containment | 0.7222 |
| INF-020: the I-1 builds list is the I-1 row of the table in its section 15 (Bui | none (best T25) | none | 0.5333 |

