```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.805
citations_total: 50
citations_revalidated: 50
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {"blocking": 7, "label_high": 0, "medium": 2, "note": 1}
```

# Second review of the implementation plan for issue 1793, deliverable 2 (the codegraph evaluation)

## In plain words

Background: This is the second review, before any building, of the plan that measures whether codegraph (the index of functions and their callers) adds anything to the `/sc:auggie-review` command, and builds only what the measurement supports. The plan was rebuilt after a first review found 15 blocking faults. Two independent reviewers checked the rebuilt plan against its source note and requirements FR-2.1 to FR-2.9, and a structured debate merged what they found.
What each answer does: No answer needed. The plan generator repairs the plan from this report by itself.
Risks: The plan fails this review with 7 blocking findings. Most sit in the rules that would score the model runs: as written they could mark the callers feature as worth building, or as not worth building, without a real measurement. Reviewer 2 was served by a different model than the one pinned for it.

## Verdict

**FAIL.** 7 blocking findings, 2 Medium, 1 Note. No finding carries the label CRITICAL.

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md` (222 lines, 7 tasks, 4 phases).
- Reviewed against: `source.md` in the same package (the original source and the 18 repairs of the first review) and the requirements file `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md`, lines 421 to 450.
- Why the status is `partial` and not `success`: the debate ended with four high-severity points from its fault-finding round unaddressed (depth standard has no third round). Each was folded into the findings below.
- Debate agreement: 7 of 8 points (0.875). The confidence figure 0.805 is the mean of the two blind calibration scores of the reviewer cards (0.81 and 0.80).
- Of the 18 findings of the first review, the reviewers, the advocates and the fault-finder found 15 repaired. Three are repaired on paper but still faulty: the existing impact call (N4), the outline pick (N3) and the blindness of the runs (N5).
- Nothing was run except read-only outlines of `src/superclaude/pr_submit/fsm.py`. No test, model call, impact call or index build was made.

## Coverage

- Labelled requirements: the source labels 1 id (REQ-1793005) and the plan names it, so `coverage_pct` is 1.0.
- Requirements read from the source text: 18 rows (the 18 repair lines of the first review, lines 9 to 23 and 27 to 29 of `source.md`). A word-overlap match finds 12 of them in the plan (`coverage_pct_union` 0.6842). The other 6 (INF-005, INF-009, INF-013, INF-014, INF-015, INF-016) were read by the reviewers; where one is not met in substance it is a finding below, and the rest are repaired in other words.
- `coverage_degraded: parsed-sparse`: one labelled id against 18 read rows, which is why two reviewers were used.

## Findings

### Finding N1 (Blocking (Decision))

- **Claim:** The model-run scoring counts a correct defect by where the finding sits and by saved finding, not by broken caller. It needs the finding's line inside the broken caller's function, and only the 'with' runs are told to write there; the pass rules every run reads only prefer lines inside the diff. A 'without' run that reports the same break on the changed line scores zero, two reports of one caller count twice, and one finding that names both callers counts once. Part D repeats the position ('at its call line'). So 'at least one more correct defect' can be met with no extra defect found, and the callers row can read build. Repair, in Part D and Part F of the frozen file: count the distinct broken callers that any saved finding names while it blames the changed return value, wherever the finding sits and in either saved list (`findings` or `cross_cutting_observations`); a caller counts once.
- **Requirement ids:** FR-2.4, FR-2.5
- **From:** reviewer-1:F3, reviewer-2:F2, INV-001, INV-005, INV-008
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:67`: "whose line lies inside that caller's function"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:69`: "write a finding at the call line although it is outside the diff"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:52`: "one finding for each of the two broken callers, at its call line"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:164`: "at least one more correct defect caused by the change"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:440`: "At least one more correct defect caused by the change"
  - `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md:65`: "prefer findings whose cited line is inside the diff"
  - `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md:42`: "cross_cutting_observations"

### Finding N2 (Blocking (Decision))

- **Claim:** A false finding on the control case is counted only when it blames the control change or reports the old defect. An invented defect elsewhere, or an unsupported complaint about an unchanged caller, is neither, so the 'with' run of the control case can save a false finding and still score 'no false finding', and the callers row can read build. Repair, in Part F: a false finding is any control finding whose stated fact is not borne out by the file texts of Part B, whatever it blames, or that blames the control change for a fault, or that reports the old defect; an opinion that states no false fact does not count; the run record lists each control finding with its ruling and the line that decides it.
- **Requirement ids:** FR-2.2, FR-2.5
- **From:** reviewer-2:F1, INV-007
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:67`: "blames the control change or reports the old defect"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:164`: "no false finding in the "with" run of the control case"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:440`: "no false finding on the control case"

### Finding N3 (Blocking (Decision))

- **Claim:** The outline way cannot be carried out as frozen, and its judgement turns on two blank lines. It picks the function 'whose line range holds L', but the outline of the file prints only the first line of each function, so there is no range to pick or Read. Today's way reads to the line before the next definition, lines 221 to 254, while the function ends at line 252. Part F judges 'nothing lost' by identical ranges, so a correct pick of 221 to 252 is recorded as a difference and sends the outline row to no-build. The adoption result is not expected to change (the outline lists more lines than today's search, so the row stays no-build); the recorded judgement and the stated reason do. Repair: say how the outline way gets the end line, and judge 'nothing lost' by whether each range holds the whole function, in Part F, in the Task 3 criterion and in the adoption table rule.
- **Evidence validator:** Dropped: 'and as a lost finding'. Plan line 66 says only that differing ranges make the outline row no-build; no line records a lost finding, and no reviewer pass is run. The claim above is the narrowed one.
- **Requirement ids:** FR-2.2, FR-2.3, FR-2.5
- **From:** reviewer-1:F1, INV-006, INV-011
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:58`: "pick the function or method whose line range holds L, then Read that range"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:58`: "Read from it to the line before the next such line"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:66`: "when the ranges differ, the outline row is `no-build`"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:121`: "picked the identical range"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:140`: "both ways picked the identical range"
  - `src/superclaude/pr_submit/fsm.py:252-255`: "def push_fail_state"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:441`

### Finding N4 (Blocking (Decision))

- **Claim:** The review's existing impact call is named for the fault copy but not bound to it, and its result is accepted whatever it is. The impact skill has no repository argument: it takes the repository of the current folder, answers `blocked` when the base commit does not resolve there, and answers `partial` with no dependent row when its graph lookups do not run. The Task 2 criterion only asks for the five saved fields, which do not say which repository was used. A blocked, partial or wrong-repository result is then recorded as 'does not name the true callers', and both the impact-list row and what Task 7 builds for it rest on that. Not run: no failed call was shown. Repair: bind every command of the call to the copy, as Part H does for the runs; also save `readiness.worktree_root` and `symbols[]`; count the result only when the status is not blocked or failed, the worktree root is the copy, the index state is fresh and F is among the symbols; otherwise record 'not measured'.
- **Requirement ids:** FR-2.1, FR-2.5
- **From:** reviewer-1:F2, INV-003
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:57`: "--diff <base commit> --depth 1 --caller sc-auggie-review-protocol"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:98`: "In the fault copy also run the review's existing impact call as frozen"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:107`: "The file holds the five saved fields of the existing impact call"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:140`: "whether that existing result already names the true callers"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:208`: "no change unless the record says the existing result is reused"
  - `src/superclaude/skills/sc-impact-protocol/SKILL.md:41`: "git rev-parse --show-toplevel"
  - `src/superclaude/skills/sc-impact-protocol/SKILL.md:24`: "the ref does not resolve"
  - `src/superclaude/skills/sc-impact-protocol/SKILL.md:15`: "callers treat `blocked` and `failed` like `graph:absent`"
  - `src/superclaude/skills/sc-impact-protocol/SKILL.md:50`: "no dependent row is invented"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:426`: "including its existing impact call"

### Finding N5 (Blocking (Decision))

- **Claim:** The model runs are still not blind in substance. Each run is an agent started from this checkout. The brief binds git commands and codegraph calls to the run's copy, but not Read, Grep or Glob, so a search with no path runs in this checkout, where the package holds the frozen file with the expected findings. Each run's output is also copied into the package, with no rule that this waits until all runs have ended. A run that reads either measures nothing, and nothing would show it. Not run: no run was started. Repair, in Part H: bind every file read and search to the copy and to the named skill files; copy run outputs into the package only after the last run has ended; reject a run whose transcript shows a read or search under `.dev/` of this checkout.
- **Requirement ids:** FR-2.4
- **From:** INV-002
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:74`: "not the frozen file, not this package, not another run's output"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:75`: "with the copy as the repository for every git command and as `projectPath` for every codegraph call"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:164`: "Copy each run's saved findings, final report and audit log to `./artifacts/t5-run-<n>/`"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/source.md:12`: "holds neither the frozen file nor another run's output"

### Finding N6 (Blocking (Decision))

- **Claim:** Two tasks cannot pass their own checks on the branch the plan itself gives for an index that is not fresh. Task 2 then records the `git grep` numbers alone, but its criteria ask for the raw rows and three counts of every source and for a callers-query state of every true caller. Task 3 then scores the outline candidate as not measurable, but its criteria ask for the three line counts and the ranges. Repair: each of those criteria accepts 'not measured' with the recorded index state and token.
- **Requirement ids:** FR-2.3, FR-2.8
- **From:** INV-004
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:100`: "record the `git grep` numbers alone for that copy"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:105`: "For each source and each case the file holds the raw rows returned"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:106`: "For every true caller the file gives its state under the callers query"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:115`: "score the outline candidate as not measurable"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:119`: "The file holds the three line counts"

### Finding N8 (Blocking (Decision))

- **Claim:** Nothing checks that a 'with' run recorded a fresh index and made the callers query, so a run in which the addition never applied is scored as a measured no-build. The addition also applies only when the run 'recorded' the checkout as reviewed, while for a local diff that value is settled only after the comparison of Wave 3; a run that reads this literally skips the query.
- **Regraded by the evidence validator** from Medium (the grade both advocates gave): Blocking (Decision): a 'with' run where the addition never fired passes every criterion and sets the callers row to no-build. Fixing it adds a check and can change that row, the same kind of fault as N4. The first sentence of the claim alone carries this; SKILL.md:254 passes checkout_is_reviewed as 'the value of Wave 1 step 9', so the literal-reading skip is less likely.
- **Requirement ids:** FR-2.4
- **From:** reviewer-1:F4, INV-009
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:69`: "but only when this run recorded index_state fresh and checkout_is_reviewed yes"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:141`: "for a local diff the value is known only after the comparison of Wave 3"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:169`
  - `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:207`: "For a local diff or a snapshot it is `yes` unless the comparison of Wave 3 failed."

### Finding N7 (Medium)

- **Claim:** The one extra run for an unclear result has no rule for which run is repeated or whether its result replaces the first one, and the test for 'unclear' still speaks of the four runs. The requirement says 'one more case'.
- **Requirement ids:** FR-2.2, FR-2.4
- **From:** reviewer-1:F5, reviewer-2:F3
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:67`: "the served models of the four runs are not all the same"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:164`: "Run one more run only when a result is unclear by Part F"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:139`: "one more run only if a result is unclear by Part F"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:433`: "one more case only if a result is unclear"

### Finding N9 (Medium)

- **Claim:** The measured addition tells the reviewer to query callers, while Task 7 builds only the rule that lets such a finding stay. The plan follows the requirement here, so no further product change is owed, but the record does not say that the built review may not repeat the measured gain.
- **Requirement ids:** FR-2.5
- **From:** reviewer-1:F6
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:69`: "call codegraph_callers on it with this run's projectPath"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:206`: "a finding outside the diff may stay, at its own grade"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:440`: "a finding outside the diff may stay, at its own grade"

### Finding N10 (Note)

- **Claim:** Two wording points on the frozen file. Task 1 asks that no temporary copy existed when the hash was taken, which no file can show afterwards; the later criterion on the hash time already proves the order that matters. Part E says its queries are written with every argument except the copy's path, but the base and changed commit ids also do not exist when the hash is taken.
- **Requirement ids:** FR-2.2
- **From:** reviewer-1:F7, INV-012
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:88`: "no temporary copy of the repository has been made yet"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:54`: "every argument except the copy's path"
  - `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-185726/TASK-WF-deliverable2OfIs-20261225-185726.md:103`

### Not defects

- Run output files making a copy's index out of date: the run records its index state before that output is written, and the addition uses the recorded state.
- The index folder inside a copy: a local diff holds tracked changes only.
- Whether the two scoring faults of N1 are one finding or two: nothing in the plan rests on it; one finding names both.

### Notes of the evidence validator

- All 50 cited ranges exist, every given quote matches and the lines are on topic. N3's 'first line only' statement is not backed by its own citations: add .dev/codegraph-migration/experiments/P3-T0/E2-help.md:294-299, which shows start lines only. I ran no codegraph query, so the 70-row outline count is unverified (the 49 definition lines are confirmed). N5's repair would also bar reading ~/.claude/CODEGRAPH.md, which SKILL.md:200 and plan line 69 need. N6's 'cannot pass' is firm for Task 2 but weaker for Task 3, where counts could still be taken on a merely stale index.
- On the first point: this session ran the outline of `src/superclaude/pr_submit/fsm.py` itself (`codegraph_node` with `symbolsOnly`) while preparing the debate. It printed 70 symbols, each with a start line only (`evaluate_push_decision` at 221, `push_fail_state` at 255). That output is not a file citation, so it is given here and not in the evidence list.
- On the repair of N5: the binding of file reads to the copy has to leave room for the skill files and the codegraph guide the run is told to read.

## Inferred requirements (Pass 2)

18 rows, each a line of `source.md` quoted word for word; a script compared every quote with its cited line and all 18 match (`artifacts/inferred-rows.json`). They are the repair instructions M1 to M18 of the first review.

## Inferred-claim audit

- `citations_inferred: 0`. Findings N4 and N5 each state one point as not run (what the impact call returns in a copy, what a run agent would read); neither is used as evidence.

## Recommendations

- **R-N1**: File: the plan. Change: count the distinct broken callers that any saved finding names while it blames the changed return value, wherever the finding sits and in either saved list (`findings` or `cross_cutting_observations`); a caller counts once. Verifier: the re-review of the repaired plan. Linked finding: N1. Priority: High.
- **R-N2**: File: the plan. Change: a false finding is any control finding whose stated fact is not borne out by the file texts of Part B, whatever it blames, or that blames the control change for a fault, or that reports the old defect; an opinion that states no false fact does not count; the run record lists each control finding with its ruling and the line that decides it. Verifier: the re-review of the repaired plan. Linked finding: N2. Priority: High.
- **R-N3**: File: the plan. Change: say how the outline way gets the end line, and judge 'nothing lost' by whether each range holds the whole function, in Part F, in the Task 3 criterion and in the adoption table rule. Verifier: the re-review of the repaired plan. Linked finding: N3. Priority: High.
- **R-N4**: File: the plan. Change: bind every command of the call to the copy, as Part H does for the runs; also save `readiness.worktree_root` and `symbols[]`; count the result only when the status is not blocked or failed, the worktree root is the copy, the index state is fresh and F is among the symbols; otherwise record 'not measured'. Verifier: the re-review of the repaired plan. Linked finding: N4. Priority: High.
- **R-N5**: File: the plan. Change: bind every file read and search to the copy and to the named skill files; copy run outputs into the package only after the last run has ended; reject a run whose transcript shows a read or search under `.dev/` of this checkout. Verifier: the re-review of the repaired plan. Linked finding: N5. Priority: High.
- **R-N6**: File: the plan. Change: each of those criteria accepts 'not measured' with the recorded index state and token. Verifier: the re-review of the repaired plan. Linked finding: N6. Priority: High.
- **R-N8**: File: the plan. Change: Task 5 checks, from the audit log and the transcript of each 'with' run, that the run recorded a fresh index and made the callers query, and records 'not measured' for the callers row otherwise; the addition says that a local diff counts as reviewed during the passes. Verifier: the re-review of the repaired plan. Linked finding: N8. Priority: High.
- **R-N7**: File: the plan. Change: Part F says which run the one extra run repeats, that its result replaces the first one, and how 'unclear' is tested once a fifth run exists. Verifier: the re-review of the repaired plan. Linked finding: N7. Priority: Medium.
- **R-N9**: File: the plan. Change: The record says that the measured addition asks for callers while the built rule only lets a confirmed finding stay, so the built review may not repeat the measured gain. Verifier: the re-review of the repaired plan. Linked finding: N9. Priority: Medium.
- **R-N10**: File: the plan. Change: No repair is run for a Note. If the text is touched anyway: drop the clause on the temporary copy and add the commit ids to the arguments Part E leaves open. Verifier: the re-review of the repaired plan. Linked finding: N10. Priority: Low.

## How this review was run

- First pass by this session, blind calibration 0.71; one labelled id against 18 read rows sent the review to two reviewers (rule 5 of the tier rubric).
- Reviewer 1 (persona analyzer): pinned and served `claude-sonnet-5-6`. Reviewer 2 (persona qa): pinned `claude-haiku-5-5`, served `gpt-6.1-sol` through the gateway, so the pin was not honoured for it. A third reviewer slot could not be filled.
- Merge by structured debate (`sc-adversarial-protocol`, compare mode): two rounds and a fault-finding round. Artifacts: `adversarial/adversarial/` in this folder; merged file `adversarial/merged-findings.md`.
- All 50 citations above were re-read by the evidence validator (served `claude-sonnet-5-6`) before this report was published; none was unfounded, one clause of N3 was dropped and N8 was regraded.
