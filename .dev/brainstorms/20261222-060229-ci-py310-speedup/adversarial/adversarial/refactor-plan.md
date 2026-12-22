# Refactoring Plan: Merge into Base (Variant C)

## Overview
- Base: Variant C (blind label; `blind/variant-C.md`), selected by the validated hybrid scoring (combined 0.9667) and the debate-points tiebreaker (19 of 54).
- Incorporating strengths from: Variant A (`blind/variant-A.md`), Variant B (`blind/variant-B.md`), and the Round 3 closing requirement texts in `debate/round3-A.md`, `debate/round3-B.md`, `debate/round3-C.md`.
- Planned changes: 39
- Changes not being made: 30 (table below)
- Risk level: Medium (overall). Most changes insert new requirements; five restructure sections 3, 7, 8, 9, 10 and one renames a label everywhere.

### Instructions for the merge-executor (read before applying any change)
1. Work on a copy of `blind/variant-C.md`. Apply changes in the order given; they follow the base's section order. All paths below are relative to `.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/` unless they start with `/`, `tests/`, `.github/`, `docs/`, `src/`, `pyproject.toml` or `Makefile` (repository paths, kept exactly as written).
2. Text in a `>` block is the exact text to place (drop the `>` marker). The requirement ids in that text are already the merged ids. Do not copy any other id from the round files: Variant A's FR-006a, FR-006b, FR-007a, FR-004a, FR-010a, FR-016, NFR-010a, NFR-004a and revised NFR-006 are merged FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, NFR-010, NFR-011 and NFR-013; A's and B's NFR-003 (runner capacity) is the base's NFR-005; A's D8 is merged D9, A's D6 is merged D3.
3. New requirement ids: FR-013 to FR-023 and NFR-011 to NFR-015. Keep base ids FR-001 to FR-012 and NFR-001 to NFR-010 where they are. Insert each new FR after FR-012 in numeric order and each new NFR after NFR-010 in numeric order, unless a change says otherwise.
4. Every requirement keeps a check line. Change 7 renames the label to `Check:`; use `Check:` in every new requirement.
5. Provenance: put one HTML comment directly under every H2 and H3 heading and before every new or modified requirement bullet, in one of these forms: `<!-- Source: Base (original) -->`, `<!-- Source: Base (original, modified) - Change #N -->`, `<!-- Source: Variant A, Section <ref> - merged per Change #N -->`, `<!-- Source: Variant B, Section <ref> - merged per Change #N -->`, `<!-- Source: debate round3-<A|B|C>.md, <finding> - merged per Change #N -->`. Debate codes (INV-, C-0xx, S-0xx, X-0xx, U-0xx) appear only inside these comments and in the Assumptions subsection of Change 38, never in requirement text.
6. Keep every UNVERIFIED marker of the base. Keep every `UNVERIFIED` in inserted text. Do not round a number, change a line citation or add a number not given here.
7. Both readings stay open everywhere. Do not delete or weaken any "Reading A:" or "Reading B:" line of the base except where a change says so; the owner decision (does splitting count) is never answered.
8. Invariant gate: the merged file must contain the full texts of Changes 13 (completeness check), 15 (exclusion source), 17 (budget gate) and 28 (fail-closed propagation). Record their presence in `merge-log.md`.

### Base content to preserve (do not rewrite)
- FR-001 "NOT DEMONSTRATED, never PASS by substitution" and section 9's closing rule "No design may turn an unanswered decision into an assumed acceptance rule" (U-011, U-015).
- Section 5's "exactly 10 strategies", disjoint saved identifier manifests and the "Fair alternative" line of every strategy (U-012); the code-grounded S-09 and S-10 (U-013).
- FR-008 benchmark integrity, FR-009 outcome comparison before duplicate removal, FR-010 trigger/owner/failure response/destination evidence.
- Section 6 reconciliation by unique set and execution multiplicity and the seven outcome categories; "an interrupted run ... is incomplete evidence" (U-016).
- Section 7 "A moved check saves target-job time but not necessarily total runner work" and the separate measured/critical-path/observed fields (U-014).
- NFR-006 dependency declaration, NFR-007 fresh mirrors, NFR-008 paid-test opt-in and offline fixtures (U-017); section 2 analysis of the 100 s items and the 544 s file (C-016, X-002 won by C).

## Planned Changes

### Change 1: Source front matter and "Not checked" list (from Variant B)
- **Source**: Variant B, front matter (lines 1-16) and closing line 281.
- **Target**: Base, top of file before the H1 (insert) and after section 10's last line (append).
- **Integration point**: Insert this YAML block before the H1, then append the closing paragraph after the last line of section 10.
> ---
> spec: merged requirements for issue 1420, faster "Test on Python 3.10" job
> date: 2026-12-22
> sources: [seed-brief.md, enrichment/codebase-context.md, enrichment/research-deep.md, .dev/issues/1420/issue-summary.md, .github/workflows/test.yml]
> checked_in_debate: [".github/workflows/test.yml lines 8, 26-30, 47, 72, 80, 116-123, 137-142, 151-152, 191-200", "tests/identity/conftest.py lines 18, 48-57", "tests/identity/test_staging_parity.py lines 292, 334", "tests/identity/test_github_files_and_floors.py lines 30-66", "docs/developer-guide/branch-protection.md line 138", "tests/hooks/test_launch_level_guard.py lines 1029-1046, 1060, 1089-1096, 1299-1359, 2573, 3025, 3357", "tests/conftest.py lines 16-18, 42-49, 52-103", "tests/cli/test_verify_sync_hooks.py lines 7-15, 38-44", "pyproject.toml line 113", "_pytest/main.py in the local uv cache (Python 3.10), not the CI version"]
> ---

> Not checked by this specification: the pytest version CI resolves (`pytest>=7.0.0` is not pinned), the live GitHub ruleset and required checks, the default branch as read from `origin/HEAD`, hosted-runner resources, repository visibility and the account's concurrent-job limit, any per-test CI timing, and current xdist and pytest-split documentation. All are marked UNVERIFIED where used.

> H1, replace: # Requirements specification: faster Python 3.10 CI checks (issue 1420)
- **Rationale**: S-001 won by B (60%): machine-readable sources plus a closing not-checked list.
- **Risk**: Low - additive metadata.
- Revised after review (fix cycle 1): M9

### Change 2: Goals block (from Variant A, plus Variant B's G2 as a constraint)
- **Source**: Variant A section 1 Goals G1-G4; Variant B section 1 G2.
- **Target**: Base section 1, insert after line 8 ("Neither alternative is assumed sufficient before measurement.").
> Goals:
> - G1. Reach at least 5x lower elapsed time under whichever reading of section 2 the owner confirms; until then report both verdicts.
> - G2. Lose no protection silently: every dropped, merged, moved or reduced test is in the ledger (section 7), and everything kept still passes.
> - G3. Keep the speed-up from decaying: the completeness check (FR-013) runs on every push under both readings; under Reading A a new test file is placed automatically (FR-022); under Reading B durability rests on the completeness check and the per-item ceiling (FR-020). This does not promise that arbitrary suite growth always fits a fixed budget.
> - G4. Keep local and CI behaviour explainable: `make test` (`uv run pytest`, no xdist) still runs the full kept suite.
> - Constraint: remove waste and duplicated work before adding CI machinery; new machinery such as a job matrix must be justified by measured need.
- **Rationale**: S-004 won by A (66%); round2-A and round2-B agree the merged goals are A's G1-G4 with B's G2 as a constraint; round2-C asks to keep C's explicit uncertainty (the last sentence of G3).
- **Risk**: Low - additive.

### Change 3: Terms used (base weakness, clarity)
- **Source**: base-selection.md, criterion CLR-4 (NOT MET for C: xdist, worksteal, imm/inv, node identifier, mirrors, ROI undefined).
- **Target**: Base section 1, insert after the evidence list (after line 15).
> Terms used: **xdist** is the pytest-xdist plugin that runs tests in parallel worker processes (installed in the workflow only, not in the `dev` extra). **worksteal** is an xdist scheduling mode in which an idle worker takes pending tests from a busy one. **imm** and **inv** are pytest markers that select the swarm test groups run by the `swarm-marker-matrix` job. A **node identifier** (node id) is pytest's unique test name, `path::test[parameters]`. **Mirrors** are the `.claude/` copies of `src/superclaude/` built by `make sync-dev`, read by 89 test files. **ROI** is return on investment: the protection a test gives against its time cost. A **shard** is one of several parallel test jobs (Reading A); a **lane** is any separate job that runs tests; a **tier** is a lane on a later trigger (merge-only or scheduled); a **gate job** only combines other jobs' results.
- **Rationale**: scoring weakness found in both passes; no debate point opposes it.
- **Risk**: Low - additive.

### Change 4: Notation for W and the gate job (from Round 3)
- **Source**: debate/round3-C.md line 7; scoring-matrix A-002 (QUALIFY, 86%).
- **Target**: Base section 2, insert after line 32 ("Let B be ... shard job elapsed time.").
> Let W be the time from the first required job's start until all required results are available (the end of "Test Summary"). All job times include setup and teardown. A short result-combining (gate) job is never L or J: under Reading A, L is the longest test-running shard, and the owner must still confirm that reading. Queue delay and submission-to-required-results time are reported separately from W (NFR-014).
- **Rationale**: A-002 QUALIFY 86%: "never the combining job alone"; needed by Changes 13, 21, 31.
- **Risk**: Low - additive definition.

### Change 5: "Split in disguise" boundary as an owner proposal (from Variant A)
- **Source**: Variant A section 2 Reading B bullet 3 and D2; round2-B CHANGE B 6; round2-C item 8.
- **Target**: Base section 2, insert after line 41 (last Reading B bullet).
> - Proposal for the owner (decision D2, Reading B only): moving tests into another job that still runs on every push and pull request is a split in disguise and earns no Reading B credit. Removing a verified true duplicate (S-05) or an approved move to a merge-only or scheduled lane may lower J, but each is reported as a coverage change with its lost early detection disclosed, never as intrinsically faster test execution. Until the owner rules, this is a proposal, not an acceptance rule.
- **Rationale**: C-005 won by A (70%, unanimous); X-004 won by C (72%) supplies "never intrinsically faster"; U-003 INCORPORATE 3-0.
- **Risk**: Low - additive, keeps both readings open.

### Change 6: Components and FR-022 partition, Reading A only (from Variant A)
- **Source**: Variant A section 3 organising idea, boundary table, extension points, FR-004, FR-005, NFR-006 AC; round2-A CHANGE A 1; round3-A/B/C final positions.
- **Target**: Base section 3, insert a new `### Components` subsection after line 53 ("Each requirement applies ..."); insert FR-022 after FR-021.
> ### Components
> Three small, named components. (1) **Timing record**: per-test setup, call and teardown durations from a hosted run, kept as a committed file regenerated by one documented command (NFR-013). (2) **Partition, Reading A only**: which test files run in which shard and which run in an approved later lane, decided in one place a contributor can find from `pyproject.toml` or the Makefile; no file list is written twice (once in workflow YAML and once elsewhere). (3) **Completeness check, both readings**: proves on every push that no test was lost or run twice (FR-013, FR-014). Under Reading B there is no partition; durability rests on the completeness check and the per-item ceiling (FR-020). Alternative stated fairly: a hard-coded file list per shard inline in `test.yml` is fewer files on day one, but nothing notices when a new test file is added.
>
> | Component | Input | Output | Read by |
> |---|---|---|---|
> | Timing record | a finished hosted run's timing artifact | per node id: setup, call and teardown duration, outcome | partition; evidence file; ledger time-saved field |
> | Partition (Reading A) | non-importing inventory of `testpaths` files matching `python_files`, minus the exclusion source (FR-015); frozen timing record; ledger | per shard and per approved lane: a list of whole files | each shard; completeness check |
> | Completeness check | the inputs listed in FR-013 | pass or fail, naming missing, duplicated or unledgered files and ids | the workflow (fails the run) |

> - **FR-022, partition and new-file placement (Reading A only):** Shard and lane membership is computed from the frozen timing record in one place; a test file with no timing data is still run on every push and placed by a stated default (for example the mean duration); stale timing data may unbalance shards but never omits a test.
>   Check: a dry run of the partition step with one throwaway new test file places it in exactly one shard; a run with a deliberately stale timing file still passes FR-013; a reviewer can name the one file that decides where a given test runs.
- **Rationale**: S-002 won by A (77%), C-021 won by A (72%), U-001 3-0; all three Round 3 final positions limit the partition to Reading A and keep the completeness check under both.
- **Risk**: Medium - new subsection referenced by later changes.

### Change 7: One check label (shared tie S-003)
- **Source**: debate/round3-A.md INV-012 text ("S-003 uses one label, 'Check:'"), accepted unchanged in round3-B.md.
- **Target**: Base sections 3 and 4, every requirement (replace).
- **Integration point**: Replace each `Acceptance check:` with `Check:`. Do not change `Acceptance evidence:` in section 10.
- **Rationale**: S-003 TIE (85%); INV-012 closing text, A and B wording (2-1; C asks only for "actual text for the check-label tie").
- **Risk**: Medium - touches all 22 base requirements; wording only.

### Change 8: FR-002 collection cost split (from Variant B)
- **Source**: Variant B FR-002; Variant A FR-003.
- **Target**: Base FR-002 (replace the requirement line and its check).
> - **FR-002, comparable profiling:** Measure job setup, collection/startup, execution and teardown on GitHub runners before optimization, and split the time before the first result by source: Python import time, parametrize generation, conftest work and xdist worker start (methods: `-X importtime` with `--collect-only`, and `--noconftest`; the methods themselves still need validation), for the whole suite and for `tests/hooks/test_launch_level_guard.py`.
>   Check: baseline metadata, test timers, complete outcomes and run links exist, plus one table row per collection cost source with its seconds from a hosted run; a developer-machine result cannot satisfy this requirement.
- **Rationale**: C-014 won by B (64%, unanimous). B's "about half of the 90 s" ceiling is not imported (see Not made).
- **Risk**: Medium - modifies an existing requirement.

### Change 9: FR-006 empty shards and per-run enforcement (INV-017, LOW)
- **Source**: debate/round3-A.md LOW findings paragraph (INV-017), accepted in round3-B.md.
- **Target**: Base FR-006, append to the requirement line and to its check.
> Requirement, append: The partition never emits an empty shard or lane: the shard count is capped at the number of files, and a lane left empty by a drop is removed in the same change (pytest exits with code 5, no tests collected, on an empty selection; `_pytest/main.py` line 392 in the local cache). NFR-010 enforces this on every run: an empty shard fails its own job, the aggregators turn red, and an empty expected shard list is rejected before the matrix launches.
> Check, append: a dry run with a shard count larger than the file count produces no empty shard.
- **Rationale**: INV-017 FIX by all three; A's text, B accepts and adds the empty-list case to NFR-010 (Change 28).
- **Risk**: Low - additive.
- Revised after review (fix cycle 1): M2

### Change 10: FR-008 and S-03 benchmark corrections (factual corrections; X-006 tie text)
- **Source**: round2-A new evidence 1-2; round2-B new evidence 2 and X-006; round2-C new evidence 2; Variant B S-03 (1,166 ms).
- **Target**: Base FR-008 check (append); S-03 Basis (replace); S-03 Measure and Risk (append).
> FR-008 check, append: the real benchmark's own rejection path (its worst-call assertion, guard file lines 1321-1322) is exercised separately from the slow control (lines 1354-1359), because the control spins to a fixed 2x the limit after one guard run and does not depend on the run count; a sampling cut is a `reduce` ledger entry with owner approval.
> S-03 Basis, replace: the seed estimates roughly 402 s for the four cases (log timestamps). The code makes 1 untimed warm-up plus `runs` timed runs per case (guard file lines 1089-1096), 404 runs in all; the file comment states 0.5 to 0.9 s per 64 KB run and "about 4 minutes" for the four cases (lines 1030-1031); the worst observed CI maximum was 1,166 ms against the 3.5 s limit (lines 1033-1045). The cause of the 402 s figure is unresolved, and no requirement depends on it.
> S-03 Measure, append: fresh per-case setup/call/teardown timers with the warm-up counted; the `1MB-big` case measured on its own; the slow control (about 4 x 7 s) counted as a fixed cost that this strategy does not remove.
> S-03 Risk, append: `LARGE_RUNS = SPD_RUNS` (line 1032) ties the large cases' count to the shared count that feeds the other speed cases and the ratio loop (lines 1197-1275); a targeted reduction changes only the large cases' sampling.
- **Rationale**: C-011 won by C (80%) with the round 2 amendments; X-006 TIE (80%) merged requirement from round2-A, B and C; fixes the base's unqualified "roughly 402 s across the four approximately 100 s cases".
- **Risk**: Medium - modifies a strategy and a guard requirement.

### Change 11: FR-009 and S-05 swarm exclusion scope (from Variant A; factual correction)
- **Source**: Variant A S-06; round2-A evidence 4; round2-B evidence 4; diff-analysis X-001.
- **Target**: Base FR-009 (replace); S-05 Mechanism (append).
> - **FR-009, duplicate execution:** Remove swarm duplication only for node identifiers the swarm marker lanes actually collect (the lanes run only `tests/swarm/`, `test.yml` line 80). Marked tests outside `tests/swarm/` (36 `imm` or `inv` marks in four `tests/pr_submit/` files, for example `tests/pr_submit/test_auggie_fallback.py:55`) are not duplicates and stay in the per-push test job. A global `imm`/`inv` marker exclusion is not allowed.
>   Check: uncovered, multiply marked and unmarked cases are explicitly handled; because the lanes install `.[dev]` without xdist (`test.yml` line 72) and run without `-n` (line 80), equal outcomes per node id are shown, not assumed, before any duplicate is removed; moving them cannot silently disable a required pull-request gate.
> S-05 Mechanism, append: The exclusion covers only node ids the lanes collect; marked tests outside `tests/swarm/` stay where they are.
> S-05 Fair alternative, append: If S-05 is rejected after its trial, the overlapping node ids keep their `keep` ledger rows (section 7, FR-013).
- **Rationale**: X-001 won by A (92%), C-013 won by A (90%), U-002 3-0.
- **Risk**: Medium - modifies an existing requirement.
- Revised after review (fix cycle 1): M6
- Revised after review (fix cycle 2): N1 (S-05 Fair alternative agrees with FR-013 and the `keep` action)

### Change 12: FR-017 later-lane branch coverage (INV-007, MEDIUM)
- **Source**: debate/round3-A.md INV-007 (FR-010a), round3-B.md amendment, round3-C.md "FR, later-lane branch coverage".
- **Target**: Base FR-010, append "Later lanes also satisfy FR-017." to its requirement line; insert FR-017.
> - **FR-017, later-lane branch coverage:** Every approved later lane names its tested branch, trigger, responsible person and failure response. A merge-only lane triggers on push to `integration` (and `master`, `staging`, as `test.yml` lines 4-5 do); the simplest form is a job in `test.yml` with `if: github.event_name == 'push'`, which is never in the `needs` of a per-push aggregator (NFR-010), but no particular workflow-file layout is required. A cron schedule alone is not allowed, because GitHub runs scheduled workflows on the latest commit of the default branch (`master` per the project's branch structure; not read from `origin/HEAD`, UNVERIFIED), not on `integration`; a scheduled run, if added, checks out `integration` explicitly and records the commit it tested.
>   Check: after a merge to `integration`, the lane has a run on that commit, linked in the evidence file and containing the moved identifiers; the later-lane result stays visible and owned even though it is absent from the pull-request summary.
- **Rationale**: FIX by all three. Wording: A's requirement, B's simplest form, C's "no particular layout" (A and C did not require one file, 2-1) and C's check.
- **Risk**: Medium - new requirement.

### Change 13: FR-013 completeness check without a second collection (INV-019, HIGH)
- **Source**: debate/round3-B.md INV-019 text (FR-006a), with round3-A.md and round3-C.md amendments; Variant A FR-006 (C-007).
- **Target**: Base section 3, new FR-013; also append "FR-013 enforces this on every run." to FR-005's check.
> - **FR-013, completeness check without a second collection:** On every push and pull request, under both readings, a check reads only: (1) the committed partition or lane table (which also lists the swarm lanes) and a file listing of `testpaths` matching `python_files` (`pyproject.toml` lines 108-109), made without importing, minus the exclusion source (FR-015); (2) the collected and deselected node ids each test job records in-process during its ordinary collection (deselected ids through a `pytest_deselected` hook), recorded explicitly rather than inferred from an executed-test report; (3) the collected node ids recorded under (2) by every per-push test job (the one big job or each shard, and the swarm lanes), read together in one comparison so that a node id collected by two per-push lanes is visible; the swarm lanes write no such record today (`test.yml` line 80 has no report option), so each gets the same recording step, and its cost counts in that lane's time; (4) the machine-readable ledger (FR-014), including the approved destination of each moved id. It fails when a test file is in no lane or in two (a file may sit in the big job and a swarm lane only when ledger rows account for the overlap at node level), when a deselected id that the lane's own marker expression, listed in the lane table, does not account for has no ledger row, when a node id runs in two per-push lanes without a ledger row, or when a ledger row names a destination lane that runs on the current event and that lane did not collect the id. For a destination on a later trigger (merge-only or scheduled lane), the per-push comparison checks the ledger rows against the approved assignment (the lane table's list for that lane) only; the lane's actual execution is proved by its destination run evidence (FR-017) at acceptance and on the lane's own trigger, not by an invented destination run for every pull request. It never runs a whole-suite `--collect-only`. The check lands in the same change as one ledger row, action `keep` (a deliberately retained overlap, with the reason and approver), for every node id that the big job and a swarm lane both collect today, or after S-05 has removed those ids from the big job (their rows then being `move`); baseline runs record ids but do not evaluate the check.
>   Placement, Reading A: part (1) runs in the step that builds the shard lists, before any shard starts; part (2) runs as the last step of each shard and counts in that shard's time; part (3) runs in "Test Summary", or in a "Test on Python 3.10" gate job that also needs the swarm lanes, outside L and inside W.
>   Placement, Reading B: parts (1) and (2) run as the last step of the one job and count in J; only part (3), a report comparison that runs no tests and no collection, runs in "Test Summary", outside J and inside W.
>   The check-cost budget for each in-job step is fixed before candidate timing results; this specification proposes at most 10 s (its own number, not sourced; the owner may change it, D13). The recording hook and flags also run in the baseline runs, or are measured with and without, so their cost is not hidden in the after time. The transfer (upload and download of the records) and the checkout the reading job needs are measured too and charged to their actual jobs and to W.
>   Check: in every final run each in-job check step's time is recorded and within the fixed budget; the transfer and checkout times are recorded per job and included in W; no per-push job runs a whole-suite collection; the baseline runs carry the same recording hook and flags; dry runs (one file removed from every lane, one file in two lanes without node-level ledger rows, one identifier collected by two per-push lanes without a ledger row, for example the big job and a swarm lane, one unledgered explicit `--deselect`, one ledger destination that runs on the current event and does not collect its id, one ledger row for a later-trigger lane that differs from the approved assignment (the lane table's list for that lane), one withheld current-run report, including a swarm lane's) each fail the required result; each later-trigger lane's destination run evidence (FR-017) exists at acceptance and for each run on its own trigger; the change that lands the check carries one `keep` row (or, after S-05, one `move` row) for every node id that the big job and a swarm lane both collect, and its first run passes; baseline runs carry the recording but report no check verdict.
- Revised after review (fix cycle 1): B1, B2, M1, M4 (later-trigger rule from round3-C.md INV-019: "Later-trigger destinations use approved assignments in a per-push comparison and actual destination execution evidence at acceptance and on their defined trigger, not an invented destination run for every pull request"; node-level duplicate clause kept and made evaluable by reading every per-push job's recorded ids)
- Revised after review (fix cycle 2): N1, M-N1, M-N2, M-N3
- **Rationale**: INV-019 HIGH, FIX by all three. B's wording is the base because B and C agree on placing the cross-lane part in "Test Summary" under Reading B (2-1 against A). Reading A list validation before shard launch is A's and C's (2-1). Explicit recording of collection is C's uncontested amendment. The 10 s default is A's and B's (2-1), with C's "fixed before candidate timing results". C-007 won by A (79%) supplies the per-run enforcement.
- **Risk**: Medium - additive, gate-critical; cross-referenced by Changes 6, 9, 14, 15.

### Change 14: FR-014 ledger as machine input (INV-010, MEDIUM)
- **Source**: debate/round3-A.md INV-010 (FR-006b) with round3-B.md one-source amendment.
- **Target**: Base section 3, new FR-014.
> - **FR-014, ledger as machine input:** The ledger (section 7) is one machine-readable file that is also the human table, with no second copy; one row per node id or file, with action and destination. FR-013 reads it, and any new ignore not in the exclusion source (FR-015), deselected id or unassigned file without a matching row fails the check. The acceptance-time comparison against the frozen baseline node-id list (FR-005, section 6) stays. A test file or function deleted in a later ordinary pull request is outside this per-push check; that risk is held by that pull request's reviewer (decision D14 records the alternative).
>   Check: a dry run adding one `--deselect` with no ledger row fails; the same with a row passes.
- **Rationale**: FIX by all three. A's and B's text (2-1 on keeping the later-deletion exception); C's durable manifest goes to D14 (Not made).
- **Risk**: Medium - new requirement.
- Revised after review (fix cycle 1): M3

### Change 15: FR-015 one exclusion source that also binds explicit paths (INV-015, HIGH)
- **Source**: debate/round3-A.md INV-015 requirement (FR-007a); check from round3-C.md "FR, safe test selection"; hook alternative from round3-B.md under round3-C.md's condition.
- **Target**: Base section 3, new FR-015; also append "FR-015 keeps it out of every parallel selection." to FR-007's requirement line.
> - **FR-015, one exclusion source that also binds explicit paths:** Paths that must never run in a parallel or shared run (today `tests/cli/test_verify_sync_hooks.py`, plus the `collect_ignore` entries of `tests/conftest.py`, lines 16-18) are listed in one place. Every command that passes explicit files or node ids to pytest for a parallel or shared selection (shard lists under Reading A; tier or lane lists under either reading) builds its list with those paths removed, because pytest does not apply `--ignore` or `collect_ignore` to paths named on the command line (in the local-cache pytest, `_pytest/main.py` lines 584-586 call the ignore hook only for paths that are not initial command-line paths; the CI pytest version is not pinned, so the exact CI behaviour is UNVERIFIED). The one legitimate exception is the isolated serial step, which names the serial file explicitly (`test.yml` line 142). As a second, mechanical guard, `tests/cli/test_verify_sync_hooks.py` fails at import with a named message when it is loaded inside an xdist worker (the `PYTEST_XDIST_WORKER` environment variable is set), before any hook file is touched; it executes only in its isolated serial step with no concurrent reader of that checkout. An ignore-collection hook over the committed partition (keeping recursion from `tests/`) may replace the filtered lists only after it proves equivalent exclusion, import-boundary and timing behaviour with the CI-resolved pytest version.
>   Check: for both readings, poisoned file and identifier inputs containing the serial file are rejected before parallel launch; optional excluded files (`sprint/test_property_based.py`) remain uncollected; a separate, deliberately bypassed worker import of the serial file fails with the named message before mutation, and `git status` shows no change under `src/superclaude/hooks/` or `.claude/hooks/`; the legitimate serial step keeps its identifiers and outcomes, with source and mirrors unchanged after failure cleanup.
- **Rationale**: INV-015 HIGH, FIX by all three. Filtered explicit lists are A's and C's first design (2-1 against B's hook default; C-015 won by A, 78%). C's check is used because it tests prevention and the last-resort refusal separately (A's single dry run forced the file past the filter). Line numbers 584-586 follow B and C (A read 581-583 in pytest 9.1.1).
- **Risk**: Medium - additive, gate-critical; requires a future edit to one test file, named as a requirement only.
- Revised after review (fix cycle 1): M5

### Change 16: FR-016 stable identities before pruning (INV-016, MEDIUM)
- **Source**: debate/round3-C.md "FR, stable identities before pruning" (adopts A's FR-004a and B's collision check).
- **Target**: Base section 3, new FR-016; also append "Follow FR-016 before any prune." to S-04's Measure line.
> - **FR-016, stable identities before pruning:** Freeze the baseline manifest and replace positional grid identifiers (loop-index ids in `tests/hooks/test_launch_level_guard.py` at lines 2573, 3025 and 3357) with stable case keys in a separate behaviour-preserving change; generate a complete one-to-one old-to-new map from parameter values plus stable occurrence keys where equal rows repeat, reject unmatched or colliding mappings, and remap or invalidate timing data before pruning. The prune change follows.
>   Check: the identity-only change preserves parameter values, assertions, outcomes and multiplicity, and its machine-made map has no unmatched or colliding ids; the later prune's missing identifiers equal exactly its approved ledger entries under either reading.
- **Rationale**: FIX by all three; C's wording is a superset of A's and B's.
- **Risk**: Low - additive.

### Change 17: FR-018 budget-closing gate (INV-027, HIGH)
- **Source**: debate/round3-B.md INV-027 text (A's FR-016 with B's amendments), with round3-C.md amendments; Variant A section 5 combination arithmetic; Variant B's R10 (not merged R10).
- **Target**: Base section 3, new FR-018; base section 8 last risk: replace its mitigation sentence with "Report an unmet target with FR-018's table; the arithmetic is a warning, not permission to delete more tests."
> - **FR-018, budget-closing gate:** After the baseline profile (FR-002), before any retained change lands, and again after the isolated trials, the evidence file holds a budget table from measured numbers only: required per-push work removal R = measured total worker-seconds minus workers x (B/5 minus measured setup minus measured collection and worker start); the measured ceiling of each strategy on its batch and on any further files it applies to; the gap R minus the sum of ceilings; and the remainder files ranked by measured cost with the cumulative share of R they hold. Savings are counted once: repeated setup, overlapping strategy effects and different execution loads are not added twice, and demonstrated savings are kept apart from optimistic ceilings. The ten strategy trials are required under both readings and are never by themselves the delivery plan.
>   Reading B: if the gap is positive, the owner is shown the table and work on remainder files starts only after the owner picks one route, quoted in the evidence file: (a) apply an already-tested mechanism to named remainder files (recorded per file, not an eleventh strategy); (b) ledgered moves or drops under section 7 and the owner's D2 boundary, or an explicitly approved collection-strategy replacement (section 5); (c) stop and report Reading B NOT DEMONSTRATED with the numbers. No route credits test work moved to another per-push runner as a single-job saving.
>   Reading A: the same table is computed for L at the chosen shard count; a positive gap is closed by the shard count (FR-023) and the large-item strategies, not by drops.
>   Orientation only (seed log-timestamp estimates, UNVERIFIED): R is about 3,130 - 460 = 2,670 worker-seconds against about 2,000 in the ten slowest files, so under Reading B the gap is at least about 670 even if all ten were removed (about 412 s, about 2.96x).
>   Check: the table exists with measured inputs and run links at both points; under Reading B with a positive gap, the owner's quoted route predates any change to remainder files; only final full-candidate hosted runs that satisfy the selected reading can produce PASS.
- **Rationale**: INV-027 HIGH, FIX by all three. B's text (C accepts B's ranked remainder and pre-landing escalation) plus C's non-double-counting and collection-replacement route. C-017 won by B (55%, B's R10 "report to the owner before any large drop"); S-008 won by A (76%, arithmetic reconciles).
- **Risk**: Medium - additive, gate-critical.
- Revised after review (fix cycle 1): M8 (B's R-id prefixed; the `>` text is unchanged)

### Change 18: FR-019 stable check names and workflow identity (from Variant A)
- **Source**: Variant A FR-010 and D5; Variant B FR-011 and R3; scoring-matrix A-006 (QUALIFY 84%); invariant-probe INV-009 and INV-021; round3-C.md note under INV-006.
- **Target**: Base section 3, new FR-019; base NFR-010 is replaced separately (Change 28).
> - **FR-019, stable check names and workflow identity:** "Test on Python 3.10" keeps reporting one final pass or fail result per run, and "Test Summary" still depends on all per-push test work. Under Reading A, shards get their own names and a gate job carrying the old name aggregates them under NFR-010; under Reading B the name stays on the single test job. A rename instead changes, in the same pull request, `tests/identity/conftest.py` (line 18, `CHECKS`), `tests/identity/test_staging_parity.py` (lines 292 and 334), `docs/developer-guide/branch-protection.md` (line 138, which compares the job names of the `Tests` workflow for equality with the latest merged pull request; six names today) and the live ruleset (UNVERIFIED; `.github/rulesets` holds no required-check entries). Any new or split workflow keeps every branch role in `on.push.branches` and `on.pull_request.branches` (`tests/identity/test_github_files_and_floors.py` lines 30-66) and a top-level `name` (`tests/identity/conftest.py` lines 48-57); that test lists only three workflows, so a new workflow file's branch lists are not checked automatically and need review.
>   Check: the pull request's `Tests` job-name list still contains "Test on Python 3.10" and "Test Summary"; `tests/identity/` passes; the branch-protection job-name comparison passes or its one expected change (the first change that adds jobs) is approved; the live required-check rules are verified before merge protection is claimed preserved.
- **Rationale**: C-012 won by A (76%); A-006 QUALIFY; fixes base NFR-010's generic wording (round2-C concession 4).
- **Risk**: Medium - new requirement naming repository files.

### Change 19: FR-020 per-item ceiling (from Variant B)
- **Source**: Variant B FR-009; round2-A and round2-B (overhead subtracted first).
- **Target**: Base section 3, new FR-020.
> - **FR-020, per-item ceiling:** No single test item in the measured job, or in any shard under Reading A, runs longer than a ceiling derived from the target after subtracting measured setup and collection overhead; the derivation is fixed before candidate runs (decision D15). A long item is a scheduling limit measured against that ceiling, not a predetermined floor that forces a rewrite.
>   Check: the after `--durations` artifact has no item above the recorded ceiling.
- **Rationale**: U-006 3-0; X-002 won by C (76%) supplies the last sentence. The ceiling value is a tracked decision, which answers B's CLR-1 weakness.
- **Risk**: Low - additive.

### Change 20: FR-021 local reproduction (from Variant A, check from Variant B)
- **Source**: Variant A FR-014; Variant B FR-012.
- **Target**: Base section 3, new FR-021.
> - **FR-021, local reproduction:** `make test` (today `uv run pytest`, no xdist, `Makefile` line 15) still runs the full kept suite. Under Reading A a developer can rerun one shard, and under either reading one approved tier lane, with one documented command named in `docs/developer-guide/test-suite-and-ci.md`.
>   Check: the documented command collects the same node ids as the CI shard or lane; `make test` collects the same node ids as the union of all CI lanes plus the serial file, minus `paid_real` skips.
- **Rationale**: C-025 won by A (67%), U-005 3-0; B's parity check is the more concrete anchor for the same requirement.
- **Risk**: Low - additive.

### Change 21: FR-023 evidence-led shard search (INV-024, MEDIUM)
- **Source**: debate/round3-A.md INV-024 text, round3-B.md amendment, round3-C.md "FR, evidence-led shard search".
- **Target**: Base section 3, new FR-023; append "Choose shard counts by FR-023." to S-02's Measure line.
> - **FR-023, evidence-led shard search (Reading A):** S-02 chooses the shard count from measured data. K_pred is the smallest count whose predicted L, from FR-002 totals plus per-shard setup and collection measured at each count tried (not assumed to be 90 s, because file-level selection changes it), is at most 0.9 x B/5 (0.9 is this specification's number, not sourced; the owner may change it, D13). The search tries K_pred - 2, K_pred and K_pred + 2 with valid nonempty assignments, capped by the concurrency limit recorded under NFR-005. Reading A is reported NOT DEMONSTRATED only if the largest count tried gains less than the run-to-run spread over the next smaller one, or a recorded concurrency cap or indivisible item stops the search; a truncated search never claims infeasibility. Reading B receives no target credit from this search.
>   Check: the K_pred arithmetic, the measured collection for each count tried and at least one count above K_pred (or the recorded reason it was unavailable) appear in the evidence file.
- **Rationale**: FIX by all three. A's rule with B's measured-collection amendment (A and B keep the 0.9 default, 2-1); C's no-infeasibility clause is additive.
- **Risk**: Low - additive.

### Change 22: NFR-002 repeatability and section 6 baseline protocol (from Variant B; INV-025, MEDIUM)
- **Source**: Variant B section 6 comparable-baseline rule; round2-B U-009 and C-020 handling; scoring-matrix A-001 and A-005; debate/round3-A.md INV-025 text with round3-C.md additions.
- **Target**: Base NFR-002 (replace); base section 6 "Comparable baseline and candidate", append after line 217.
> - **NFR-002, repeatability:** Before candidate results, fix matched baseline and final sample counts (proposed: at least 3 runs of the unchanged workflow on one fixed commit, the branch point, and the same number of final runs; decision D5), the summary statistic (proposed: median, with spread), exclusions and a finite extension rule. L stays the maximum over shards; its upward bias is conservative and is not corrected. The verdict states the margin (B/5 minus the median L or J) and the spread of the final and baseline values; if the margin is smaller than the larger spread, the verdict is BORDERLINE, and a run extension fixed with this rule before any result (for example 3 more final runs) decides it; if the extension cannot resolve it, the verdict is NOT DEMONSTRATED. The same rule applies to J under Reading B.
>   Check: raw samples, median, spread, margin, classification, reruns, exclusions and all extension runs are disclosed; neither reading passes from a cherry-picked fast run or a favourable historical baseline.

> Section 6 append: The baseline is a set of runs of the unchanged workflow on one fixed commit, started by `workflow_dispatch` (`test.yml` line 8). Hosted runs need an authorized launcher and a recorded publication route for their links; the brief reserves outward pushes for the coordinator, so the implementer does not start runs at will. The three historical runs (16m32s run 49876463915, 19m07s run 49810470205, 20m19s run 50974996309) differ by about 3.8 minutes, so a single run on either side cannot prove 5x; the target is one fifth of the agreed baseline summary (D5). After runs use the same trigger, runner label and number of runs, on the final commit, started close in time to the baseline runs where possible. The runner image version is read from each job's "Set up job" log and recorded. Timing output and completeness recording may themselves cost time, so the baseline uses the same reporting flags and hooks as the after runs, or is measured both with and without. Output flags (`-v` and `--color=yes` on the command line, with `-v` also in `addopts` at `pyproject.toml` line 113) are frozen before the instrumented baseline; changing them is an optional, separately attributed measurement, never one of the ten strategies and never buried in another trial. Per-item durations measured under one load are not transferred to another lane or shard; final configurations are remeasured.

> Section 6 insert, after the line "Store GitHub run and individual job links with all raw timing and outcome evidence; never invent future links.": The **evidence file** is the one record for the issue that holds these links and raw values together with the tables, quoted owner routes and verdicts that other requirements place there (for example FR-017, FR-018, FR-023 and NFR-010).
- Revised after review (fix cycle 1): M7
- **Rationale**: C-008 won by B (70%, unanimous); U-009 and U-008 3-0 (U-008 as a frozen flag, per round2-B and round2-C); C-020 won by B (72%) is integrated this way; A-001 QUALIFY 84%; A-005 REJECT 88% (remeasure). INV-025 FIX by all: A's text (B accepts; 2-1 over C's scaled spread) plus C's NOT DEMONSTRATED fallback and its application to J.
- **Risk**: Medium - replaces a requirement and adds a protocol paragraph.

### Change 23: NFR-003 flakiness (from Variant B)
- **Source**: Variant B NFR-001, NFR-002, S-03 (1,166 ms); Variant A NFR-002.
- **Target**: Base NFR-003 (replace).
> - **NFR-003, flakiness:** Do not introduce unexplained intermittent failures or relax timing limits merely because workers contend. No `--reruns`, retry plugin or `continue-on-error` is added to make a job pass. The known timing-sensitive tests are `test_speed_large_commands` (guard file; worst observed CI maximum 1,166 ms against its 3.5 s limit, lines 1033-1045), `tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds` and `tests/pipeline/test_gate_performance.py`. Proposed flake bar: 5 consecutive green runs of the final configuration (this specification's number, not sourced; decision D9).
>   Check: identical retained inputs pass repeated runs under the final scheduling load; the workflow diff contains no rerun, retry or `continue-on-error`; failures remain visible without automatic retry masking.
- **Rationale**: C-010 won by B (60%).
- **Risk**: Medium - replaces a requirement.

### Change 24: NFR-005 runner qualification (A-007)
- **Source**: scoring-matrix A-007 (QUALIFY 82%); Variant A and B NFR-003.
- **Target**: Base NFR-005, append to the requirement line.
> Runner labels prove neither public visibility, free billing nor unrestricted capacity; runner class, authorization, resources and queueing are recorded per run. The 4 vCPU and 16 GB figures for standard runners come from research and are UNVERIFIED (no GitHub runner page was read).
- **Rationale**: A-007 QUALIFY; C-023 won by C (72%) keeps C's record-don't-assume wording.
- **Risk**: Low - additive.

### Change 25: NFR-006 dependency details (factual correction)
- **Source**: round2-A evidence 3; round2-B evidence 1 and C-024 merge; Variant B NFR-005 order; Variant A NFR-001 script preference.
- **Target**: Base NFR-006, append to the requirement line; replace its check.
> Requirement, append: Preference order: no new package, then a workflow-only install, then the `dev` extra with both files updated; a small repository script is preferred over a new plugin when both do the job. A workflow-only tool gets a pinned range, as the existing `"pytest-xdist>=3.5,<4"` line does (`test.yml` line 29), and its resolved version is recorded from the `uv pip list` output the install step already prints (line 30). `make verify-deps` checks a separate environment resolved from `uv.lock` (`test.yml` lines 116-123), so its pass is not evidence about workflow-only installs.
>   Check: dependency verification passes for the `dev` extra; each workflow-only tool is declared with its reproducibility impact, pinned range and recorded resolved version, matched across paired runs.
- **Rationale**: C-024 won by C (75%) with A's and B's agreed additions; corrects the base check, which was empty for the workflow-only route.
- **Risk**: Low - modifies a check.

### Change 26: NFR-007 mirrors in every test job (from Variants A and B)
- **Source**: Variant A FR-008; Variant B NFR-004.
- **Target**: Base NFR-007 check, append.
> Every test-running job or shard in the changed workflow runs `make sync-dev` before pytest (89 test files read the `.claude/` mirrors).
- **Rationale**: concrete anchor shared by A and B; no debate point opposes it.
- **Risk**: Low - additive.

### Change 27: NFR-013 frozen comparisons and NFR-009 edit (INV-022, MEDIUM; INV-001, LOW)
- **Source**: debate/round3-A.md INV-022 (revised NFR-006, accepted in full in round3-B.md) with round3-C.md fingerprint list.
- **Target**: Base NFR-009, append to its check; new NFR-013.
> NFR-009 check, append: stale timing data is handled by the committed record's documented regeneration command, never by an automatic cross-run refresh.
> - **NFR-013, frozen comparisons:** The timing record is a file committed to the repository, regenerated by one documented command from a run's timing artifact and landed by an ordinary pull request; it is never fetched across runs at run time, so no cross-run token or fork access is needed. From the first baseline run to the last final run it is frozen. Every measured run records the fingerprints (hashes) of the test tree, timing record, assignment algorithm, resulting assignment and resolved tools, and all runs within one comparison arm share them. No automatic refresh or unrelated suite change may occur within an arm; differences between arms are only declared experimental changes (a shard-count trial may change the count, not its timing input or membership between repeat samples), and a new matched baseline is required after unrelated changes.
>   Check: fingerprints are listed per run and identical across the repeated final samples; shard-count trials share the frozen timing input; any regenerated timing input starts a new declared comparison rather than joining the old sample set.
- **Rationale**: FIX by all three; A's text plus C's additive fingerprints. Closes INV-001 (timing data unreachable on fork or first-branch runs). Replaces A's automatic refresh (C-021 won by A for placement, not for refresh).
- **Risk**: Low - additive.

### Change 28: NFR-010 fail-closed result propagation (INV-006, HIGH)
- **Source**: debate/round3-B.md INV-006 text (A's NFR-010a plus B's static assertion and empty-list case), with round3-C.md amendments.
- **Target**: Base NFR-010 (replace requirement and check).
> - **NFR-010, fail-closed result propagation:** Every job that turns other jobs' results into one required result ("Test Summary" under both readings; "Test on Python 3.10" when it is a gate job under Reading A) runs with `if: always()` and fails unless every job it needs reports exactly `success`; `failure`, `cancelled` and `skipped` all fail it. "Test Summary" needs every per-push job (every shard or the one job, any job that builds shard lists, both swarm lanes, `lint` with its serial hook step, `doctor-check`), directly or through a gate that follows the same rule. A job designed to be absent on some events (for example a merge-only lane) is never in the `needs` of a per-push aggregator; it has an explicit event policy instead of a blanket skipped-result exemption. A matrix's combined result is not proof that every expected shard existed: the gate also requires one complete current-run report (identified by commit, run attempt and shard) for each expected test execution, and an empty expected shard list is rejected before the matrix launches. A test in the existing workflow-parsing test file (`tests/identity/test_github_files_and_floors.py`, which already loads `test.yml` with `yaml.safe_load` at line 62) asserts these properties for every aggregator job in `test.yml`. Today `test.yml` line 199 rejects only `failure` and `cancelled`; the hole is latent because none of the four needed jobs has an `if`, and GitHub reports a job skipped by a condition as success.
>   Check: the static assertion passes on the changed workflow and fails on a copy with `skipped` removed from the condition; on a throwaway branch started through the coordinator, each induced case turns the affected required checks red, with run links in the evidence file. Reading A cases: one shard fails; one shard is cancelled; the list-building job fails; the list-building job emits an empty list; one shard report is missing or incomplete; one needed job is skipped by an `if`. Reading B cases: one needed job is cancelled; one needed job is skipped by an `if`; "Test Summary" turns red for every required dependency failure, while "Test on Python 3.10" (the single test job itself) turns red only for its own failure. A cancelled run is never counted as a passing measurement.
- **Rationale**: INV-006 HIGH, FIX by all three. B's wording, because it keeps A's text verbatim and adds the permanent static assertion C also accepts; C's two amendments are added (expected-shard report completeness, and the Reading B check, since the single test job does not depend on `lint`).
- **Risk**: Medium - replaces a requirement; gate-critical.

### Change 29: NFR-011 placement regression screening (INV-004, MEDIUM)
- **Source**: debate/round3-B.md INV-004 text (A's NFR-004a, amended) with round3-C.md guard.
- **Target**: Base section 4, new NFR-011.
> - **NFR-011, placement regression screening:** Every red result of a kept test in any run of the experiment window (baseline, trials, shard-count search, final runs) is logged with its run link and is either explained (a real regression fixed, or a named infrastructure failure) or blocks acceptance as a flake. Outcomes and cleanup for the same candidate are compared per node id under at least two declared placements: under Reading A the shard-count search supplies them; under Reading B one correctness run uses a different worker count. A placement-varied run is a correctness run; it enters a final timing sample only if it has exactly that arm's declared resources, placement and inputs. Process-local state exists today (the module global `_SPD_ROWS`, guard file line 1060; `sys.modules["worktree_cleanup"]`, `tests/worktree_cleanup/conftest.py` line 29). The report states the detection power: 5 green runs miss a test that fails 10 percent of the time with probability 0.9^5, about 59 percent; rarer flakes stay a documented risk held by the owner (D9).
>   Check: the flake log has zero unexplained red results; placement-varied runs are equal per node id, including failure cleanup; the final timing arm keeps fixed resources and placement.
- **Rationale**: FIX by all three. B's reuse of planned runs (A and B agree on placement-varied runs, 2-1) with C's rule that correctness runs do not silently become timing samples.
- **Risk**: Low - additive.

### Change 30: NFR-012 failure signal and early stop (from Variant B)
- **Source**: Variant B NFR-008; Variant A FR-009 and NFR-007.
- **Target**: Base section 4, new NFR-012.
> - **NFR-012, failure signal and early stop:** `--maxfail=3` early stop and `--tb=short` failure output stay available within each job or shard, or their replacement is recorded. A failure in any shard or lane names the failing test and its shard or lane in the job log, with its traceback, without downloading artifacts.
>   Check: a deliberately failing test on a throwaway branch, started through the coordinator, shows its name, shard or lane and traceback in the job log, and the early stop is visible.
- **Rationale**: C-019 won by B (72%); fixes the base's missing early-stop requirement (round2-C concession 7).
- **Risk**: Low - additive.

### Change 31: NFR-014 separate feedback-time claims (INV-026, MEDIUM)
- **Source**: debate/round3-A.md INV-026 text with round3-B.md and round3-C.md amendments.
- **Target**: Base section 4, new NFR-014; base section 6 "Final timing verdicts", append "Report W and its verdict under NFR-014." after line 246 (the last verdict line, "The final comparison must include ..."), so it covers both readings.
> - **NFR-014, separate feedback-time claims:** Under both readings, publish L or J, W, submission-to-required-results time, queue delay, each sibling job's duration and total runner work, all from the same baseline and final runs (no extra baseline runs). Report a fivefold verdict (PASS, FAIL or NOT DEMONSTRATED) for each comparable measure separately, W against one fifth of the same measure on the baseline runs, and name the job or queue that bounds W. W does not replace the L or J verdict; whether W is also an acceptance target is part of the owner's D1 question.
>   Check: each final run has three verdict lines (L or J, W, and the bounding job); a passing L or J with a failing W is labelled a test-job speedup, not fivefold faster developer feedback; later-trigger lanes are reported separately from per-event waiting.
- **Rationale**: FIX by all three; texts are additive to each other. C-009 won by C (72%) is preserved.
- **Risk**: Low - additive.
- Revised after review (fix cycle 1): M11

### Change 32: NFR-015 landing order and separable changes (from Variant B)
- **Source**: Variant B section 5 ordering principle and NFR-006; Variant A NFR-008; round2-B response C6; round2-C item 5.
- **Target**: Base section 4, new NFR-015.
> - **NFR-015, landing order and separable changes:** Isolated trials (FR-003) may all run against the same baseline in any order. Retained changes land waste removal first and restructuring last: retained simplifications such as duplicate removal (S-05), the benchmark (S-03), grids (S-04) and a collection replacement, if one is swapped in, land before final matrix balancing under Reading A, because a matrix balanced against durations those changes are about to alter is balanced twice; the one-flag S-01 change needs no ordering. This order requires no coverage reduction. Each retained strategy lands as its own change with its own before/after runs and can be reverted alone; no change mixes a test cut with a CI restructure.
>   Check: each strategy row links its own change and runs; the landing sequence and any deviation are recorded.
- **Rationale**: C-002 won by B (78%, unanimous); U-007 3-0. The floor argument for the order is withdrawn (round2-B response C2).
- **Risk**: Low - additive.

### Change 33: Section 5 introduction: swap rule, blocked trials, orientation table
- **Source**: round2-A, round2-B, round2-C swap rule (invariant-probe INV-028); scoring-matrix X-007; Variant A batch table and combination arithmetic (U-004, S-008).
- **Target**: Base section 5, insert after line 106 ("Expected savings are hypotheses ...").
> If FR-002 profiling shows a large, separable collection cost, a collection strategy replaces one of the ten entries with its own disjoint batch; the portfolio stays at exactly ten real trials and never gains an eleventh. A trial that cannot run safely stays blocked and is recorded as not yet tested; it is never counted among the ten tested strategies until it has a real bounded trial. A test is counted once even if it would fit two batches.
>
> Orientation only (log-timestamp estimates of run 50974996309 from the seed, not timers; the primary batches are the saved manifests below):
>
> | File or group | Approx. worker-seconds | Strategy |
> |---|---|---|
> | `test_launch_level_guard.py`, four speed cases | about 402 | S-03 |
> | `test_launch_level_guard.py`, rest | about 142 | S-04 |
> | `test_closeout_protocol.py` | 264 | S-01 |
> | `test_ccsession_tag.py` | 238 | S-02 |
> | `test_launch_level_pre_push.py`, `test_release_protocol.py`, `test_issue_orca_worktree.py` | 228 + 107 + 90 = 425 | S-08 |
> | `test_ccsession_tiers.py` | 176 | S-10 |
> | `test_release_testing_record.py` | 157 | S-06 |
> | `test_release_testing_file_tests.py` | 105 | S-07 |
> | `test_shadow_exit_script.py` | 91 | S-09 |
> | ten slowest files, total | 2,000 | |
> | remainder (about 996 files, including `tests/swarm/`) | about 3,130 - 2,000 = 1,130, about 282 s on 4 workers | S-05 (`tests/swarm/`), S-01 and S-02 added files, FR-018 routes |
- **Rationale**: C-001 won by C (70%) with widened batches; X-007 won by C (76%: "unsafe trials stay blocked, not counted as tested"); U-004 3-0; S-008 won by A (76%). Sums checked: 402 + 142 = 544; 544 + 264 + 238 + 425 + 176 + 157 + 105 + 91 = 2,000.
- **Risk**: Low - additive orientation, explicitly not primary batches.

### Change 34: S-01 and S-02 multi-file manifests and whole-file shard mechanism (from Variants A and B)
- **Source**: round2-C response 1; round2-A and round2-B on C-001; Variant A S-02 file lists; round3 drop lists ("node-id slices for sharding").
- **Target**: Base S-01 Batch (replace); S-02 Batch, Mechanism and Fair alternative (replace); S-01 Risk (append).
> S-01 Batch: `tests/skills/test_closeout_protocol.py` plus a saved set of remainder files (outside the ten slowest files, outside `tests/swarm/` and never the serial hook file), chosen from the FR-002 profile and saved before the trial; disjoint from every other strategy's manifest. Whole-suite effects are recorded as validation, not as the batch result.
> S-01 Risk, append: work-stealing splits a file's items across workers, so module-scoped fixtures repeat per worker.
> S-02 Batch: `tests/unit/test_ccsession_tag.py` plus a different saved set of remainder files under the same rules, disjoint from S-01's and from all other manifests. Whole-suite effects are recorded as validation, not as the batch result.
> S-02 Mechanism: trial a job matrix whose shards receive whole files through explicit file lists built from the recorded durations and filtered through the exclusion source (FR-015); a file is never split across shards by node-id slices.
> S-02 Fair alternative: full-suite collection with deselection (for example `pytest-split`) is simpler, but each shard then collects the whole suite; an ignore-collection hook over the committed partition is allowed only under FR-015's equivalence condition.
- **Rationale**: C-001 C (70%) with "widen scheduling manifests"; C-015 won by A (78%); fixes the base weakness that a one-file trial cannot prove a whole-suite scheduler (conceded round2-C).
- **Risk**: Medium - changes two strategy batches; keeps exactly ten and disjointness.

### Change 35: S-08 batch widened to the two uncovered slow files (from Variant B)
- **Source**: round2-B unresolved C-001 and new evidence 3; round2-C new evidence 1 and 3.
- **Target**: Base S-08 Batch (replace); Basis and Risk (append).
> S-08 Batch: `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py` and `tests/skills/test_release_protocol.py` (about 90 + 228 + 107 = 425 worker-seconds, log-timestamp estimates).
> S-08 Basis, first clause, replace "seed reports about 90 worker-seconds" with: seed reports about 90 worker-seconds for `test_issue_orca_worktree.py` (the original single-file estimate) and about 90 + 228 + 107 = 425 for the three-file batch
> S-08 Basis, append: the pre-push `repo` fixture (lines 387-404) builds a bare remote, a clone, commits and a push per test; the release `scratch` fixture (lines 587-592) calls `_make_repositories()` (line 242), which runs a bare init, a clone and a checkout. Whether time is spent in setup or test bodies is UNVERIFIED until setup timers exist.
> S-08 Risk, append: the pre-push `reset()` (lines 200-205) restores remote refs only, while cases delete the state directory and alter selector and data files (lines 797-828), so a shared instance plus reset is not isolation; `test_release_protocol.py` chooses stub or real record behaviour from the test name (lines 587-592), so preparation reuse preserves both modes and checks each independently.
- **Rationale**: C-003 won by C (70%, "widen immutable-preparation batch to omitted repository-building files"); fixes the base gap that two of the ten slowest files had no strategy.
- **Risk**: Medium - widens one batch; S-08 stays disjoint from the other nine.
- Revised after review (fix cycle 1): merge-log observation iii (stale 90 s figure)

### Change 36: Section 7 ledger table, five actions (Variant B's four plus `keep`, review fix N1) and approval split (from Variant B)
- **Source**: Variant B section 7 (fields table, actions, approval rules, ledger hygiene); round2-B response C3; round2-C response 6.
- **Target**: Base section 7: insert the table after line 254; replace line 261 ("Moving a verified duplicate ... not silently exempt.") with the approval paragraph; append the hygiene sentence after line 267. Keep lines 252-260 and 262-267 otherwise unchanged.
> Ledger actions are five: drop (deleted), merge (folded into another test or fewer rows), move (runs in another job, lane, trigger or schedule), reduce (still runs but checks less, such as fewer timed runs in S-03 or a smaller grid) and keep (a deliberately retained overlap: the node id still runs in two per-push lanes, for example the big job and a swarm lane, as FR-013 requires a row for). A `keep` row records the reason, the approver, the lanes that both run it and a review date or the condition that ends it (for example S-05 removing the id from the big job, which turns the row into `move`); the fields Protection lost, Why ROI is too low and Revert path do not apply to `keep` and read "not applicable (keep)", because nothing is removed. Pure renames with identical behaviour go in the FR-016 map, not the ledger.
>
> | Field | Content |
> |---|---|
> | Node ids | exact node ids before; for merges, the node id it folded into |
> | Action | drop, merge, move, reduce, keep |
> | Destination | for move: job or lane and its trigger; for merge: target test; for keep: the lanes that both run it |
> | Keep reason and end | for keep only: why the overlap is retained, and a review date or the condition that ends it |
> | Time saved | measured worker-seconds from the baseline timers, the estimated critical-path effect and the observed job effect, each with run links; never an estimate alone |
> | Protection lost | the failure no longer caught before merge, in one plain sentence |
> | Why ROI is too low | the specific reason (duplicate of a named test, benchmark not correctness, same decision path as a named row) |
> | Still covered by | the test or lane that still covers it, with proof, or "none" |
> | Strategy | S-01 to S-10 |
> | Implementer, reviewer, approver and evidence | names and a link to the approval |
> | Trigger conditions affected | events on which the item no longer runs |
> | Revert path | the commit to revert to restore it, and the rollback condition |

> Replacement for line 261: Proposed approval split (decision D4): a move or reduction whose "Still covered by" cites proof (the destination lane collects the same node ids, they pass there, and behaviour, trigger coverage and blocking status are preserved even where execution settings differ, for example the swarm lanes run without xdist) is approved by the reviewer of the change that makes it. Drops with "none" in "Still covered by", any actual coverage loss, weaker guard or security-hook sampling (for example the launch-level guard) and later execution cadence need the owner's explicit approval in chat or on the dashboard, quoted in the ledger. Equal identifiers and green outcomes alone do not prove equivalent protection. No entry is approved on estimated time saved alone. The owner's words (2026-12-16) are permission for the category, not approval of each specific drop.
> Hygiene, append: one ledger for the whole issue, appended per strategy change; each change's description links its rows.
- **Rationale**: S-009 won by B (75%), X-008 won by B (84%), C-006 won by B (70%), X-003 won by B (69%) with C's round 2 condition (behaviour, triggers, blocking status). Line 260 (owner approves until a delegate is named) stays and is consistent.
- **Risk**: Medium - restructures the ledger section.
- Revised after review (fix cycle 2): N1 (fifth action `keep`, its fields, and the not-applicable fields)

### Change 37: Section 8 as a numbered risk table with a Reading column (from Variant B)
- **Source**: Variant B section 8 layout; new risks from Changes 11-18, 28, 31.
- **Target**: Base section 8 (restructure).
- **Integration point**: Convert the 14 bullets, in order, into rows R1 to R14 of a table `| # | Risk | Reading | Mitigation |`, keeping each bullet's text (name in Risk, the rest in Mitigation). Reading column: R9 "Queue-bound shards" and R11 "Stale duration assignments" are A; R14 "Unattainable Reading B budget" is B (its mitigation already replaced by Change 17); all others are "A, B". Append rows: R15 a skipped or never-started job leaves required checks green (A, B; NFR-010); R16 explicit file lists bypass the serial-file exclusion (A, and B for lanes; FR-015); R17 the completeness check costs a second collection (A, B; FR-013); R18 a split breaks name-keyed identity tests or the branch-protection comparison (A, B; FR-019); R19 pruning renumbers loop-index ids and fakes drops (A, B; FR-016); R20 a scheduled lane tests the default branch instead of `integration` (A, B; FR-017); R21 a short shard while developers still wait as long (A, B; NFR-014).
> R14 Mitigation, number fix: replace "leaves roughly 280 s ideal execution plus 130 s fixed cost." with "leaves about 282 s ideal execution (1,130 worker-seconds on 4 workers) plus about 130 s fixed cost, about 412 s." (the seed arithmetic used in Change 33 and FR-018: 1,130 / 4 = 282.5 s; 282 + 130 = 412 s).
- **Rationale**: S-010 won by B (62%): R-ids and a Reading column make risks traceable.
- **Risk**: Medium - restructures a section; no risk removed.
- Revised after review (fix cycle 1): merge-log observation ii (280 s versus 282 s / 412 s)

### Change 38: Section 9 numbered decisions and an Assumptions subsection (from Variant B; INV-012, MEDIUM)
- **Source**: Variant B section 9 format; Variant A D1-D8; debate/round3-A.md INV-012 text (accepted unchanged in round3-B.md) with round3-C.md separate-denominator wording; scoring-matrix A-001 to A-007.
- **Target**: Base section 9 (restructure); new `### Assumptions and debate accounting` subsection at the end of section 9, before line 295; keep line 295 as the last paragraph of section 9.
- **Integration point**: Replace the 8 bullets with these numbered decisions, keeping the base wording where a base bullet exists:
> - D1 (owner). Does splitting count? Reading A favours retaining coverage across runners; Reading B demands lower cost within one job. Also: is W (NFR-014) an acceptance target?
> - D2 (owner, Reading B). Does a move to another per-push job count (section 2 proposal), and do approved later-lane moves count toward J?
> - D3 (owner). What coverage may move later: specific batches, destinations, trigger (FR-017), who watches and failure response; moving everything out is not an acceptable unstated interpretation of either target.
> - D4 (owner). Who approves which ledger actions (section 7 proposal); name a delegate if desired, otherwise the owner approves ledgered losses and sampling changes.
> - D5 (owner). Baseline and repeatability rule: latest run 20m19s (about 244 s), median of the three known runs 19m07s (about 229 s), fastest 16m32s (about 198 s), or a fresh median of at least 3 runs on the branch point (proposed); sample count, summary statistic, variation allowance, exclusions and extension rule, all fixed before results.
> - D6 (owner). How much benchmark sampling is enough? Retain the existing assertion strength until the owner approves a sensitivity trade-off supported by timer evidence.
> - D7 (owner). Which resource limits apply? Confirm practical hosted-runner concurrency for Reading A; larger or different runners need explicit comparability decisions for either reading.
> - D8 (owner). Which checks must block merging, and the check name under Reading A: a gate job keeping "Test on Python 3.10" (proposed) or a rename under FR-019. Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape.
> - D9 (owner). Flake bar: 5 consecutive green runs is this specification's proposal; residual flake risk is held by the owner.
> - D10 (design). What dominates startup? Import cost, parameter expansion and worker startup are UNVERIFIED separately; FR-002 profiling, not a preference, settles this.
> - D11 (design, Reading A). Shard delivery: filtered explicit file lists (first design) or an ignore-collection hook after FR-015's equivalence proof; a small repository script or `pytest-split` installed in the workflow only (which collects the whole suite per shard).
> - D12 (design). S-03 option: reduce the large cases' runs or move them whole, decided from FR-002 data and D2, D6.
> - D13 (owner may change). Numbers chosen by this specification, not sourced: at most 10 s per in-job check step (FR-013) and the 0.9 margin in K_pred (FR-023).
> - D14 (owner, design). Deleted-test detection after the issue closes: review-held risk (FR-014, adopted) or an independently versioned expected-identifier manifest compared on every run.
> - D15 (design). Derivation of the per-item ceiling (FR-020).
> ### Assumptions and debate accounting
> | Assumption | Status | Checked by or held by |
> |---|---|---|
> | Hosted runs can be started at will | qualified: only an authorized launcher (the coordinator) with a recorded publication route | section 6 |
> | After a split, the gate job is the measured job | qualified: L is the longest test-running shard, never the gate job; owner confirms the reading | section 2, D1 |
> | Sibling jobs finish inside the target | not assumed; measured | NFR-014 |
> | 3,130 matched worker-seconds is the total test work | not assumed; timestamp estimate | FR-002, FR-018 |
> | Per-item times measured under contention transfer to other lanes | not assumed; remeasured | section 6 |
> | Restructuring CI is safe for the identity tests | qualified | FR-019 |
> | Standard runners are free 4-vCPU public-repo runners | qualified; UNVERIFIED | NFR-005 |
> | The owner will accept moving or dropping tests | open | D3, D4 |
> | Sharding can keep the required check name | open; live ruleset UNVERIFIED | FR-019, NFR-010, D8 |
> | Runner capacity is available without queueing | not assumed | NFR-005, NFR-014 |
> | Node ids are stable | not assumed | FR-016 |
> | Tests are independent of placement | not assumed | NFR-011 |
> | The suite is static during the experiments | not assumed | NFR-013 |
>
> Shared ties carry adopted text: the check label is `Check:`; the benchmark cost is settled by fresh per-case timers with the warm-up counted, the `1MB-big` case measured on its own and the slow control counted as a fixed cost (text in S-03 Measure). The debate scored 54 voted rows, all agreed by at least two of three advocates, two of them by shared ties; the six stated assumptions in the last six rows were not voted, and unique contributions were voted separately. That score proves none of these assumptions and no runtime result.
- **Rationale**: S-011 won by B (60%), with C's closing rule kept; INV-012 FIX by all three; A-001, A-002, A-006, A-007 QUALIFY and A-003, A-004, A-005 REJECT are integrated as rows.
- **Risk**: Medium - restructures a section; every base decision is kept.
- Revised after review (fix cycle 1): M10; merge-log observation i (base D8 sentence "Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape." restored, a base sentence must not be lost)

### Change 39: Section 10 as a mapping table with merged ids (from Variant A)
- **Source**: Variant A section 10 table and maintainability list; base section 10 quoted criteria and acceptance evidence.
- **Target**: Base section 10 (restructure).
- **Integration point**: Keep lines 298-299. Replace the four H3 blocks with one table `| Criterion (quoted) | Requirements | Acceptance evidence |`, copying each base quote (lines 302, 307, 312, 317) and each base "Acceptance evidence" sentence (lines 304, 309, 314, 319) verbatim, with these Requirements cells:
> - REQ-1420001: FR-001, FR-008, FR-012, FR-018, FR-020; NFR-002, NFR-014; section 7; S-01 to S-10.
> - REQ-1420002: FR-002, FR-012, FR-023; NFR-001, NFR-002, NFR-005, NFR-013, NFR-014; section 6.
> - REQ-1420003: FR-004, FR-005, FR-006, FR-007, FR-009, FR-010, FR-011, FR-013, FR-014, FR-015, FR-016, FR-017; NFR-003, NFR-010, NFR-011; section 7.
> - REQ-1420004: FR-003, NFR-001, NFR-015; section 5 (exactly ten entries); section 8.
> After the table add: "Requirements that serve maintainability rather than one criterion: FR-019, FR-021, FR-022, NFR-004, NFR-006, NFR-007, NFR-008, NFR-009, NFR-012. They keep the gain and its protections after the issue closes." Keep lines 321-322, changing "This variant supplies" to "This specification supplies"; then the Change 1 closing paragraph.
- **Rationale**: S-012 won by A (58%); every requirement id is mapped, which hard constraint (iii) requires.
- **Risk**: Medium - restructures a section; quotes kept verbatim.

## Coverage cross-check (for the merge-log)
| Required item | Changes |
|---|---|
| Strengths to incorporate, Variant A | 6, 11, 13, 15, 17, 18, 20, 21 (completeness check, partition, placement, frozen timing record 27, local rerun, swarm ids, gate job, file lists, budget gate) |
| Strengths to incorporate, Variant B | 36 (Variant B's four actions, now five with `keep` from review fix N1; revert path), 32 (landing order, unmixed changes), 22 (matched instrumentation), 23 (no reruns or continue-on-error), 17 (report before large drops), 36 (approval split) |
| HIGH findings INV-006, 015, 019, 027 | 28, 15, 13, 17 |
| MEDIUM INV-004, 007, 010, 012, 016, 022, 024, 025, 026 | 29, 12, 14, 38, 16, 27, 21, 22, 31 |
| LOW INV-001, 017 | 27, 9 |
| Points won by A | C-005 5; C-007 13; C-012 18; C-013 11; C-015 34, 15; C-021 6; C-025 20; S-002 6; S-004 2; S-008 17, 33; S-012 39; X-001 11 |
| Points won by B | C-002 32; C-006 36; C-008 22; C-010 23; C-014 8; C-017 17; C-019 30; C-020 22; S-001 1; S-009 36; S-010 37; S-011 38; X-003 36; X-008 36 |
| Ties and A-points | S-003 7; X-006 10; A-001 to A-007 22, 24, 38 |
| Unique contributions | U-001 6; U-002 11; U-003 5; U-004 33; U-005 20; U-006 19; U-007 32; U-008 22; U-009 22; U-011 to U-017 preserved (Overview); U-010 skipped |
| Base weaknesses | one-file scheduling trials 34; uncovered slow files 35; no runtime guard 13; generic check names 18; no landing order 32; duplicate-approval friction 36; no sample rule 22; no early stop 30; undefined terms 3 |
| Factual corrections in the base | benchmark cost and shared sample count 10; swarm lanes' settings 11; skipped results pass today 28; explicit paths bypass ignores 15; scheduled runs use the default branch 12; `make verify-deps` blind to workflow installs 25 |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-001, C-013 | B FR-006: the big job excludes every `imm`/`inv` test; "collects zero items marked imm or inv" | A won 92% and 90%; 36 marks in `tests/pr_submit/` would leave every CI job; dropped in all three Round 3 lists |
| X-007 | B FR-014: "measured saving or 'not tried, why'" rows | C won 76%; REQ-1420004 says "testing 10 strategies"; dropped by all three |
| X-005 | A FR-004, B8 and B S-07: tier selection by `performance`, `slow`, `nfr_benchmark`, `gate_performance` markers | C won 70%; no `performance` or `nfr_benchmark` use exists and the speed cases carry no marker; dropped by all three |
| X-002, C-016 | A section 2 and S-02 risk "100 s items must be broken up first"; B section 2 "a floor no shard count removes" | C won 76% (both points); a 100 s item is below the 243.8 s limit; both advocates withdrew it (round2-A, round2-B) |
| X-003 | A section 7: moves between per-push jobs need "no extra approval" | B won 69%; proof plus reviewer approval is required (Change 36); A conceded in round 2 |
| X-008 | A section 7 three-action ledger | B won 84%; "reduce" is needed for S-03 sampling cuts |
| C-001 | A S-08 grid drop for `test_ccsession_tiers.py`, A S-10 template for `test_shadow_exit_script.py`, A S-09 and B S-08, S-09 mechanisms | C won 70%; A's own round 2 evidence shows the wrong mechanism (import-time call at line 29, 15 sleeps); B S-09 was marked UNVERIFIED |
| S-007 | A batches B9 and B10 (whole suite) and B's S-07 "whatever S-03 and S-04 move" as primary batches | C won 80%; disjoint saved manifests required; A's table kept only as orientation (Change 33) |
| C-014 | B S-05 "plausible ceiling is about half of the 90 s" | borrowed from another suite's rate; B withdrew it (round2-B CHANGE B 5); dropped by all three |
| C-020, U-008 | B S-10: `-v` trimming as a credited strategy | all three Round 3 drop lists; kept as a frozen baseline flag (Change 22), never one of the ten |
| U-010 | B NFR-004 inventory of every session-scoped fixture | skipped 3-0; only one session-scoped autouse fixture exists (round2-A evidence 6) |
| INV-015 | B's R11 "stays `--ignore`d in every parallel command" as the guard; A FR-007 count-only check as the sole guard | `--ignore` does not apply to command-line paths; B withdrew B's R11; replaced by FR-015 |
| INV-015 | B round 3: ignore-collection hook as the default shard delivery | A and C prefer filtered lists (2-1); the hook stays an allowed alternative after equivalence proof (FR-015, D11) |
| INV-019 | A round 3: node-level part inferred from JUnit XML; whole check inside J under Reading B | B and C (2-1): one job cannot see the swarm lanes' ids without waiting; JUnit does not record deselection; Change 13 uses explicit recording and Test Summary placement |
| INV-022, C-021 | A NFR-006 automatic cross-run timing refresh; B NFR-007 named refresh trigger | breaks frozen comparisons and needs cross-run tokens on forks (INV-001); dropped by all three; replaced by NFR-013 |
| INV-024 | A S-02 fixed sweep K in {4, 6, 8} | can stop below a passing count (seed capacity arithmetic needs K=10); replaced by FR-023 |
| INV-010 | C round 3: independently versioned expected-identifier manifest checked on every push | A and B (2-1) keep later deletions as review-held risk; kept open as D14, not adopted |
| INV-025 | C round 3: compare the margin with one fifth of the baseline spread | A and B (2-1) keep the unscaled, more conservative rule; C's NOT DEMONSTRATED fallback is adopted (Change 22) |
| INV-019, INV-024 | C round 3: no fixed 10 s check bound and no 0.9 K_pred margin | A and B (2-1) keep them as owner-changeable defaults (D13); C's "fixed before candidate results" is adopted |
| C-004 | A section 2 "A design that satisfies B also satisfies A; the reverse is false" | C won 75%; FR-001 forbids passing one reading with the other's result, so the claim invites substitution |
| C-004 | B section 5 "What each reading needs from the portfolio" (Reading B "needs all of S-03 to S-10"; Reading A "S-03 and S-04 to remove the floor") | rests on B's portfolio and the withdrawn floor; replaced by FR-018's measured gate (INV-027) |
| C-001 | B S-05 "the only strategy that shrinks the fixed cost under Reading B" | contradicted by B's own S-04 (base-selection CORR-4); C's S-04 and S-09 also target collection |
| C-011 | B FR-003 mandate "benchmark out of the correctness path" and the argument that few runs suffice | C won 80%: a sampling cut needs an approved sensitivity record; reduce-or-move stays design decision D12; the 1,166 ms figure is kept as context (Change 10) |
| C-018 | B FR-004 branch listing as proof that a pruned grid keeps protection | C won 72%; the guard is a bash hook that Python coverage cannot see, method UNVERIFIED; B conceded it is a supplement only |
| C-008 | A section 6 "Pass: ratio at most 0.2 on the median of 3 final runs" as a fixed rule | B won 70%; the count and statistic become proposals under D5, fixed before results (Change 22) |
| C-002 | A D1 neutral order "S-03, S-04, S-05 first" | B won 78%; replaced by the landing order of NFR-015 |
| A-003, C-009 | A section 6 whole-workflow wall time "for information" only | superseded by NFR-014's separate W verdict line (C won C-009, 72%) |
| C-001 (C's own text) | Base S-02 trial by identifier slices of one file; base S-01 one-file batch | all three Round 3 drop lists; replaced by multi-file manifests and whole-file lists (Change 34) |
| none | A NFR-009 "no dashboards, no caching layers for the test job" | not argued in any round; base NFR-009 (existing tools over new scheduling services) and NFR-007 (no stale mirror caches) cover the intent |
| RISK-1 | probability and impact ratings for each risk (unmet by all three variants) | no evidence exists to rate probabilities; adding them would invent numbers; not raised in the debate |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1, 2, 3, 4, 5 | Low | Missing metadata, goals, terms or notation | Remove the inserted block |
| 6 | Medium | Later references to FR-022 or the component table dangle | Remove subsection and FR-022; drop FR-022 from Changes 2 and 39 |
| 7 | Medium | Mixed check labels | Revert labels to `Acceptance check:` |
| 8, 10, 11 | Medium | A base requirement or strategy loses a base clause | Restore base FR-002, FR-008, S-03, FR-009, S-05 text |
| 9, 16, 19, 20, 21, 24, 25, 26, 29, 30, 31, 32 | Low | Additive requirement missing or misplaced | Remove the inserted text |
| 12, 14, 18 | Medium | New requirement with cross-references to NFR-010, FR-013 | Remove the requirement and its cross-references |
| 13, 15, 17, 28 | Medium | Invariant gate fails: a HIGH finding is not closed | Re-apply from this plan; never fall back to base text for these four |
| 22, 23 | Medium | Repeatability or flakiness rule weaker than base | Restore base NFR-002 or NFR-003 and re-apply |
| 27 | Low | Timing freshness rule inconsistent with NFR-009 | Remove NFR-013 and the NFR-009 append together |
| 33, 34, 35 | Medium (34, 35), Low (33) | Ten-strategy disjointness or count broken | Restore base S-01, S-02, S-08; remove the orientation table |
| 36, 37, 38, 39 | Medium | A base field, risk, decision or quote lost in restructuring | Restore the base section and re-apply additively |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T07:23:04Z
