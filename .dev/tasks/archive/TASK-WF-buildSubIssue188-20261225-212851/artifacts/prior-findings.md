```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 35
citations_revalidated: 35
citations_dropped: 1
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review, before any code is written, of the second plan for sub-issue 1887 (part 2 of 8 of the issue 1670 experiment: a counter of added lines and a counter of earlier fixes in the same place). Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md`. The first plan failed its review with eight blocking findings and was written again; this is the review of the new plan. Two reviewers on different models read it, a debate merged their cards, a separate fault search tested the points both sides agreed on, and an independent checker re-read every cited line.
What each answer does: No answer needed. The verdict is FAIL with one blocking finding (M1). The plan workflow repairs that one finding on a copy of the plan and reviews the repaired plan again before anyone is asked to approve it.
Risks: the grade of finding M3 is disputed (Medium here, Blocking for one debater), and M5 rests on edits nobody has read. One citation of the merged card did not hold and was dropped. The counts measured by the coordinating session (for example 16 of 42 cases) were checked by nobody else. The second reviewer seat was requested as Haiku and served by GPT 6.1 Sol, so no verified independence is claimed for it.

Verdict: FAIL (1 blocking, 5 medium, 0 note). Full merged card with every evidence line: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/adversarial/merged-output.md`.

Short names used below. Plan = the plan file above. Source = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/source.md` (the request plus the findings of the first review that the plan must fix). Retry rules = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/src/superclaude/skills/sc-implement-protocol/refs/retry.md` (the rules by which a failed task is tried again). Review rules = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/src/superclaude/skills/sc-implement-protocol/refs/qa.md` (the format of a review file). Case code = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/cases.py`. Measurements = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/artifacts/orchestrator-measurements.md`. Fault search = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/adversarial/adversarial/invariant-probe.md` (its items are numbered INV-001 and up). Task folders named `T9`, `T7` and so on are folders `artifacts/retries/T<n>/` of past task packages under `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/`; the full paths are in the findings block at the end.

Words used below. A "place" is a file plus a fault family. A "status line" is a short line in a review file such as `F2.1 resolved`. The "next fix" is the set of places the third attempt of a past case was sent to fix; the plan's function for it is `next_fix`. "Due" is a place that already had exactly two earlier fixes and is named again by the next fix. The "42 rows" are the 42 usable past cases.

## Inferred requirements (Pass 2)

The source carries no labelled requirement ids, so all 25 rows were inferred. The full table with the quotes is in `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/t1-card.md` lines 9 to 35.

| INF ids | Source lines | What they ask | Match result |
|---|---|---|---|
| INF-001 to INF-010 | source.md:1 | the request: the two files, their tests, the table command, the limits | Tasks 1 to 4 and Constraints |
| INF-011 to INF-018 | source.md:9-16 | the eight blocking findings of the first review | Tasks 1, 3 and 4 and Constraints |
| INF-019 to INF-025 | source.md:20-26 | the seven smaller points of the first review | Tasks 3 and 4 |

Every row maps to a task (coverage 25 of 25). Mapped is not the same as sound: finding M1 is a fault inside the task that row INF-012 maps to.

## Findings

### M1. Blocking (Decision): the next fix uses information written after the replayed moment

- **Location:** plan lines 106-107, 120 and 172
- **Spec section:** source line 10; retry rules line 165
- **Evidence:** the plan's next-fix rule leaves a blocking finding of `review-2.md` out whenever the file also holds `<id> resolved`. Those lines are appended later: before a task is marked complete, the passing re-review's `resolved` lines are added to the earlier review file (retry rules line 165). The source forbids reading review rounds sent after the replayed moment (source line 10). The planned tests expect the wrong rule (plan lines 120 and 172), so the build would pass with a wrong table. Real example, confirmed by re-read: in `T9` of package `TASK-WF-plan2Source-20261223-014047`, `review-2.md` lines 14 to 16 are three blocking findings at `decide_arm.py` and lines 19 to 21 are their appended `resolved` lines; the same file was fixed before through `review-1.md` line 11 and `repair-2-1.md` line 3.
- **[INFERRED] notes:** [INFERRED] measured by the coordinating session and checked by nobody else: 16 of the 42 rows have this line shape; the printed due figure changes in one row when counted by file only (`T9` above: the plan prints 0, the right value is 1) and in no row when counted by file and family (measurements, sections 1 and 2).
- **Fix asked for:** every blocking finding line of `review-2.md` belongs to the next fix, whatever status lines the file holds. The "repair that passed" tests use the real shape, a status line only (for example `T9` `review-2.md` line 11, `F1.4 resolved`, with no finding line). A test shows that a finding line followed by an appended `resolved` line for its id still counts.
- **Sources:** reviewer 1 F1; debate point C-001 (both sides agreed); the coordinating session's measurement.

### M2. Medium: status lines are read too narrowly, and a finding named only by a status line can be lost

- **Location:** plan lines 90, 104-109 and 138
- **Spec section:** review rules lines 143 and 144; source line 11
- **Evidence:** (a) a finding that `review-2.md` names only by a status line `open` does not reach `next_fix` when no second-round repair file holds its finding line, because `next_fix` gets `review-2.md` and the repair files but not `review-1.md`; a `regressed` one does not reach it even then. Three rows have the shape, none with a repair file, so no printed figure changes today: `T10` of `TASK-WF-designSpecRev1-20261217-230307`, `T7` of `TASK-WF-planInputR2-20261223-041523` (`review-2.md` line 2) and `T3` of `TASK-WF-designSpec-20261222-222717`. (b) The review format allows `resolved`, `open` or `regressed` (review rules line 143); the plan handles `resolved` and `open` only. (c) Real status lines carry trailing text (`T18` of `TASK-WF-buildIncrementI2-20261214-193955`, `review-2.md` line 5), and one id can have two status lines (`T3` above: line 5 `F1.1 open`, line 7 `F1.1 resolved`); the plan does not say which wins.
- **What the citation check changed:** the merged card said such a finding "never reaches" `next_fix`. Plan line 107 does bring in an `open` finding whose line is in a repair file, so the claim was narrowed as written in (a).
- **Fix asked for:** `next_fix` also receives `review-1.md` and the second-round repair files; an id marked `open` or `regressed` with no finding line in `review-2.md` is looked up by its exact id there and its place joins the next fix; an id found nowhere gives `"unknown"`; a status line is recognised with trailing text; a later `resolved` line never cancels an `open` or `regressed` line. Ids are never reused within a task (review rules line 144), so the lookup is safe and is not the id matching for counting that source line 11 forbids.
- **Sources:** reviewer 1 F2; reviewer 2 F1 (grade lowered from Blocking, conceded in the debate); debate points X-001, X-002, A-003; INV-003, INV-004.

### M3. Medium: the exclude patterns can drop a delivered file deeper inside a package (grade disputed)

- **Location:** plan lines 47, 142-148, 150 and 169
- **Spec section:** source line 13
- **Evidence:** the plan matches exclude patterns against the whole path, so `*` crosses folder separators, and the list for past cases uses patterns such as `.dev/tasks/*/progress.md`. Such a pattern also matches a delivered file deeper inside a package, for example `artifacts/evidence/progress.md`, although the plan promises to count the evidence files a task wrote into its package's `artifacts/` folder (plan line 150). The planned test checks only a delivered file under `.dev/issues/` and would pass (plan line 169). Measured, not re-checked: no saved snapshot of the 42 rows holds such a file, so no printed figure changes; that is why the grade is Medium.
- **The dispute:** the second reviewer's advocate holds Blocking (Decision). The debate did not settle it (point X-003).
- **Limits on the fix, from the fault search:** under the matching rule of plan line 47 no pattern with `*` can keep that file (INV-008). Inside the snapshots every record path lies under `.dev/tasks/to-do/<own package>/` while 31 of the packages sit under `done` today, and record files lie 1 to 5 levels below `artifacts/retries/` (INV-009, the one item of the highest severity the fault search left open).
- **Fix asked for:** a matching rule under which the ledger and the code lookup note are excluded only directly inside a package folder, the four record folders are excluded at any depth below a package's `artifacts/` folder, and none of it depends on which of `done`, `to-do` and `archive` the path names. Tests: a kept `artifacts/evidence/progress.md` inside a package and an excluded record two levels below `artifacts/retries/` under `.dev/tasks/to-do/<package>/`.
- **Sources:** reviewer 2 F2; debate point X-003; INV-008, INV-009.

### M4. Medium: two real forms of the `at=` field split one place into two

- **Location:** plan line 90
- **Evidence:** the plan strips only a line number or line range from `at=` (the field of a finding line that names the file and line). Real reviews also use a comma list of lines (`live.py:157,162` in `T20` of `TASK-WF-buildIncrementI1-20261212-053710`, `review-1.md` line 5) and an absolute worktree path (`T1` of `TASK-WF-issueSummary-20261225-040844`, `review-2.md` line 15). Neither example is among the 42 rows.
- **Fix asked for:** the place is the path before the first colon; an absolute path is reduced to the path inside the checkout, or the plan says such a line gives `"unknown"`. One test per form.
- **Sources:** reviewer 1 F3; INV-007.

### M5. Medium: the plan knows the earlier fixes only from the review and repair files (to verify)

- **Location:** plan lines 137 and 139
- **Evidence:** the plan knows the earlier fixes only from `review-1.md` and the second-round repair files and reads nothing else. Real example, confirmed by re-read: in `T10` of `TASK-WF-designSpecRev1-20261217-230307` the reviewed tree in line 1 of `review-2.md` is `29ca9d5`, the failed snapshot is `66c6172`, and the folder holds no repair file.
- **[INFERRED] notes:** [INFERRED] the fault search reports 6 such rows (INV-002); what those edits were is not established. If one was a fix round, that row's due figure would be 1, not 0. The third attempt is steered by a brief, which the plan does not read, and nobody checked that a brief names the same places as `review-2.md` (INV-010).
- **Fix asked for:** the plan states this limit in its Constraints and in the text printed with the table: the earlier fixes are those recorded as `review-1.md` and second-round repair files; an edit with no repair file is not counted; the next fix is read from `review-2.md`, not from the brief.
- **Sources:** INV-002, INV-010, INV-011.

### M6. Medium: after the fix of M1, a second-round repair that passed could count twice

- **Location:** the plan's Task 4
- **Evidence:** after the fix of M1, a second-round repair that passed and whose finding lines are still in `review-2.md` would count as an earlier fix (through the repair file) and as the next fix. That cannot happen for a listed case: the list holds only tasks whose ledger shows a third attempt (case code line 51), and a repair that passes completes the task in attempt 2 (retry rules line 165). The plan neither says so nor tests it.
- **Fix asked for:** one sentence in Task 4 that says why the shape cannot occur in the list.
- **Sources:** INV-006.

### Points raised and rejected

- Id comparison in `next_fix` by itself is not a defect: ids are unique within a task. The real fault is M1.
- A repaired finding line left with no status line at all: reviewer 1 found no such real shape.
- Task 1 waits for an answer from outside the plan: the source asks for that step.
- The added functions and the line limit: nothing to report.

## Grounding Gaps

One citation of the merged card did not hold and was dropped. No finding was dropped.

| Dropped citation | Original claim | What replaced it |
|---|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/worker-spec/handoff/4-implement.md` line 21 (an answer to a first-pass point, not a finding) | the recorded archive size is 13.9 GB for 14 cases, which supports the plan's "about 1 GiB each" | nothing in this report. The line gives the size of packed archives and no case count. The checker names better support for the plan's figure: line 25 of `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/done/TASK-WF-buildSubIssue188-20261225-162822/TASK-WF-buildSubIssue188-20261225-162822.md` (one snapshot is about 1.1 GiB unpacked). |

## What the citation check changed

An independent checker (claude-sonnet-5-6) re-read 35 citations: 34 held, 1 was unfounded, none pointed at wrong lines, no file was missing. Its record: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/artifacts/evidence-validation.md`. Changes made in this report against the merged card:

- M2: "never reaches `next_fix`" narrowed (see the finding), in the findings block too.
- M6: retry rules line 165 added as support for "a repair that passes completes the task in attempt 2".
- The archive-size answer was dropped (table above).
- The checker confirmed by reading: the three status-only rows of M2 and that none has a repair file; the `T10` example of M5; that case code line 51 limits the list to tasks with a third attempt.
- The checker ran no commands, so every measured count stays unconfirmed.

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 35` = 0.06

The two are marked in M1 and M5.

## Recommendations

### Recommendation R-001: Build the next fix from every blocking finding line of the second review

- **File:** the plan, Task 3 (the `next_fix` rule and its tests) and Task 4 (the table test)
- **Change:** every blocking finding line of `review-2.md` belongs to the next fix, whatever status lines the file holds; correct the two tests that expect the opposite.
- **Verifier:** a test where a finding line followed by an appended `resolved` line still counts; a test where a passed repair is a status line only.
- **Linked deviation(s):** M1, M6
- **Priority:** P0

### Recommendation R-002: Read status lines fully and look up status-only findings

- **File:** the plan, Task 3 and Task 4
- **Change:** as in the fix of M2 and M4.
- **Verifier:** one test per shape: `regressed`, trailing text, `open` then `resolved`, a status-only id found in `review-1.md`, an id found nowhere, a comma list of lines, an absolute path.
- **Linked deviation(s):** M2, M4
- **Priority:** P1

### Recommendation R-003: Anchor the exclude list to the package layout

- **File:** the plan, Task 1 (the matching rule) and Task 4 (the list and its test)
- **Change:** as in the fix of M3.
- **Verifier:** the two tests named in M3.
- **Linked deviation(s):** M3
- **Priority:** P1

### Recommendation R-004: State what the counter cannot see

- **File:** the plan, Constraints and the text printed with the table
- **Change:** as in the fix of M5.
- **Verifier:** the table log holds the sentence.
- **Linked deviation(s):** M5
- **Priority:** P1

## How this review was made

- Tier 2, panel engine. Reviewer 1: analyzer seat, claude-sonnet-5-6. Reviewer 2: quality seat, requested as haiku, served by gpt-6.1-sol (identity mismatch recorded). Both cards were re-graded blind (card confidence 0.81 and 0.75; the header value 0.78 is their mean).
- Debate: 8 points, 7 agreed (0.875; the bar is 0.80). The merge is still partial, because the fault search left one item of the highest severity open (INV-009); it is carried in M3. Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225204219/adversarial/adversarial/`.
- The three input files had the same hashes at the end as at the start (no drift).
- Not done: no command of the plan was run, no reviewer or checker opened a snapshot, the coordinating session's measurements were checked by nobody else, and the briefs and the edits behind M5 were not read.

## Findings block

The merged card's block with the corrections of the citation check applied, for the plan repair step to read.

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The next-fix rule drops a blocking finding of review-2.md whenever the file also holds a resolved line for its id, but those lines are appended after the replayed moment (16 of 42 rows; one file-only due figure prints 0 where 1 is right), and the planned tests expect the wrong rule.","refs":["FR-12"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":106,"line_end":107},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":120,"line_end":120},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":172,"line_end":172},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/source.md","line_start":10,"line_end":10},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":165,"line_end":165},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T9/review-2.md","line_start":14,"line_end":16},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T9/review-2.md","line_start":19,"line_end":21},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T9/review-2.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T9/review-1.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T9/repair-2-1.md","line_start":3,"line_end":3}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Status lines are read too narrowly (regressed, trailing text and two status lines for one id are not handled), and a finding that review-2.md names only by an open status line does not reach next_fix when no second-round repair file holds its finding line; a regressed one does not reach it even then.","refs":["FR-12"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":104,"line_end":109},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":138,"line_end":138},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":90,"line_end":90},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":106,"line_end":107},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/qa.md","line_start":143,"line_end":143},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/qa.md","line_start":144,"line_end":144},{"role":"spec","path":".dev/tasks/done/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md","line_start":2,"line_end":2},{"role":"spec","path":".dev/tasks/done/TASK-WF-buildIncrementI2-20261214-193955/artifacts/retries/T18/review-2.md","line_start":5,"line_end":5},{"role":"spec","path":".dev/tasks/done/TASK-WF-designSpec-20261222-222717/artifacts/retries/T3/review-2.md","line_start":5,"line_end":5},{"role":"spec","path":".dev/tasks/done/TASK-WF-designSpec-20261222-222717/artifacts/retries/T3/review-2.md","line_start":7,"line_end":7},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/source.md","line_start":11,"line_end":11},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":157,"line_end":157}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Grade disputed (Medium in this report, Blocking under Decision for the reviewer 2 advocate): the exclude patterns let * cross folder separators, so a pattern such as .dev/tasks/*/progress.md also drops a delivered file deeper inside a package, and the planned test would pass.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":47,"line_end":47},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":142,"line_end":148},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":150,"line_end":150},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":169,"line_end":169},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/source.md","line_start":13,"line_end":13}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The at= rule strips only a line number or line range, so a comma list of lines or an absolute worktree path can turn one file into two places.","refs":["FR-12"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":90,"line_end":90},{"role":"spec","path":".dev/tasks/done/TASK-WF-buildIncrementI1-20261212-053710/artifacts/retries/T20/review-1.md","line_start":5,"line_end":5},{"role":"spec","path":".dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-2.md","line_start":15,"line_end":15}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"To verify: the plan knows the earlier fixes only from review-1.md and the repair-2 files, while in 6 rows the failed snapshot differs from the reviewed tree with no repair file, and the plan does not read the brief that steered the third attempt.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-203536/TASK-WF-buildSubIssue188-20261225-203536.md","line_start":139,"line_end":139},{"role":"spec","path":".dev/tasks/done/TASK-WF-designSpecRev1-20261217-230307/artifacts/retries/T10/review-2.md","line_start":1,"line_end":1}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"After the fix of M1, a second-round repair that passed and whose finding lines are still in review-2.md would count as an earlier fix and as the next fix; it cannot occur for a listed case, but the plan neither says so nor tests it.","refs":[],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/cases.py","line_start":51,"line_end":51},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":165,"line_end":165}]}
```
