# Re-review 1: regenerated plan TASK-WF-planSourceR3Rev1-20261201-084417 (UC-1, pre-execution)

Reviewer: reflect-reviewer, opus alias (reported claude-gw-tier1a[1m]); scope: changed lines plus prior blockers. Saved by the orchestrator from the returned text (the evidence column of the earlier-blocker table is shortened where marked).

Result: B1 to B4 of the first review resolved; M1, M2 and N7 to N11 carried into the new plan and not repeated. New: 1 Blocking (N1), 3 Medium (N2 to N4), 2 Note (N5, N6). finding_counts {blocking: 1, label_high: 0, medium: 3, note: 2}.

`plan:N` is line N of `.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-084417/TASK-WF-planSourceR3Rev1-20261201-084417.md`; `source:N` is line N of `source.md` in that folder; `eval:N` is line N of `docs/reference/complexity-evaluator-evaluation.md`; `fw:N` is line N of `docs/reference/complexity-framework.md`.

## Earlier blockers

| # | Status | Evidence (shortened) |
|---|---|---|
| B1 verify-sync | resolved | plan:19 no longer bans `.claude/`; plan:20 allows `make sync-dev`; plan:152 runs it before `make verify-sync`; `Makefile:109-158` writes only `.claude/`; the coordinator confirmed exit 0 after sync |
| B2 diff base | resolved | plan:21 sets `HEAD` 6cc2e829 as base; criteria at plan:50, 84, 96, 110, 130, 158 use `HEAD`; new files staged at plan:43, 64, 152; untracked folders excluded at plan:22 and plan:158 |
| B3 part-two sentence | resolved | plan:137 edits "Everything below is a design. Nothing in it has been run, built or filed." (eval:87); plan:144 searches the whole document for equivalent wording |
| B4 reproduce criterion | resolved | plan:48 names the six closing lines of `compare.py` (match `compare.py:51-56`); plan:49 the `all 12` lines; plan:57 and plan:70 say which figures come from the records |

## New findings

### N1 (Blocking, Decision) Task 1's "records unchanged" check can no longer fail
plan:43 runs `git add .dev/issues/923` before the criteria are checked; plan:50 then checks that "the three local records are byte-identical to their staged versions". Right after `git add` the staged copy always equals the working copy. At session start the three records are staged new files (`A`), so `HEAD` has no copy; after the `git add` the staged copy is the only reference and Task 1 has just overwritten it. source:8 requires the records to be "committed unchanged"; no other check of this rule exists (plan:158 only lists allowed paths). Consequence: an executor that edits `blind-rescore.md`, `holdout-rescore.md` or `breadth-fix.md` during Task 1 passes the check and the "unchanged" requirement goes unchecked; the earlier plan had no `git add` there, so the regeneration broke it. Smallest repair: check before staging: run `git diff --quiet -- .dev/issues/923/blind-rescore.md .dev/issues/923/holdout-rescore.md .dev/issues/923/breadth-fix.md` before `git add .dev/issues/923` and require exit code 0 (or stage only `.dev/issues/923/rescore` and the two `plan-source-r3*.md` files and keep plan:50 as written).

### N2 (Medium) The reproduce check covers less than Revision 1 B4 specifies
source:54 limits the criterion to "the `all 12` block, the per-reference-band lines and the sorted-sums line of `compare-all12.py`"; plan:49 names only the four `all 12` lines and plan:70 checks "the lines named in Task 1's criteria". `compare-all12.py:73-76` prints the per-reference-band lines and `:79` the `sums new [...]` line. Repair: add to plan:49: new bands Simple 0/3/0, Medium 0/5/0, Complex 0/2/2 and `[9, 10, 10, 10, 11, 11, 12, 13, 13, 13, 15, 18]`.

### N3 (Medium) The list of figures "not printed by the scripts" is incomplete
plan:57 names two kinds; `compare-all12.py:65-67` prints per-item rows for batch 2 only and totals for batch 1 (`:69-70`); no copied script prints the batch 1 per-item bands (`holdout-rescore.md:96-102`). Repair: in plan:57 add "and the per-item rows of batch 1 (the scripts print only its totals)".

### N4 (Medium) The plan no longer names the Status sentence most likely to become untrue
The earlier plan named "nothing was posted to GitHub" with an "if and only if untrue" rule; plan:140 drops it and plan:144's search terms do not include "posted". eval:5 reads "... and nothing was posted to GitHub." Repair: name eval:5's sentence in plan:140 and add "posted" to the search in plan:144.

### N5 (Note) plan:21 lists the wrong acceptance criteria
It says source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; only AC3 (source:37) and AC7 (source:41) do. Repair: "Source AC3 and AC7 name `origin/integration`".

### N6 (Note) A constraint is stricter than Task 4 allows
plan:24 says every number comes from the three local records and "Nothing is re-derived"; Task 4 (plan:92) states "4 of 36 compute as Simple ... 6 as Complex", column sums of the Agreement matrix at fw:321-325; plan:95 allows the Agreement section as a source. Repair: add "or the Agreement section of the framework document" to plan:24.

## Checked with no finding
Every sentence the plan quotes for replacement is present word for word (fw:60, 226, 335, 365; eval:66, 75, 87, 106, 108, 147, 151, 153, 155, 158; the "Proposed text" heading of `breadth-fix.md`); no task edits by line number (plan:27 requires text anchors); all `/tmp/impl923` sources of Task 1 exist (20 and 25 gpt lines); ruff excludes `docs/` and `.dev/` (`pyproject.toml:177-182`); `test_labelled_set_table_matches_band` keeps only lines whose first cell is digits (`tests/complexity_facts/test_complexity_facts.py:354-363`); issues 991, 993, 994, 995 match the arms; the Constraints do not conflict with `git add .dev/issues/923` staging the two `plan-source-r3*.md` files. Not checked: the scripts and the test suite were not run; the "three known environment failures" may be out of date now that the base moved.

reviewer_model_self_report: claude-gw-tier1a[1m]
