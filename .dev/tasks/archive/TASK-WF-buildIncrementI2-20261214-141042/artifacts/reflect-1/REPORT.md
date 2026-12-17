# Reflect report (UC-1, pre-execution): plan TASK-WF-buildIncrementI2-20261214-141042

Status: partial (shortened review, see "How this review was run"). Verdict: FAIL, 15 blocking findings.

Spec: `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-141042/source.md`. Tasklist: the plan beside it (20 tasks, 7 phases). Mode pre. Tier reached 2 (the spec carries no requirement IDs, so Step 1B.2b `coverage_degraded: parsed-sparse` forbids a Tier 1 stop).

## How this review was run

Three fresh read-only `reflect-reviewer` agents on three model classes (sonnet, haiku, opus) with three lenses (code-fact accuracy and ordering; coverage and safety; design fidelity and feasibility), each reading the repository itself. The reviewers returned their findings as text (they have no Write tool); the merged list below is the orchestrator's summary of those three returns, and the `reviewer-cards/` folder is empty on purpose. Not done, said plainly: no blind calibration agent, no `sc-adversarial-protocol` debate (the findings were merged and de-duplicated by the orchestrator by hand, so `merge_method` is not `adversarial` and no convergence score exists), no separate evidence-validator agent (the orchestrator re-Read the three claims it relied on first: `FakeGh.write_calls` in `tests/skills/iteration_plan/conftest.py`, the `apply` assertion in `tests/skills/iteration_plan/test_driver.py` lines 76 to 95, and the live-smoke gating in `test_live_smoke.py`). The review is advisory.

## Requirement coverage (Step 1B.0, Pass 2 inferred rows)

28 inferred requirement rows (INF-001 to INF-028) from the source: wave 11 apply, the guard, ready-check, journal, re-read rows, drift, restricted writes, count rule, the named tests, five replay negatives, the smoke test, four follow-ups, four earlier follow-ups, the security rule, the `move` and Status assumptions, the hard limits, the I-3 and ClickUp exclusions, registrations, plain English, not-in-scope. All 28 map to a task; the reviewers found the gaps below inside that mapping (coverage_pct_union 1.0 by mapping, with 4 requirements only partly met: INF-004/008 counts in escalations, INF-003 failed blocker read, INF-024 scan scope, INF-023 build-time live safety).

## Findings (merged, de-duplicated)

Blocking (15):

- F1 Blocking (Decision), tasks 6, 9, 10, 13, 14, 16, 17: `FakeGh.write_calls()` does not see `gh project item-add` or `item-edit`, so the "no write call" and "exactly N" checks pass for four of the eight kinds without proving anything. Extend it first, with a paired test. (R1-F4, R2-2, R3-F1)
- F2 Blocking (Decision), tasks 9, 15: registering `apply` breaks `test_driver.py::test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version`, and Task 9's own acceptance runs `test_driver.py`. Task 9 must rewrite it. (R1-F1, R2-4)
- F3 Blocking (Decision), task 15: removing wave 11 from `unbuilt_waves` also breaks `tests/skills/test_iteration_plan_return_contract.py` lines 117 to 123 and 231 to 261, the fixture `tests/skills/fixtures/iteration_plan_return/partial.md`, `test_intake.py` lines 289 to 291 and `test_replay_fixture.py` lines 299 to 301; the plan names only two and leaves `test_intake.py` out of every acceptance command until Task 20. (R1-F2)
- F4 Blocking (Decision), task 20: `tests/skills/test_iteration_plan_protocol.py` holds `UNBUILT_REFS` with "apply" (line 32), requires the word "Scaffolding" and the 25-line cap for those refs (lines 146 to 154) and edits apply.md (line 609 to 612); the task never moves apply to the built refs. (R1-F3)
- F5 Blocking (Decision), tasks 9, 16, 17: `qa.plan_stale` marks the plan stale after any newer live read, and Task 9 needs a live read later than the approval; the only working order is approve, `live`, `plan-writes` (bytes unchanged), `apply`. Task 17's replay sequence and the passing cases of Tasks 9 and 16 must say so. (R1-F5, R2-3)
- F6 Blocking (Decision), tasks 13, 15: the count rule ("approved keys minus skipped-closed minus restricted iteration rows") never adds up for a carried-over story whose Iteration stays another value (a `left-alone` iteration row), so `apply` would exit 1 and wave 11 never end; also subtract left-alone iteration rows and rows dropped by `without` or switched off, each listed by key. (R3-F2)
- F7 Blocking (Decision), tasks 13, 15, 17: the exit code of a run with `restricted` or `skipped-closed` rows is not stated; state exit 0 with escalations when the counts add up. (R3-F3)
- F8 Blocking (Missing), tasks 10, 13, 16: an issue approved after planning would still get the trigger label (which voids that approval); `apply` must read `Approved` before the first watcher piece and journal the watcher rows `drift`, except where this run's own verified `approved` action is in the journal (a second run). (R3-F4, R1-F11)
- F9 Blocking (Missing), task 14: a failed blocker read after approval must report `blocked`, with a paired test (design 11.1 table, section 12). (R3-F5, R2-6)
- F10 Blocking (Decision), task 8: the `move` row for a key outside the plan needs its own `board-add` row when the issue is not on the board (design 11.1: every `requires` names a plan row); a `move` ruling whose value is a person is not an iteration; "effective" follows selection's latest-of-exclude-move-include rule. (R3-F6)
- F11 Blocking (Decision), task 6: the closed write set accepts an item edit of any Project; `Gh.write` must refuse an `item-edit` whose `--project-id` is not the id resolved for the configured organization and Project number. (R3-F7)
- F12 Blocking (Safety), tasks 18, 20: the smoke test writes when its settings are present, and both acceptance commands collect it; every build-time test run must clear all `ITERPLAN_LIVE_*` variables. (R2-1, label HIGH)
- F13 Blocking (Missing), task 15: board counts from the journal are not required in the escalations. (R2-5)
- F14 Blocking (Decision), task 14: "listed stories are not failures" contradicts "exit 1 when any story is listed"; failure only for stories this run approved that the watcher would skip or that are `blocked`. (R2-7)
- F15 Blocking (Missing), task 12: the `Approved`-write scan covers scripts and templates, design 11.2 says the whole skill folder; scan the whole folder with a planted negative in a ref file. (R2-8, label HIGH)

Medium (10), follow-up candidates, never repaired as such but the replacement plan avoids them: write validator needs a base for `tmp/`, a project-id check and the `--url` form (Task 6; the caller test belongs in Task 12); Task 3's named test files lack the qa fixture, which is in `test_review_loop.py`; Task 1 must overlay the `rows` state for the `closed` reason and keep the plan-facts rows of keys selected out; every new `gh api` text line (data file, refs) needs a row in the worker-contract table and that test belongs in Task 10 and Task 20 acceptance; the receipt must record the approval id in its `extra`, and counts and escalations come from the last journal state per action, not from every row (Tasks 13 and 15); `status --final` lock test wording (another session holds the lock); `readycheck.py` must never name `write`; `apply` should compare a fresh in-memory read before the first write (a closed issue is `skipped-closed`, any other change `E-ITER-LIVE-DRIFT`) or record the departure; `edited_after_approval` needs the comment and last-edited reads named; Task 10 and Task 17 are too big for one change.

Note (1): small wording fixes (the select ref sentence, "nine watcher checks" is eight plus the claim's blocker check, the `ctx` omits the Approved field ids, `SKILL.md` line 91, the stale check must come before the brief-file check in `_approve`).

finding_counts: blocking 15, label_high 2, medium 10, note 1.

## Grounding

Codegraph index state `unresolved` (interrupted index, caller edges incomplete); all evidence is Grep and Read. Reviewer confidence: 0.82, 0.95, 0.80.
