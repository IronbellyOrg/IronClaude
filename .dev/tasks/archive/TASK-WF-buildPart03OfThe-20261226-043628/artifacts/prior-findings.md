```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 50
citations_revalidated: 50
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review, before any code is written, of the plan for part 03 of the issue 1670 experiment (the scorer: the program that reads the recorded runs, says PASS or FAIL and writes the report `results.md`). The plan was written again after the first review failed it. Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md`. Two reviewers on different models read it, a debate merged their cards, a separate fault search tested the points both sides agreed on, and an independent checker re-read every cited line.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings (M1 to M3). The plan workflow repairs these on a copy of the plan, places the copy as a new package and reviews it again before anyone is asked to approve it.
Risks: the scorer is locked against change in part 07, so a gap left in the report now cannot be repaired later. The scorer does not exist yet, so none of it was run; every finding is about the plan text. The second reviewer seat was requested as Haiku and served by GPT 6.1 Sol, so no verified independence is claimed for it. The exact stop rule in M4 was checked by hand on two examples only.

Verdict: FAIL (3 blocking, 4 medium, 2 note). Full merged card with every evidence line: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart03OfThe-20261226035600/adversarial/merged-output.md`.

Short names used below. Plan = the plan file above. Request = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/source.md` (the order the plan was written from, with the ten findings of the first review). Part 03 file = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/03-pass-rule-and-scorer.md` (what this part must deliver). Part 06 file = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/06-hidden-checks-and-judge.md`. Part 07 file = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/07-pilot-and-freeze.md`. Part 08 file = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/08-scored-run-and-result.md`. Specification = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the agreed requirements). Design = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md`. Case list = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/frozen/cases.json` (the frozen list of test cases). Runner file = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/run.py`. Size counter = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/size.py`. Fault search = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart03OfThe-20261226035600/adversarial/adversarial/invariant-probe.md` (its items are numbered INV-001 and up; HIGH is its most serious level).

Words used below. A "pair" is one case run once on side A (today's third attempt) and once on side B (with the "what can be removed" list). "Both-accepted" means both sides of a pair passed their checks. "n" is the number of both-accepted pairs and "w" the number of those where B added fewer lines (a "win"). A "left-out pair" is a pair dropped from both sides because a run broke twice. A "half-run pair" has one finished side and one side that has not finished. A "result line" is one recorded run of one side. A "superseded" line is a result line marked as replaced. A "pilot case" is one of the 2 cases run before the freeze and never scored; a "reserve" is a drawn spare case that replaces an invalid one. `reachable` is the planned function that says whether PASS is still possible (the stop test), `pass_rule` the planned function that gives the verdict, `pairs` the planned function that groups result lines into pairs, and `planned_cases` the planned function that builds the list of cases after replacements.

## Inferred requirements (Pass 2)

The request carries no labelled requirement ids, so all 24 rows were inferred. The full table with the quotes is in `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart03OfThe-20261226035600/t1-card.md` lines 11 to 34.

| INF ids | Source lines | What they ask | Match result |
|---|---|---|---|
| INF-001 to INF-004 | source.md:1 | the scorer file with its four functions, the two commands, the tests, the chance figures | Tasks 2 to 5 |
| INF-005 to INF-009 | source.md:1 | the rules to follow, exact arithmetic, values from the plan file, the owner's pass rule, a final scorer | Constraints and Tasks 1, 2, 4 and 5 |
| INF-010 to INF-014 | source.md:1 | no paid call, the allowed folders, the line limit, what is not built here, made-up test lines | Constraints and Task 5 |
| INF-015 to INF-024 | source.md:9 to 13 and 17 to 21 | the ten findings of the first review | Constraints and Tasks 1, 2, 4 and 5 |

Every row maps to a task (coverage 24 of 24). Mapped is not the same as sound: findings M1 to M3 are faults inside the tasks that rows INF-015, INF-016, INF-018 and INF-022 map to.

## Findings

### M1. Blocking (Decision): replaced pilot cases are not followed

- **Location:** plan lines 53 and 235
- **Spec section:** part 06 file lines 13 and 23; request line 9; specification lines 305 and 377
- **Evidence:** plan line 53 applies replacements to the scored list only: an entry whose `case` is in the `pilot` list "changes nothing in the planned list", and an entry whose `case` is "neither in the planned list at that moment nor in `pilot`" raises an error. Two faults follow. (a) After one replacement of a pilot case, plan line 235 counts the `pilot` number "among its `pilot` list", the raw list, so the report line that specification line 305 requires counts the discarded case and not the reserve that ran. (b) After a second replacement of the same pilot place (the reserve is found invalid too), the second entry's `case` is in neither list, `planned_cases` raises, and with it `pairs`, `pass_rule`, `reachable` and `report`: no score and no report on a legitimate case file. The part 06 file puts the 2 pilot cases under the validity check (line 13) and replaces an invalid case by the next reserve (line 23); request line 9 requires following a chain of replacements to its end. The two numbers are also not stable: the command `prepare` writes `"replaced": []` on every run (runner file line 67), specification line 377 orders a rerun before the freeze, and the comparison is a test that reads live ledgers (plan lines 235 and 246).
- **Conditions on the fix, from the fault search:** the check that a `by` is used once must cover scored and pilot entries together, and a `by` may not be a scored or a pilot case; a reserve found invalid before it stood in for a case is recorded as a link of the chain, never skipped, or its reason is lost (INV-007). A sentence in `PLAN.md` alone does not protect the list, because the `prepare` command has no other target (runner file lines 170 to 183). The rule to add: part 07 reruns `prepare` into a copy and compares the `scored`, `pilot` and `reserve` lists, and never runs it over the frozen case file once `replaced` holds an entry (INV-008). The test on live ledgers is in the suite that parts 07 and 08 must pass (part 08 file line 32), so the plan must say what happens when it fails after the freeze (INV-009).
- **Fix asked for:** replacements apply to the pilot list by the same rule as to the scored list, through one function (for example `planned_cases(cases, pilot=True)`); a test of a pilot chain of two links and a test that one reserve named for a pilot case and then for a scored case raises; the `pilot` number of plan line 235 is counted over the pilot cases after replacements; `PLAN.md` states the rerun rule and which wins when the ledger test fails after the freeze (the failure is reported with the two computed numbers, the frozen numbers are not edited). `prepare` itself stays unchanged.
- **Sources:** reviewer 1 F1; debate points U-001 and A-004; INV-007, INV-008, INV-009.

### M2. Blocking (Missing): broken runs vanish from the report after a pair is run again

- **Location:** plan lines 33, 57, 188, 190 and 219
- **Spec section:** specification lines 302 and 380; part 08 file line 7
- **Evidence:** plan line 33 says the only way back for a left-out pair is that the coordinator has that pair's lines marked `superseded` and the pair run again. Plan line 57 drops superseded lines "before anything else about them is checked". Plan line 188 builds the lists of broken runs and left-out pairs from what is left. So `results.md` shows no trace of those broken runs, of the left-out pair or of the rerun, while specification line 302 requires "every broken run, left-out pair and replaced case with its reason". Part 08 file line 7 says the run "resumes under the same freeze", so this path is the plan's own for more than 3 left-out pairs. Reviewer 2's coverage table called this item delivered; its advocate conceded that is wrong in this state. Plan line 190 does not say whether superseded lines count in the token totals.
- **Conditions on the fix, from the fault search:** a superseded line was never checked (plan lines 57 and 80), so its fields may be missing or of a wrong type, and printing or summing them can raise an error that the command does not catch (plan line 219), against plan line 180 (INV-003, HIGH). After a new freeze (specification line 380) old tokens must not be divided by the new freeze's accepted runs (INV-004). Plan line 65 fixes the keys that `pairs` returns, so `report` must build the list from its own `lines` argument (INV-005). The token totals must count each input line once, because the lists `broken` and `late` overlap (plan lines 70 and 71; INV-010).
- **Fix asked for:** the report gets one more list: every superseded line in input order with case, side, repeat, state and reason, each printed as it is when it is a text or a whole number and as `not recorded` otherwise, or `none`. The token totals are two figures per side, lines that count and superseded lines; a token kind of a superseded line is added only when it is a whole number that is not negative. Tokens per accepted result uses the lines that are not superseded. The totals are summed over the input lines, each line once. `report` builds the list from `lines`; the result of `pairs` is unchanged. Tests: a rerun pair whose old lines are listed; a superseded line with no `case`, a side `C` and `tokens` of a text that raises nothing; a side with three broken lines of 10 tokens that totals 30. Superseded lines stay out of the pass rule.
- **Sources:** reviewer 1 F2; debate point X-002 (conceded by the reviewer 2 advocate); INV-003, INV-004, INV-005, INV-010.

### M3. Blocking (Missing): a finished run outside a complete pair can be lost from the report

- **Location:** plan lines 29, 135, 185 and 188
- **Spec section:** request line 12; part 08 file line 23; specification line 298; design line 127
- **Evidence:** plan line 185 gives a run row to "every run of every complete pair"; plan line 188 only names "the side that is already in for a pair of `half`". The plan's own tested stop state (plan line 135: 7 both-accepted pairs that are not wins plus a pair whose A line is valid and not accepted and whose B broke once) ends in FAIL, and that A run's reason, added lines and tokens by kind appear nowhere, although its tokens are in the totals (plan line 190). Request line 12 lists "the reason of each not-accepted run" as content no later part can add, and part 08 file line 23 asks for these figures per case and per side. The fault search widens it (INV-002, HIGH): plan line 29 appends a valid line "only when its `accepted` value is known", and specification line 298 and design line 127 let the judge's codes be linked to sides only "after both runs of a pair are final". Read together, a finished side of a pair that never gets two valid results (the other side broke twice, or the run was stopped at a pause) may never get a line; then a paid, finished run is in no list and in no token total, while specification line 342 asks for all-run totals. Plan line 29 also reverses the step order of design lines 145 to 148 (the result line is written before the score step) without naming it among the departures, and names no place where a finished, unjudged run is held, so a crash could repeat a paid run, against specification line 309.
- **Conditions on the fix, from the fault search:** the new row must not be mistaken for a counted run, because the acceptance line counts complete pairs only (plan line 95); "its accepted runs" in plan line 190 must be the number of the acceptance line (INV-011).
- **Fix asked for:** the finished side of every half-run pair gets a full run row in a table of its own, headed as runs of pairs that did not finish, with the words that it counts in no pass line, and a test for the stop state of plan line 135. The rules for part 04 in plan line 29, and so in `PLAN.md`, add: a side is judged and its valid line appended as soon as its pair is final (both sides have a valid result, or the other side broke twice); when the run ends for any reason, every finished side still held is judged and its line appended before `report` runs; until then part 04 holds the finished, unjudged run outside `results.jsonl`, so that a restart repeats no paid run. The departure from design lines 145 to 148 is named. Plan line 190 says that the accepted runs are those of complete pairs.
- **Sources:** reviewer 2 F2; reviewer 1 F3 (grade raised from minor, conceded); debate points C-001 and A-002; INV-002, INV-011, INV-013.

### M4. Medium: the stop test counts an impossible win

- **Location:** plan lines 97 and 110
- **Spec section:** part 03 file line 45; specification line 355; design line 149
- **Evidence:** the stop test counts a half-run pair whose accepted side A added 0 lines as a possible win. A win needs B strictly smaller (plan line 97), and B cannot add fewer than 0 lines. Example: 7 both-accepted pairs that are not wins plus such a pair: plan line 110 gives 17 possible wins, 17 x 24 = 408 against 17 x 24 = 408, "reachable"; in truth at most 16 wins are possible, 384 against 408 over 24 pairs or 384 against 391 over 23. No final word is wrong and the acceptance check is met: part 03 file line 45 says "not one pair earlier", specification line 355 counts "every pair not yet run", and design line 149 asks "after each pair", when a half-run pair no longer exists. The state is seen only after a pause or a restart.
- **Conditions on the fix, from the fault search:** leaving such a pair out of the count of possible wins alone is wrong, because the pair can still become both-accepted and so still counts toward "at least 10" (INV-001, HIGH). Example: 14 pairs with neither side accepted, one such pair and 9 untouched pairs: PASS is reachable (n 10, w 9, 9 x 24 = 216 against 17 x 10 = 170), but the count would be 9, below 10: a wrong FAIL and stop.
- **[INFERRED] notes:** [INFERRED] the exact rule below comes from the fault search and was checked by hand on the two examples only; no code was run.
- **Fix asked for:** with z the half-run pairs whose accepted side A added 0 lines and r the other pairs that can still become both-accepted wins, PASS is reachable exactly when n + r + z is at least 10 and (w + r) x 24 is at least 17 x (n + r + max(0, 10 - n - r)). Two tests: 7 both-accepted pairs that are not wins plus one such pair give false, and 14 pairs with neither side accepted plus one such pair give true.
- **Sources:** reviewer 2 F1 (grade lowered from Blocking, conceded in the debate); debate point X-001; INV-001.

### M5. Medium: added characters are not reported

- **Location:** plan lines 28 and 185
- **Spec section:** specification lines 197 and 299; size counter line 76
- **Evidence:** specification line 197 says "Code lines, test lines and added characters are also reported apart, so that joined lines or dropped tests are visible", and specification line 299 lists "characters added" among the fields of a result line. Plan line 28 reads `total`, `code` and `tests` of `added` only, and plan line 185 prints those three. The counter of part 02 already returns the figure under the name `chars` (size counter line 76). No report item of specification lines 301 to 308, no part file and no pass line names characters, so nothing named rests on it; but the scorer is frozen in part 07, so a report without it can never show it.
- **Fix asked for:** plan line 28 adds `added.chars` to the fields read for the report only; the run row prints it, and prints `not recorded` when it is absent or not a whole number that is 0 or more (INV-012). One assertion for each.
- **Sources:** reviewer 2 F3 (grade lowered from Blocking, conceded in the debate); INV-012.

### M6. Medium: no check pins the median per-pair token ratio

- **Location:** plan lines 190 and 199 to 208
- **Spec section:** specification line 342
- **Evidence:** specification line 342 names "the median per-pair token ratio". Plan line 190 says "the median of B's tokens divided by A's", which can be read as the ratio of two medians, and the checks of plan lines 199 to 208 hold only the empty and the zero cases. Example: A tokens 1, 100, 100 and B tokens 2, 50, 300 give per-pair ratios 2, 1/2 and 3 with median 2; the two side medians give 50/100 = 1/2. The figure is reported and not judged.
- **Fix asked for:** the words "the median of the per-pair ratios" and one assertion with these numbers.
- **Sources:** reviewer 2 F4 (grade lowered from Blocking, conceded in the debate).

### M7. Medium: a line without `reason` is not refused

- **Location:** plan lines 28, 57, 68, 70, 180 and 185
- **Evidence:** plan line 28 says every line has `reason` (a text, may be empty). The refusals of plan line 57 do not check it, and plan line 185 defines a dash for an empty reason only. Plan lines 68 and 70 gather the reasons of broken lines, and the report prints them (plan line 188). A `reason` that is absent or null could make `report` raise an error the command does not catch, against plan line 180.
- **Fix asked for:** one clause in plan line 57: a `reason` that is absent or is not a text raises `ValueError`, on valid and on broken lines (INV-006), with one assertion each for absent and for null.
- **Sources:** reviewer 1 F4 (grade raised from minor); INV-006.

### M8. Note: nobody sized the fixes against the line aim

- **Location:** plan lines 34 and 249
- **Evidence:** 603 code lines are used; plan line 34 aims at no more than 400 added and would leave about 297 for parts 04 to 07. The fixes above are a few clauses and tests, and tests do not count against the limit. The plan already says the aim is not a stop rule, and the stop at 1,300 stands (plan line 249).
- **Fix asked for:** nothing in substance.
- **Sources:** debate point A-003.

### M9. Note: a dropped argument is not named among the departures

- **Location:** plan lines 27 and 32
- **Spec section:** design line 102; specification line 379; part 07 file line 15
- **Evidence:** the planned `report(lines, plan, cases)` drops the `manifest` argument of design line 102, and plan line 27 does not name that among its departures. Plan line 32 leaves the hash check and the two hash lines of specification line 379 to part 07 openly, and part 07 file line 15 builds `verify` before the freeze, so the split itself is correct. Part 07 will change the scorer once more before it freezes it.
- **Fix asked for:** a fix of form: name the dropped argument in plan line 27.
- **Sources:** debate point A-001.

### Points raised and rejected

- Reviewer 2 graded M4, M5 and M6 Blocking; its own advocate ended at Medium on all three, because no pass line, acceptance check or named report item rests on them.
- Reviewer 1's claim that the token totals of superseded lines are lost was withdrawn as overstated (see M2).
- Checked and found right: the ten findings of the first review are fixed except where M1 to M4 say otherwise; the size line arithmetic, the stop boundaries with and without a left-out pair, the median and allowance examples, and the count of 603 code lines.

## Grounding Gaps

None. No citation and no finding was dropped: all 50 citations of the merged card held when re-read.

## What the citation check changed

An independent checker (claude-sonnet-5-6) re-read all 50 citations: 50 held, none was unfounded, none pointed at wrong lines, no file was missing. Its record: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart03OfThe-20261226035600/artifacts/evidence-validation.md`. Changes made in this report against the merged card, all of wording:

- M1: "part 07 reruns `prepare` into a copy" read as today's behaviour. It is now stated as the rule to add, with the place that shows the `prepare` command has no other target (runner file lines 170 to 183).
- M3: "a pair that never becomes final" clashed with the fix, which calls a pair final when the other side broke twice. It now reads "a pair that never gets two valid results".
- M7: plan lines 68 and 70 gather the reasons; the report prints them (plan line 188).
- The checker ran no code. It did not read the debate records, so the sources lines, the grade history and the statement about reviewer 2's coverage table rest on the debate files. It did not check the inferred-requirements table.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 50` = 0.02

The one inferred note is marked in M4.

## Recommendations

### Recommendation R-001: Follow replacements of pilot cases

- **File:** the plan, Task 1 (`planned_cases`), Task 5 (the `PLAN.md` values and rules)
- **Change:** as in the fix of M1.
- **Verifier:** a pilot chain of two links gives the last reserve; one reserve named twice raises.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: List superseded lines in the report

- **File:** the plan, Task 4
- **Change:** as in the fix of M2.
- **Verifier:** the three tests named there.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Give every finished run a row and say when it is recorded

- **File:** the plan, Constraints (the rules for part 04) and Task 4
- **Change:** as in the fix of M3.
- **Verifier:** the stop state of plan line 135 shows the A run in the new table.
- **Linked deviation(s):** M3
- **Priority:** P0

### Recommendation R-004: Tighten the stop rule, the character figure, the ratio check and the reason check

- **File:** the plan, Tasks 1, 2 and 4
- **Change:** as in the fixes of M4 to M7.
- **Verifier:** the tests and assertions named there.
- **Linked deviation(s):** M4, M5, M6, M7
- **Priority:** P1

## How this review was made

- Tier 2, panel engine. Reviewer 1: analyzer seat, claude-sonnet-5-6. Reviewer 2: quality seat, requested as haiku, served by gpt-6.1-sol (identity mismatch recorded). Both cards were re-graded blind (card confidence 0.83 and 0.75; the header value 0.79 is their mean).
- Debate: 8 points, 8 agreed (1.0; the bar is 0.80). The merge is still partial, because the fault search left four items of the highest severity open (INV-001, INV-002, INV-003, INV-013); they are carried in M4, M3 and M2. Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart03OfThe-20261226035600/adversarial/adversarial/`.
- The four input files had the same hashes at the end as at the start (no drift).
- Not done: no scorer code was run (the scorer does not exist yet); reviewer 1 did not recompute the past-case file lists behind the "changed no product file" numbers; the fault search read the two cards through the debate records, not in full.

## Findings block

The merged card's block with the corrections of the citation check applied, for the plan repair step to read.

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Decision): replacements apply to the scored list only. After one replacement of a pilot case the report counts the discarded case, and after a second replacement of the same place planned_cases raises, so there is no score and no report on a legitimate case file.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":53,"line_end":53},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":235,"line_end":235},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":305,"line_end":305},{"role":"spec","path":".dev/issues/1670/sub-issues/06-hidden-checks-and-judge.md","line_start":13,"line_end":13},{"role":"spec","path":".dev/issues/1670/sub-issues/06-hidden-checks-and-judge.md","line_start":23,"line_end":23},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/source.md","line_start":9,"line_end":9},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/run.py","line_start":67,"line_end":67},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":377,"line_end":377}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): the way back for a left-out pair marks its lines superseded, and the scorer drops those lines first, so results.md shows no trace of the broken runs, the left-out pair or the rerun, which the specification requires with reasons.","refs":["FR-16"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":188,"line_end":188},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":190,"line_end":190},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":219,"line_end":219},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":302,"line_end":302},{"role":"spec","path":".dev/issues/1670/sub-issues/08-scored-run-and-result.md","line_start":7,"line_end":7},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":380,"line_end":380}]}
{"id":"M3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): only complete pairs get run rows. The finished side of a half-run pair loses its reason, added lines and tokens by kind after a stop, and a finished side of a pair that never becomes final may get no result line at all.","refs":["FR-16","FR-17"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":185,"line_end":185},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":188,"line_end":188},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":135,"line_end":135},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":29,"line_end":29},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/source.md","line_start":12,"line_end":12},{"role":"spec","path":".dev/issues/1670/sub-issues/08-scored-run-and-result.md","line_start":23,"line_end":23},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":298,"line_end":298},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md","line_start":127,"line_end":127}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: the stop test counts a half-run pair whose accepted side A added 0 lines as a possible win. After 7 non-wins it says reachable (408 against 408) although at most 16 wins are possible. No final word is wrong; the state shows only after a pause or a restart.","refs":["FR-22"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":97,"line_end":97},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":110,"line_end":110},{"role":"spec","path":".dev/issues/1670/sub-issues/03-pass-rule-and-scorer.md","line_start":45,"line_end":45},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":355,"line_end":355},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md","line_start":149,"line_end":149}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: no task reads or reports added characters, which the specification asks to be reported apart. The size counter already returns chars. No pass line or named report item rests on it, but the scorer is frozen in part 07.","refs":["FR-15","FR-16"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":185,"line_end":185},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":197,"line_end":197},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":299,"line_end":299},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/size.py","line_start":76,"line_end":76}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: no check pins the median per-pair token ratio. A=[1,100,100] and B=[2,50,300] give a median ratio of 2, while dividing the side medians gives 1/2, and the listed checks hold only the empty and the zero cases.","refs":["FR-16"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":190,"line_end":190},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":199,"line_end":208},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":342,"line_end":342}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: pairs does not refuse a line whose reason is absent or not a text, and the report defines a dash for an empty reason only, so report could raise an error that the command does not catch.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":185,"line_end":185},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":68,"line_end":68},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":70,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":180,"line_end":180}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: nobody sized the fixes against the aim of no more than 400 added code lines. 603 lines are used and about 297 would remain for parts 04 to 07. The aim is not a stop rule. Nothing to fix in substance.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":249,"line_end":249}]}
{"id":"M9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the planned report(lines, plan, cases) drops the manifest argument of the design, and the plan does not name that among its departures. Fix of form only.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":27,"line_end":27},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-034050/TASK-WF-buildPart03OfThe-20261226-034050.md","line_start":32,"line_end":32},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md","line_start":102,"line_end":102},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":379,"line_end":379},{"role":"spec","path":".dev/issues/1670/sub-issues/07-pilot-and-freeze.md","line_start":15,"line_end":15}]}
```
