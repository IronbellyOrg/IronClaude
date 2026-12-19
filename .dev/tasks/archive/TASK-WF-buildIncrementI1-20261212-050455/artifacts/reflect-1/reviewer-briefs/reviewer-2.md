# Reviewer brief 2

- spec_path: .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/source.md
- tasklist_path: .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/TASK-WF-buildIncrementI1-20261212-050455.md
- governing_design: .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md (section 15 is the I-1 row; sections 5 to 14 give the rules); requirement detail: .dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md
- mode: UC-1 (pre-execution) audit of a proposed tasklist against its driving spec; there is no diff
- context: this is the SECOND plan for the request. The first plan failed a review with ten blocking findings (B-1 to B-10, listed in the "Revision 1" section of the spec). The new plan claims to repair each of them. Your job is to find what is still wrong or newly wrong, not to re-find the repaired items; if you think a B-n repair is incomplete, say so with evidence.
- reviewer_grounding_root: the live worktree (reviewer isolation is off for this run)
- persona_lens: qa: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that each task's acceptance criteria are observable and match what the task asks, and that each of B-1 to B-10 and each Medium repair in the spec has a task and an acceptance line. (model class: haiku)
- output: return your findings as your final message; the orchestrator saves them to .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/artifacts/reflect-1/reviewer-cards/reviewer-2-card.yaml
- ask: audit whether the plan, if executed task by task by an implementer who sees only one task and the Constraints, delivers exactly increment I-1 of the design. Classify each divergence under the 4-category taxonomy, grade each by the review severity rule (blocking only for Decision, Missing or Safety consequences, each named), ground each at file:line, and list any spec unit you could not verify.

## T1 card excerpt

#### Coverage (Step 1B)

- Pass 1 (regex IDs): 0 parsed requirements (the source has no R-, REQ-, SPEC- or T- tokens; `B-1` to `B-10` and `I-1` to `I-3` do not match the pattern).
- Pass 2 (inference): 50 quote-pinned rows INF-001 to INF-050, each a verbatim span of `source.md` (INF-001 to INF-020 are spans of line 1 as in the first run; INF-021 to INF-050 are spans of lines 5 to 30). Matrix and containment results: `artifacts/coverage-matrix.json`.
- Deterministic containment (single best task, threshold 0.6): 42 of 50 matched, `coverage_pct_union` 0.84, `S_dev_density` 0.16. The 8 unmatched rows are INF-002, INF-007, INF-015, INF-018, INF-021, INF-030, INF-033 and INF-049. Read against the plan: INF-002 and INF-007 span several tasks (10, 11, 28, 29 and 4, 6, 7), INF-015 and INF-018 are Constraints (plan lines 19 and 23), INF-021 is the meta request, INF-033 is in Task 28 (plan line 335, paraphrased), INF-049 is in Task 26 (plan line 313). INF-030 (the result file records the `move` reading) has no task that owns the result file: see G1.
- `coverage_degraded: parsed-sparse` (inferred 50 > parsed 0), so no Tier-1 stop may fire.

#### Repairs of the first review, checked against the plan text

- B-1 order: Tasks 20 and 21 (`live`, `plan-writes`) now precede Tasks 23 and 24 (review); Task 4 lists `apply-plan.tsv` as a wave 9 input; Task 23 refuses with `E-ITER-LIVE-STALE` (plan lines 67, 280, 283). Repaired.
- B-2 ledger: Task 23 computes, records and prints the ledger path and never creates it (line 280). Repaired. Engine facts hold: `merge_cmd.py` creates the ledger at round 1 (`led.new_ledger`) and the ledger group has `revise`, `defer`, `verdict`, `capture`.
- B-3 `--base`: Task 28 states the protocol test holds no `--base` case (line 335). Repaired.
- B-4 `move`: Constraints line 27, Task 6, Task 16, Task 21 give one reading (kind recorded, `moved` reason kept, no Iteration row). Repaired as an interpretation; its recording place is G1.
- B-5 unbuilt-wave lines: Task 1 data list, Task 8 writes them, Task 4 end checks, Task 26 escalations, test on a real run in Tasks 8 and 26. Repaired.
- B-6 key, count and name rule: Task 28 (line 335) with a paired negative; Task 23 points at Task 28 (line 284). Repaired.
- B-7 planned backlog: Task 21 causes and acceptance, Task 25 brief. Repaired.
- B-8 already approved: Task 21 line 257 and acceptance line 260. Repaired.
- B-9 brief refusals: Task 25 names `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE`, and the exit 5 `E-ITER-REVIEW-CAP` wait, one test each (lines 302 and 305). Repaired.
- B-10 replay prerequisites: Task 27 (line 324). Repaired.

#### Gaps found


- G2 (forward reference): Task 15 (line 192) says `ends_4()` also requires "the links review ledger of Task 24" and names an interim check "until Task 24 exists", so an implementer of Task 15 builds a check that Task 24 must then change; neither task says which file or function holds the interim form.
- G3 (kinds): Task 21 says `apply-plan.tsv` carries one row per write intent "of the ten kinds" and in the same paragraph that `blocked-by` kinds are never planned in I-1; the I-1 row of design section 15 says `plan-writes` "for all ten kinds". The reading is plausible (the config refuses the two blocked-by switches until I-3) but is not stated as a decision.
- G4 (size): Tasks 21, 23, 25 and 28 each carry many rules in one task; a task of that size is hard to review alone. Not a defect against the source.

#### Self-scores (before blind calibration)


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-12T05:09:45Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/source.md:1-32

```text
Build increment I-1 (Plan to the approval brief) of the iteration planning skill, and nothing else. The governing design is .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md; the I-1 builds list is the I-1 row of the table in its section 15 (Build increments), plus 'What an unbuilt wave reports' and 'Registration in I-1' in that same section (registration items 5 to 9 of section 14). Read all of design-spec.md, but build only what the I-1 row names: the command, the router, the iterplan-worker agent with iterplan-worker-guard.sh and its install line and tests/hooks/test_iterplan_worker_guard.py, the guard preflight in the worker verb with tests/skills/iteration_plan/test_worker_preflight.py, install-folder hashes, iterplan.py and the library, the config loader and example (accepting publish_skill, publish_monitor and clickup_skill), waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, brief and ruling approve, wave 13 with the status verb, templates/build/result.md and tests/skills/test_iteration_plan_return_contract.py; run folder, rulings, state, resume, lock; static and script tests with a fake gh; the read side of the release pieces (DV6) including plan-writes for all ten kinds, the left-alone rows and Iteration escalation, test_names_match_watcher.py, the rule cases of test_release_order.py and the planning cases of test_never_overwrite.py; features and tasks of section 7.2; and the revision 3f review loop on the shared review engine for the links and plan targets with test_review_loop.py, test_rulings.py cases, the reviewer-model brief line, the guard's copied secret lists with test_iterplan_guard_lists.py, the carry-over read of /sc:closeout's not-done note and the widened test_names_match_watcher.py. Rulings that stand: the approver's move ruling stays, and any already-set Status other than empty, Backlog or the planned word blocks Approved. Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action journal) or I-3 (waves 8, 12, R, generators, handoffs, publish-prep, refresh, move ruling) or the nested ClickUp skill; unbuilt waves report 'wave <n> not built in this version' as section 15 says. I-1 writes nothing to GitHub; tests use a fake gh. Never hardcode a branch name into any skill or test: resolve the pull request base from the repo config. Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its byte copy, never-as-worker entry, changelog, user guide, design copy) belong in I-1.

## Revision 1 (regeneration after review)

The first plan for this request was reviewed (UC-1, Tier 2, three reviewers, an adversarial merge and an independent invariant probe) and failed with ten blocking findings, ten Medium findings and eight Notes. Write a new plan that repairs every blocking finding below, repairs the Medium findings too where a task is touched anyway, and does not repeat any of them. Keep the scope, the shorthand and the constraints of the first plan; keep its eight phases and thirty tasks in outline, except for the reordering named in finding B-1. Every task must stand alone: name each file and each design section it needs. Read the design and requirements files for the exact rules; the line numbers below were taken from the first plan and the design at the time of review.

Blocking findings to repair (each names the plan task it concerned in the first plan):

- B-1 (order of live, plan-writes and the wave 9 plan review). The wave 9 plan review candidate is PLAN.md followed by apply-plan.tsv and the plan hash covers apply-plan.tsv (design-spec.md:607, 621), but live and plan-writes are wave 10 verbs and the first plan built the review loop (its Tasks 16 and 17) before them (its Tasks 22 and 23). In the new plan build live and plan-writes before the review round preparation and the review check, and state: live and plan-writes run (again) before every round of the plan target; prepare qa for the plan target refuses with an existing code (E-ITER-LIVE-STALE, exit 4; no new code, the count stays 37) when apply-plan.tsv is missing or older than the last build or ruling; plan-writes rewrites apply-plan.tsv only when an input changed and a repeat run with unchanged inputs is byte-equal; the state module lists apply-plan.tsv among the inputs of wave 9 so that a later change marks wave 9 and wave 10 stale. The links target needs no apply-plan.tsv.
- B-2 (ledger creation). The engine has no command that creates a ledger: superclaude review merge creates it at round 1 and needs the reviewer report (src/superclaude/cli/review/merge_cmd.py lines 43 to 49 and 101 to 108; src/superclaude/cli/review/ledger_cmd.py has only revise, defer, verdict and capture). The new plan has prepare qa compute the ledger path from the input hash, record the path and the round in the run state and print both on its result line, and never create the ledger; the first merge creates it with the cap of 3 and later rounds read the recorded path.
- B-3 (I-3 test case in I-1). Do not put into the protocol test a case that the wave 12 publish step or printed command names --base with the resolved pr_role branch; design-spec.md:927 assigns that case to I-3. Wave 12 text in I-1 only says the wave is not built.
- B-4 (move ruling). The request lists the move ruling among the I-3 items and also says the approver's move ruling stays. Decision for this plan: the move kind stays a valid approver-only ruling that rulings.tsv records, and the moved selection reason stays in selection; plan-writes plans no Iteration row for it and no Iteration write over a set value at all in I-1, and the brief says a recorded move ruling moves nothing on the board in this version (the row and the addendum are I-3, design-spec.md:927). Write a test that a move ruling yields no Iteration write over a set value. The result file records this choice as an interpretation for the coordinator to confirm.
- B-5 (writer of the unbuilt-wave line). Name the step that writes the line wave <n> not built in this version into record.md for waves 8, 11 and 12: intake writes the three lines from a data list of unbuilt waves, so that each ends_<wave>() holds from the start; test it on a real run, not only on fixtures; wave 13 reports outcome partial with the escalation wave <n> is not built for each.
- B-6 (key, count and name rule). design-spec.md:547 requires that the protocol test refuses a qa check-list line that holds a key, a count or a name; put that refusal and a paired negative in the protocol test task, and make the review-preparation task point at the protocol test by its right task number.
- B-7 (planned backlog). A story whose planned Status is backlog gets no approved row (design-spec.md:325): add it to the causes in the write-plan task, add its case to test_release_order.py (one case per rule and per closed reason, design-spec.md:884), and have the brief list such a story as start left to a person.
- B-8 (already-approved acceptance). The acceptance line of the write-plan task must say that an issue already approved gets none of the four watcher pieces (design-spec.md:349 and 883), not a re-read row for Approved; the re-read rule covers the other pieces.
- B-9 (brief and ruling approve refusals). The brief task and the approval task must name and test: the refusal with E-ITER-LIVE-STALE when the newest live read is not newer than the last build and its plan projection differs (merged-requirements.md:513, 982); the refusal with E-ITER-REVIEW-STALE when the hashes recorded when wave 9 ended differ from the current plan hash (merged-requirements.md:984), detected by comparing those recorded hashes with the current ones; the exit 5 wait with E-ITER-REVIEW-CAP while a Missing or Safety ledger row is not resolved, whose text lists the blocking row ids as target:ledger id with each row's strictest-member category and ends with a DECISION NEEDED: line (design-spec.md:178, 615, 782). One test for each.
- B-10 (replay prerequisites). The offline replay task must say how the replay satisfies the worker preflight and the guard checks without a real worker: a temporary home folder in which the shipped guard script and agent file are installed, the real guard script run on a payload for each worker read and edit so that its log lines are real, fixture text inserted into each run's own stubs by a test helper (a stub's text outside the fill markers must stay unchanged), and the session role played by the test, which calls the real superclaude review merge, verdict, revise and defer commands with the recorded ledger path and round. Nothing outside the temporary folder may change.

Medium findings to repair where a task is touched anyway:

- Depends-on lines must name every input a task needs: rulings need the state module; the card task needs the snapshot verbs (keys.tsv); the review preparation task needs intake and its amend mode; selection needs carryover.tsv and ongoing.tsv; live needs the intake facts; the watcher-name test needs the example config fixture and its path.
- Add the missing acceptance cases: a round that files a finding again keeps the row open; ruling approve refuses on an unresolved Missing or Safety row; a protocol-test negative for an agent copy without onFailure block.
- The name test reads ALLOWED_STATUSES from src/superclaude/cli/issue_watch/predicates.py (line 435), not from launch.py; launch.py holds READY_STATUS, STAGE_OF_STATUS and PIPELINE_ARGS.
- The status verb: the design lists the status verb under I-1 and per-call status reports under I-3 and contradicts itself (design-spec.md:110, 459, 562, 925, 927); build the status verb with one status report per call, as design-spec.md:110 and 459 read, and record the choice in the result file.
- The review engine calls (merge, verdict, revise, defer) are run by the session through Bash; the driver only builds paths and reads the JSON the engine writes (design-spec.md:605, 612). Do not ask apply or publish-prep to refuse in I-1 (those verbs are not registered); a shared helper that makes brief and ruling approve refuse on an unresolved Missing or Safety row is what the later verbs will call.
- The no-em-dash check on render.py output needs a case in the render and status test.
- A change found by live after a review that is neither a ruling nor drift (an assignee or a Status changed on GitHub) starts a new ledger like other changes from outside the loop.
- Wave 4 ends on a no-pairs record with no ledger; its end check reads the ledger only when link slices exist.
- A release.status_word of backlog keeps the watcher route and plans no approved row; the brief says so.

Notes (do not spend text on them): the turn-end marker test passes with the command file absent, so say only that the full suite runs in the registration task; an empty refusal clause for unbuilt verbs; a fixture branch string, to be built from the fixture config's pattern; the agent body may name the re-check prompt kind but says its template arrives with wave R; task size.
```

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/TASK-WF-buildIncrementI1-20261212-050455.md:1-28

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildIncrementI1-20261212-050455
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
```

### .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/TASK-WF-buildIncrementI1-20261212-050455.md:298-340

```markdown
## Task 25: Build the approval brief and the approval ruling

Depends on: Task 18, Task 21, Task 24

Extend `iterplan.py` with `brief` and `ruling approve --message M --at T --by ID --channel chat|relay [--relayed-by NAME]`; create `<skill>/templates/build/approval-brief.md` (class B). Implement design sections 10 and 11 and DV1: `brief` builds `approval-brief.md` once review and live read are current and refuses with `E-ITER-LIVE-STALE` (exit 4) when the newest live read is not newer than the last build and its plan projection differs from the one the build used (REQ 7.5, merged-requirements.md line 513), with `E-ITER-REVIEW-STALE` (exit 4) when the hashes recorded when wave 9 ended differ from the current plan hash (detected by comparing those recorded hashes with the current ones), and with exit 5 and `E-ITER-REVIEW-CAP` while a Missing or Safety ledger row is not resolved, the wait text listing the blocking row ids as `<target>:<ledger id>` with each row's strictest-member category and ending with one `DECISION NEEDED:` line (design-spec.md lines 178, 615 and 782). It also refuses when its first line lacks the plan code, the models and the reviewer-model statement (D12, D25: every reviewer runs on the same model as the workers, independence rests on a fresh context and a different prompt, this differs from the review panel's rule of a different model class, and the person may decide otherwise), or when a `watcher` story is planned without the mandatory watcher paragraph (what `Approved` lets the watcher do, the coordinator must be running, `without approved`, the models, counts per write kind leaving re-read and `left-alone` rows out, each story's Pipeline level with its reason and the four card facts beside it (kind, size, gate, architecture change), the stories deferred by the cap, the stories held back by a prerequisite, the repositories not watcher-ready, the stories left to a person including a story whose planned Status is `backlog`), or when a "Left alone" section is missing while `apply-plan.tsv` holds a `left-alone` row (one line per piece: "already set to X; the plan wanted Y; left alone" with `blocks Approved`, and the other-assignee line naming the `assignee-remove` ruling). In I-1 the "what yes writes" part opens with "Approval records your go; nothing is written to GitHub until increment I-2", lists planned restricted rows (no handoff folder exists), names each story's launch route and says "claim it by hand" for a `manual` story, says a recorded `move` ruling moves nothing on the board in this version, and shows the features and tasks view of design section 11 (theme-to-feature table, themes in Other, `meaning` themes offered as `features[].themes` additions, task list per person, shared themes with their split rule, proposed task merges). `ruling approve` records an exact line `approved ap-<run id>-plan-<plan code>` with optional `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`, bound to the plan hash, with its channel and relay name, refusing anything else (`E-ITER-APPROVAL-REFUSED`), a non-approver (`E-ITER-NOT-APPROVER`), a stale hash (`E-ITER-APPROVAL-STALE`), a stale review (`E-ITER-REVIEW-STALE`), and an `accept-findings` naming a row whose strictest category is not `other`.

Acceptance criteria:
- A test file `tests/skills/iteration_plan/test_brief.py` shows `brief` refusing for each missing part named above and one separate test each for `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE` and the exit 5 review-cap wait with its row ids, strictest categories and `DECISION NEEDED:` line, each beside a passing brief, and the opening sentence about I-2 present.
- `test_rulings.py` additions show `ruling approve` accepting the exact line from channel `chat` and from `relay` with a name and quoted line, and refusing a paraphrase, a wrong plan code, a non-approver, and an `accept-findings` of a `safety` row.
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
| INF-005: waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, b | T25 | containment | 0.6923 |
| INF-006: wave 13 with the status verb, templates/build/result.md and tests/skil | T26 | containment | 1.0 |
| INF-007: run folder, rulings, state, resume, lock; static and script tests with | none (best T8) | none | 0.5455 |
| INF-008: the read side of the release pieces (DV6) including plan-writes for al | T21 | containment | 0.7692 |
| INF-009: test_names_match_watcher.py, the rule cases of test_release_order.py a | T21 | containment | 0.8333 |
| INF-010: features and tasks of section 7.2 | T18 | containment | 1.0 |
| INF-011: the revision 3f review loop on the shared review engine for the links  | T24 | containment | 0.6667 |
| INF-012: the reviewer-model brief line, the guard's copied secret lists with te | T10 | containment | 0.6667 |
| INF-013: the carry-over read of /sc:closeout's not-done note and the widened te | T9 | containment | 0.7778 |
| INF-014: Rulings that stand: the approver's move ruling stays, and any already- | T21 | containment | 0.6875 |
| INF-015: Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action jou | none (best T23) | none | 0.3913 |
| INF-016: unbuilt waves report 'wave <n> not built in this version' as section 1 | T26 | containment | 0.7 |
| INF-017: I-1 writes nothing to GitHub; tests use a fake gh. | T25 | containment | 0.625 |
| INF-018: Never hardcode a branch name into any skill or test: resolve the pull  | none (best T23) | none | 0.5 |
| INF-019: Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its by | T30 | containment | 0.7222 |
| INF-020: the I-1 builds list is the I-1 row of the table in its section 15 (Bui | T25 | containment | 0.6 |
| INF-021: Write a new plan that repairs every blocking finding below, repairs th | none (best T23) | none | 0.3333 |
| INF-022: Every task must stand alone: name each file and each design section it | T25 | containment | 0.75 |
| INF-023: In the new plan build live and plan-writes before the review round pre | T23 | containment | 0.9 |
| INF-024: prepare qa for the plan target refuses with an existing code (E-ITER-L | T23 | containment | 0.8 |
| INF-025: plan-writes rewrites apply-plan.tsv only when an input changed and a r | T21 | containment | 1.0 |
| INF-026: the state module lists apply-plan.tsv among the inputs of wave 9 so th | T4 | containment | 0.6923 |
| INF-027: The new plan has prepare qa compute the ledger path from the input has | T23 | containment | 0.7778 |
| INF-028: Do not put into the protocol test a case that the wave 12 publish step | T28 | containment | 0.6667 |
| INF-029: Write a test that a move ruling yields no Iteration write over a set v | T21 | containment | 0.75 |
| INF-030: The result file records this choice as an interpretation for the coord | none (best T25) | none | 0.4286 |
| INF-031: intake writes the three lines from a data list of unbuilt waves, so th | T26 | containment | 0.6875 |
| INF-032: wave 13 reports outcome partial with the escalation wave <n> is not bu | T26 | containment | 0.8889 |
| INF-033: put that refusal and a paired negative in the protocol test task, and  | none (best T28) | none | 0.4167 |
| INF-034: add it to the causes in the write-plan task, add its case to test_rele | T21 | containment | 0.6667 |
| INF-035: The acceptance line of the write-plan task must say that an issue alre | T21 | containment | 0.6667 |
| INF-036: the refusal with E-ITER-LIVE-STALE when the newest live read is not ne | T25 | containment | 0.9091 |
| INF-037: the refusal with E-ITER-REVIEW-STALE when the hashes recorded when wav | T25 | containment | 0.9091 |
| INF-038: the exit 5 wait with E-ITER-REVIEW-CAP while a Missing or Safety ledge | T25 | containment | 1.0 |
| INF-039: a temporary home folder in which the shipped guard script and agent fi | T27 | containment | 1.0 |
| INF-040: fixture text inserted into each run's own stubs by a test helper (a st | T27 | containment | 0.8667 |
| INF-041: the session role played by the test, which calls the real superclaude  | T27 | containment | 0.9412 |
| INF-042: Nothing outside the temporary folder may change. | T12 | containment | 0.8 |
| INF-043: build the status verb with one status report per call, as design-spec. | T26 | containment | 0.8571 |
| INF-044: The name test reads ALLOWED_STATUSES from src/superclaude/cli/issue_wa | T22 | containment | 0.9167 |
| INF-045: A change found by live after a review that is neither a ruling nor dri | T23 | containment | 0.6842 |
| INF-046: Wave 4 ends on a no-pairs record with no ledger; its end check reads t | T15 | containment | 0.6667 |
| INF-047: A release.status_word of backlog keeps the watcher route and plans no  | T21 | containment | 0.9091 |
| INF-048: Add the missing acceptance cases: a round that files a finding again k | T24 | containment | 0.6364 |
| INF-049: The no-em-dash check on render.py output needs a case in the render an | none (best T26) | none | 0.4444 |
| INF-050: Depends-on lines must name every input a task needs | T23 | containment | 0.6667 |

