ca2d47409cfd788b698cb9231ae7e4ef4bc5cfb8
Review one task for spec compliance.

Task brief: ## Task 4: Map the existing fixtures to the scale grid

Write `./artifacts/scale-grid-inventory.md` in this package. Inputs: the `make_rows` helper, defined in `tests/observe/conftest.py` (near line 179), and its callers in `tests/observe/test_fixtures.py` (`make_rows(50, 5)` near line 289 and the size pairs after it), and the fixture variants in `src/superclaude/cli/observe/fixtures/` (`base`, `uneven`, `shared-unmapped`, `historical`, `duplicate-out-of-order`, `missing-fields`, `source-loss` and the others in that folder). The grid is 5, 8 and 10 Runs against 50, 80 and 100 sessions, with these cases: uneven ownership, shared or unmapped worktrees, historical records, duplicate and out-of-order events, stale sources and missing fields. For every cell and case, record the test that covers it, or "missing". Synthetic Run counts are never described as real orchestrator capacity.

Acceptance criteria:
- T4.AC1: `./artifacts/scale-grid-inventory.md` lists all nine size cells and all six cases, each with a covering test name from `tests/observe/` or the word "missing".
- T4.AC2: Every statement about coverage names a test file and test function that exists on this branch.
- T4.AC3: The file names `tests/observe/conftest.py` as the home of `make_rows` and `tests/observe/test_fixtures.py` as a caller, and says in one sentence that synthetic Run counts are not real capacity.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: ca2d47409cfd788b698cb9231ae7e4ef4bc5cfb8
Diff against the start snapshot: 
The diff is empty on purpose: the deliverable of this task is the new file /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md (it lives under .dev/tasks, which the product diff leaves out). Read it in full; it is the evidence, and its contents are:
# Scale-grid inventory (Task 4)

Synthetic Run counts and session counts in this grid are test inputs. They are not real orchestrator capacity.

Where the pieces live: `make_rows(n_rows, n_runs)` is defined in `tests/observe/conftest.py` (line 179); `tests/observe/test_fixtures.py` is a caller (lines 289 and 293). The render helpers `generated_view`, `fixture_view`, `policy_for` and `screen_lines` are in `tests/observe/test_render.py` (lines 35 to 61). The fixture variants are the JSON files in `src/superclaude/cli/observe/fixtures/`.

## Size cells (5, 8, 10 Runs against 50, 80, 100 sessions)

Covering test for all nine cells: `tests/observe/test_render.py::test_matrix_lines_fit_counts_are_k_of_n_and_overflow_names_the_total` (lines 99 to 118). It is parametrized over `n_rows` in 50, 80, 100 and `n_runs` in 5, 8, 10 and the widths 160, 116, 80, and it builds even ownership through `make_rows`. It uses the default screen policy only: no NO_COLOR run and no ASCII run.

| Cell (sessions, Runs) | Even ownership at 160, 116, 80 columns | NO_COLOR render | ASCII render |
|---|---|---|---|
| 50, 5 | test_matrix_lines_fit_counts_are_k_of_n_and_overflow_names_the_total | missing | missing |
| 50, 8 | same test | missing | missing |
| 50, 10 | same test | missing | missing |
| 80, 5 | same test | missing | missing |
| 80, 8 | same test | missing | missing |
| 80, 10 | same test | missing | missing |
| 100, 5 | same test | missing | missing |
| 100, 8 | same test | missing | missing |
| 100, 10 | same test | missing | missing |

`tests/observe/test_fixtures.py::test_make_rows_spreads_rows_over_distinct_runs` (line 288) checks the generator itself for (50, 5), (50, 10), (100, 8) and (80, 5).

## Cases

The six cases exist as fixture variants of fixed size, with shape tests and replay tests. Measured rows and Runs of the first cycle of each variant: `base` 80 rows over 8 Runs (grid cell 80, 8); `uneven` 80 rows over 5 Runs (run-a 60, run-b to run-e 5 each; grid cell 80, 5); `shared-unmapped` 3 rows over 2 Runs; `historical` 9 rows over 3 Runs; `duplicate-out-of-order` 4 rows over 1 Run; `missing-fields` 5 rows over 2 Runs (one row has no Run); `source-loss` 5 rows over 1 Run (later cycles fail); `golden-stale` 100 rows over 3 Runs (later cycles fail). Only `uneven` at (80, 5) and `base` at (80, 8) coincide with a grid cell. For every other case-and-cell pair no test builds the case at that cell, so it is "missing"; for `uneven` at (80, 5) the covering tests are named in the table, and they parse the fixture through a cycle but do not render it at 160, 116 and 80 columns, so that render is "missing".

| Case | Variant | Covering tests at the variant's own size | At the nine size cells |
|---|---|---|---|
| Uneven ownership | `uneven` | tests/observe/test_fixtures.py::test_uneven_shared_historical_and_missing_variants_have_their_shapes (60 rows in run-a); tests/observe/test_collector.py::test_every_other_variant_runs_through_a_cycle | cell (80, 5): fixture shape and cycle parse covered by the two tests, render at 160, 116, 80 missing; the other eight cells missing |
| Shared or unmapped worktrees | `shared-unmapped` | the same two tests | missing |
| Historical records | `historical` | the same two tests; `show_historical` is also exercised on `base` in tests/observe/test_render.py::test_every_line_fits_the_width_for_the_base_variant | missing |
| Duplicate and out-of-order events | `duplicate-out-of-order` | tests/observe/test_fixtures.py::test_duplicate_variant_has_duplicates_untimed_rows_and_a_backward_timestamp; tests/observe/test_collector.py::test_duplicate_variant_counts_duplicates_and_flags_the_backward_timestamp | missing |
| Stale sources | `source-loss`, `golden-stale` | tests/observe/test_collector.py::test_source_loss_fixture_publishes_failing_cycles_that_keep_the_last_good_snapshot; tests/observe/test_render.py::test_the_framed_ledger_screen_never_exceeds_the_height (`source-loss` is in `LEDGER_VARIANTS`); tests/observe/test_golden_contract.py replays `golden-stale` (lines 114 and 350) | missing (no variant is a grid cell) |
| Missing fields | `missing-fields` | tests/observe/test_fixtures.py::test_uneven_shared_historical_and_missing_variants_have_their_shapes; tests/observe/test_render.py::test_the_framed_ledger_screen_never_exceeds_the_height (`missing-fields` is in `LEDGER_VARIANTS`) | missing |

Counts above were measured by loading each variant's JSON; `base` (80 rows, 8 Runs) and `uneven` (60 rows in run-a) also match `tests/observe/test_fixtures.py` lines 91 and 111.

## What Task 5 adds

Every cell above marked "missing": the six cases at each of the nine size cells at 160, 116 and 80 columns (including the render of `uneven` at (80, 5)), and the NO_COLOR and ASCII renders of the nine size cells.

Delta diff from the previous reviewed tree (empty on the first review): The inventory file was changed after the first review (measured variant sizes added, cell (80, 5) marked for uneven, golden-stale test cited); the delta is the difference between the contents shown in the first review and the contents above.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md:27 anchor=src/superclaude/cli/observe/fixtures/uneven.json (80 rows over run-a 60, run-b to run-e 5 each) chk=y,y,n,n family=case-cell-claim fix=measure the variants and mark covered the case-cell pairs a variant matches first=A1 origin=new: blanket "missing" for every case at every size cell is false for uneven at (80,5); variant sizes were not measured.

Saved-probe re-check hit locations (may be empty): 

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
