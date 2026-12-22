```yaml
contract_version: 1.9.0
status: partial          # citations_dropped 2 forces partial when above 0
mode: pre
tier_reached: 2
confidence_calibrated: 0.69   # mean of the two blind-calibrated reviewer cards (0.63, 0.75); the Tier 1 card calibrated 0.68
citations_total: 118
citations_revalidated: 118
citations_dropped: 2
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 3, label_high: 3, medium: 7, note: 7}
```

> **Citation budget: full re-read mode**
> - `citations_revalidated: 118` of 118.
> - `citations_dropped: 2` (it gates promotion, which does not apply to a pre-execution review).
> - `citations_dropped_extrapolated: 2` (`round(2 x 118 / 118)`). Recording only.
> The extrapolated value is telemetry, not a verdict.

# Reflect report: plan review (UC-1) of TASK-WF-designSpec-20261222-070259

## In plain words

Background: the regenerated plan for issue 1454 (14 tasks that change how `/sc:workflow` reviews and repairs a plan) was checked against its design and against the real code and tests it names. It is the second review: the first plan failed with 6 blocking findings, and this one fixes them. Two reviewers on different model classes, an adversarial debate and an independent citation re-check ran; the plan does not pass as written.
What each answer does: no answer is needed from this report. The next step is the plan repair (surgical route) for the 3 blocking findings. The five owner decisions of the design (D-1 to D-5) stay open and are not touched; D-3 still needs the owner's own go at plan approval.
Risks: one safety rule (Task 5's grade lookup) can accept a Safety finding for regrading on real reports, one text test can pass with the required line missing, and one acceptance check fails in this worktree. Reviewers read the code and ran no repository test, so each statement about an existing test is a static reading that the repair run should confirm with `uv run pytest`.

## Review summary

- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-070259/source.md`; plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-070259/TASK-WF-designSpec-20261222-070259.md`.
- Coverage (parsed): REQ-1454001 to REQ-1454005 all matched by `Covers:` lines, `coverage_pct` 1.0. Union with 36 inferred rows: 40 of 41 matched, `coverage_pct_union` 0.9756, `S_dev_density` 0.0244; the one unmatched row (INF-034) is carried by the Constraints section of the plan, which is not a task.
- Tier decision: Tier 2. Rule 4 fired (4 domains: code, tests, docs, config); the parse-density guard (36 inferred rows against 5 parsed) forbade a Tier 1 stop; the plan has 14 tasks and calibrated C was 0.68.
- Tier 2 topology: executor class sonnet excluded from the pool, so 2 reviewers (haiku class analyzer on Tasks 1 to 6, opus class qa on Tasks 7 to 14 and whole-plan questions), blind calibration by a sonnet-class calibrator (equal to the executor class, so `calibrator_diversity: degraded`), all one vendor (`t2_vendor_diversity: single`). Engine: requested panel, effective legacy (rule D4, gateway model aliases `claude-gw-*`). Reviewer 2 needed a second attempt: its first run stopped at the turn limit with no report, and the launch-level guard blocked a message to resume it, so a fresh turn-budgeted agent ran.
- Debate: `sc-adversarial-protocol` Mode A, depth standard: convergence 0.94 (16 of 17 points), base Variant 2, 25 invariant-probe findings (1 HIGH, verified and incorporated as part of row 1). Judge: sonnet class.
- Verdict: FAIL. 3 Blocking, 7 Medium, 7 Note.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|--------|----------------|----------------------|--------------|
| INF-001 | Split each text into units at lines matching `^## `. | source.md:46 | matched Task 1 (containment 1.0) |
| INF-002 | Compare units by label: normalised text = every line with all whitespace removed (the `_diff_w` rule, `:974-977`). | source.md:47 | matched Task 1 (containment 0.923) |
| INF-003 | append `- changed sections: <label>, <label>` or `- changed sections: none`. | source.md:52 | matched Task 1 (containment 1.0) |
| INF-004 | Safety exception: both briefs say a `Blocking (Safety):` finding blocks wherever it sits; every other outside-surface finding is `origin=unchanged`, non-blocking and listed under `unresolved` | source.md:58 | matched Task 8 (containment 0.722) |
| INF-005 | `refs/return-contract.md:36` wording change only. | source.md:59 | matched Task 8 (containment 0.857) |
| INF-006 | Exactly one such line and its captured word, lower-cased, equals `simple` gives `True`; zero lines, two or more lines, or any other word gives `False`. | source.md:65 | matched Task 2 (containment 1.0) |
| INF-007 | reads `<dir>/source.md` only when it is a regular, non-symlink file, prints `{"simple": true\|false}`, exit 0; a missing or unreadable `source.md` prints `{"simple": false}`. | source.md:66 | matched Task 2 (containment 1.0) |
| INF-008 | The coordinator writes "Simple plan: yes" or "Simple plan: no" from this output into its Wave 4 context and into every re-review and final-review brief; no plan key, no `quality-gates.md` rule. | source.md:67 | matched Task 9 (containment 0.647) |
| INF-009 | `E-REMEDIATE-SOURCE` when the new value is `True` and the old is `False`. | source.md:72 | matched Task 3 (containment 1.0) |
| INF-010 | `head_open and simple and review is None` -> `E-REMEDIATE-ARGS` "--review is required for the re-review of a Simple surgical package". | source.md:79 | matched Task 6 (containment 1.0) |
| INF-011 | Order guarantee: `regraded_check` runs before `repeat_count` and before any route is printed, at every cycle and at `--blocking 0` (the states `_narrow_state` excludes, `:890-896`). | source.md:82 | matched Task 6 (containment 0.867) |
| INF-012 | A prior line with status `regraded` on a package that is not Simple. | source.md:86 | matched Task 5 (containment 1.0) |
| INF-013 | The target is not a blocker of the review before, or its grade is unreadable, or it is Safety (DV-3 lookup order). "Unknown is not no." | source.md:87 | matched Task 5 (containment 0.909) |
| INF-014 | Pair rule: for each `regraded` prior `P` exactly one finding line carries `"regraded_of": "<cycles>:<P>"` (the same `n` rule as `repeat_of`, V7 `:1287-1298`), with `severity` `MAJOR`, `blocking` false and a non-empty `anchor` | source.md:88 | matched Task 5 (containment 0.952) |
| INF-015 | A `regraded` prior is not "standing" in `repeat_count`: it needs no `repeat_of` link and is not counted as open or regressed | source.md:89 | matched Task 4 (containment 0.9) |
| INF-016 | one new bullet after line 63 scoping `regraded` and the pair line to "`/sc:workflow` plan re-reviews of a Simple plan only" | source.md:96 | matched Task 12 (containment 0.857) |
| INF-017 | `sc-workflow-protocol/SKILL.md` Wave 4: the one sentence R2.9, placed in the existing review paragraph (`:91`). | source.md:97 | matched Task 9 (containment 0.923) |
| INF-018 | `remediation.md` section 2: the open-owner-decision paragraph of R3.2, after the fix-cycles paragraph (`:67`), with the three limits (review 3 only, same-blocker trigger, "ten remediation fields" pin). | source.md:101 | matched Task 7 (containment 0.75) |
| INF-019 | Guard test: row R0 returns `("escalate", False)` and `"handoff" not in rm.PRINTED_ROUTES`. | source.md:103 | matched Task 7 (containment 0.8) |
| INF-020 | the optional last `## After merge` section of R4.1 to R4.3. | source.md:107 | matched Task 10 (containment 0.833) |
| INF-021 | `managed-workspace.md` near `:55`: one sentence for the final archive reviewer to skip `## After merge` (R4.7). | source.md:108 | matched Task 13 (containment 0.923) |
| INF-022 | No script change: the gate reads three keys (`remediate.py:1757-1760`); implement enumerates tasks from checkboxes, numbers and `## Task N` headings (`sc-implement-protocol/SKILL.md:92-98`). | source.md:109 | matched Task 10 (containment 0.87) |
| INF-023 | one suite per rule 2 and rule 4 with the cases of the requirements' Test plan | source.md:122 | matched Task 14 (containment 0.833) |
| INF-024 | The plugin twin `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` must stay byte-equal (test `:2974`). | source.md:144 | matched Task 2 (containment 0.812) |
| INF-025 | `findings.py` and its callers are untouched (DV-4). | source.md:145 | matched Task 12 (containment 0.8) |
| INF-026 | run on every call except the one that route row R1 already decides, that is `--blocking` at least 1 and cycles at least `MAX_FIX_CYCLES` | source.md:184 | matched Task 6 (containment 0.833) |
| INF-027 | `changed_sections` removes only the front-matter `slug:` line from both texts before it splits them | source.md:185 | matched Task 1 (containment 0.727) |
| INF-028 | Task 1 edits that golden (its fixture plan has no `## ` heading, so the line is `- changed sections: preamble`) and names the edit in its acceptance criteria | source.md:186 | matched Task 1 (containment 1.0) |
| INF-029 | sit in a sibling test that is not marked xfail; the strict expected-failure test holds only the patched route assertion. | source.md:187 | matched Task 7 (containment 0.833) |
| INF-030 | the required text and the text test also cover the final-review bullet of `remediation.md` section 4 | source.md:188 | matched Task 9 (containment 0.8) |
| INF-031 | `regraded_check` refuses when either source says Safety | source.md:189 | matched Task 5 (containment 0.833) |
| INF-032 | every refusal test of Tasks 5 and 6 states its cycle and its `--blocking` value and asserts a message that only `regraded_check` can produce | source.md:193 | matched Task 5 (containment 0.727) |
| INF-033 | Task 9 states the coordinator step that runs `REM complexity --package <pkg>` before the Wave 4 reflect call and before each re-review and the final review. | source.md:195 | matched Task 9 (containment 1.0) |
| INF-034 | decision D-3 is stated once, as given by plan approval, and is not also listed as an open decision. | source.md:196 | UNMATCHED (best Task 5, 0.375); manual read: carried by the Constraints section of the plan (plan lines 24 and 26), which is not a task |
| INF-035 | the label read tolerates non-UTF-8 bytes in `source.md` (`errors="replace"`, as `_cmd_route` reads reviews) | source.md:197 | matched Task 2 (containment 0.769) |
| INF-036 | a regraded blocker whose route prints `none` (Medium pass already used, or `--medium` 0) is recorded in the run's `unresolved` list | source.md:198 | matched Task 5 (containment 0.786) |

All 36 quotes were verified verbatim against their cited spec lines by `artifacts/uc1_coverage.py` when the rows were emitted (one quote, INF-031, was dropped at emission for not being verbatim and re-emitted with the exact words); none is dropped now, so the union figures stand.

## Deviations


| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| 1 | Drift | Task 5, plan:121-125, :134 | Blocking (Decision): affected action is Task 5's accept rule and its acceptance bullet "where either source says Safety ... is refused" (plan:134). Plan:125 accepts a target when "at least one source shows `Blocking (Decision)` or `Blocking (Missing)` (or a blocking line)" and neither source says Safety. A blocking findings-v1 line with `category: other` and no report row that names its id is therefore accepted for regrading. The design (DV-3, source.md:21) orders the lookup as the line first (`safety` or `data-loss`, or not blocking: refuse), then the report row that names the id, "else unreadable: refuse", and the shared prompt lets a reviewer pick any category (document_review_loop_prompts.md:61). Real first-review reports number their rows and nothing requires a row to name the finding id (the table of the earlier review report starts every row with a row number, REPORT.md:74-81), so the row source is usually empty and the free category alone decides, which can let a `Blocking (Safety):` finding be regraded against the plan's own constraint (plan:20). Plan:121 also does not say which line wins when several lines hold the id as a whole token (`_whole_token` matches any whole token, so an id such as `3` also matches the text "at cycle 3"), so another finding's row can supply the grade: a Safety target can be accepted, or a valid regrade refused. Fix: refuse when no row names the id, define the row as the table row whose first cell is the id (refuse when two lines qualify or any qualifying line says Safety), and drop "(or a blocking line)" from the accept rule. | plan:20, :121-125, :134; source.md:21, :189; remediate.py:1192-1199; document_review_loop_prompts.md:61; .dev/reflect/pre-designSpec-20261222061806/REPORT.md:74-81 | HIGH |
| 2 | Drift | Task 8, plan:191, :193, :197; required-texts.md:38, :40 | Blocking (Decision): affected actions are Task 8's text test `test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence` and its acceptance bullet (plan:197). T-R5 and the plan put the "Simple plan:" line "in the re-review brief paragraph", but section 4 of remediation.md is a list of bullets with no such paragraph (remediation.md:94-103), so no target line is named. The sentence that T-R5 appends to the Repeat links bullet already holds the words "Simple plan: yes" (required-texts.md:38), so the test (plan:193) can pass with no brief line at all. Revision 1 row 5 (source.md:188) requires the line in every re-review brief. Without it re-reviewers never see "Simple plan: yes" and the regraded rule never applies. Fix: name the bullet that receives the line (the bullet at remediation.md:98 that describes the reviewer's brief) and pin text the regraded sentence does not hold, for example "Simple plan: no" and "written by the coordinator only from the output of `REM complexity`", inside that one bullet. | plan:191, :193, :197; required-texts.md:38, :40; remediation.md:94-103; source.md:188 | HIGH |
| 3 | Drift | Task 14, plan:306 | Blocking (Decision): affected action is Task 14's acceptance bullet "`git status --short` lists changes only under `src/`, `plugins/`, `tests/` and `.dev/`". The check fails as written: `docs/memory/reflect/deviation-patterns-issue-1454.md` exists in the worktree and is untracked, and reflect's Wave 5 writes that file. An implementer either fails Task 14 or moves reflect's memory file to pass the check. Fix: say that paths untracked before the run (the reflect memory file) are outside the check, or list `docs/memory/reflect/` among the allowed paths. | plan:306; docs/memory/reflect/deviation-patterns-issue-1454.md; src/superclaude/skills/sc-reflect-protocol/SKILL.md:601 | HIGH |
| 4 | Drift | Task 8 / T-R1, plan:191 | Medium: T-R1 rewrites `return-contract.md:36` to "changed sections plus addressed blockers (...)", but the Scope bullet of remediation.md keeps "changed lines plus prior blockers; the contract's `reflect_status` says so" and T-R1 only appends a sentence to it. After Task 8 that bullet says the contract holds wording it no longer holds. No test pins either phrase, so nothing turns red. Fix: reword the Scope bullet's clause the same way or leave return-contract.md:36 alone. | remediation.md:99; return-contract.md:36; required-texts.md:8, :10 | MEDIUM |
| 5 | Drift | Task 9 / T-R2, plan:209 | Medium: T-R2 tells the coordinator at Wave 4 to run `REM complexity --package <pkg>`. SKILL.md never defines `REM`; it names the script with its full path in Wave 4R. `REM` is defined only at remediation.md:5, a later step. A coordinator following SKILL.md at Wave 4 cannot resolve the alias. Fix: spell out the script path in the Wave 4 sentence or point to remediation.md:5. | SKILL.md:91; remediation.md:5; required-texts.md:16 | MEDIUM |
| 6 | Drift | Task 5 test, plan:130 | Medium: the Safety-row test builds a report row that "starts `Blocking (Safety):`" (plan:130; Revision 1 row 6, source.md:189 also says "starts with"), but real rows begin with a row number and category and carry the grade mid-row (the earlier report, REPORT.md:76). The test passes without proving the lookup on a real row and cannot catch row 1. Fix: add a case with a numbered table row whose grade is in the fourth cell. | plan:130; source.md:189; REPORT.md:76 | MEDIUM |
| 7 | Drift | T-R5 and Task 5, plan:122 | Medium: T-R5 tells the re-reviewer to mark `regraded` on any Simple plan (required-texts.md:38), but plan:122 says the rule is reachable only after a report with a findings block or rows that name the id. After a first review in the legacy format the card is refused, the re-review is retried once and a second refusal "ends the run as on `escalate`" (remediation.md:101). A Simple plan can then end FAIL where a surgical fix would have repaired the blocker. Fix: tell the re-reviewer to use `regraded` only when the review before has a findings block or id-naming rows. | required-texts.md:38; plan:122; remediation.md:101 | MEDIUM |
| 8 | Drift | Task 5 / Task 6, plan:126, :148 | Medium: the duplicate-prior check (V11) lives only in `repeat_count`, which runs only in the narrow state; at cycle 1 and at `--blocking 0` the new flow runs `_check_current_card`, `_check_prior_lines` and `regraded_check` only. Two prior lines for one id (`F1 regraded` and `F1 open`, or two `regraded` lines sharing one pair line) pass the pair rule. Routing is unchanged, but the card calls one blocker both demoted and open. Fix: refuse a duplicate prior id in `regraded_check` or `_check_prior_lines`. | remediate.py:201-227, :890-896, :1414-1418; plan:126, :148 | MEDIUM |
| 9 | Drift | Task 14, plan:305 | Medium: the `make test` acceptance bullet says "passes ... and no failure" and then "A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named there"; the Constraints allow that remaining failure (plan:27). The two halves disagree, so an implementer with one pre-existing failure cannot tell whether Task 14 passes. Fix: say "no failure other than one shown to fail identically on origin/integration". | plan:27, :305 | MEDIUM |
| 10 | Drift | Task 6 / Task 8, plan:148, :191 | Medium: remediation.md:41 says `route` requires `--review` "for the second surgical package in a row, below the cap and with blockers open". Task 6 adds a second requirement (a Simple open surgical head outside the state where route row R1 decides, plan:148), and Task 8 edits only the section 4 bullets (plan:191), so no task updates line 41. The script's refusal is coded, so the effect is a stale instruction, not a wrong route. Fix: add the Simple-head case to remediation.md:41 in Task 8. | remediation.md:41; plan:148, :191 | MEDIUM |
| 11 | Drift | Task 9 test, plan:211 | Note: the test's named checks, "Simple plan: yes" and "REM complexity", both occur in T-R2's first sentence (required-texts.md:14), so the test passes without the coordinator step unless it pins the step sentence (required-texts.md:16). The plan's phrase "with the step that runs it before the reflect call" names the step but leaves the pinned string open. | plan:211; required-texts.md:14, :16 | LOW |
| 12 | Drift | Task 14, plan:299 | Note: the suites README tells an author to add each new suite to its inventory table (README.md:87), and Task 14 does not list README.md among its files. Fixture plans placed beside a suite must not be `.yaml` files: the loader reads every `*.yaml` file in that folder as a suite (`suites_dir.glob("*.yaml")`). | src/superclaude/cli/eval/suites/README.md:87; src/superclaude/cli/eval/commands.py:681 | LOW |
| 13 | Drift | Constraints, plan:23 | Note: line 23 cites `tests/skills/test_workflow_remediation.py` "near line 3630" as a byte-equality test; the test at 3628-3634 searches both copies for a phrase and compares no bytes. The real byte-equality test is at 2974. | tests/skills/test_workflow_remediation.py:2974, :3628-3634 | LOW |
| 14 | Drift | Task 5 message and Task 6 fixtures, plan:126, :130, :151 | Note: the pair-rule message `<id>: a regraded_of line carries repeat_of` (plan:126) is unreachable through `_cmd_route`, because V8 in `_check_current_card` refuses `repeat_of` on a non-blocking finding first (remediate.py:1306-1307); it is reachable in the direct unit test of `regraded_check` (plan:128-130). The cycle-3 `--blocking 0` case of Task 6's first test uses a three-link `_chain` that plan:151 pairs with no `_with_reviews` call, and Task 6 does not name `_set_label` (it is defined at plan:67); a heading that contains a comma makes the `- changed sections:` line ambiguous (plan:41). | remediate.py:1306-1307; plan:41, :126-130, :151 | LOW |
| 15 | Drift | Task 1, plan:39 | Note: [INFERRED] edge inputs of `changed_sections`, reasoned from the algorithm text: a `## ` line inside a code fence makes a false unit, and inserting a repeated heading before an existing one renumbers `#2` and `#3` so later equal units read as changed. No route row reads the line (plan:52). | plan:39, :52; source.md:46 | LOW |
| 16 | Drift | Task 2, plan:63 | Note: the issue pipeline already reads the `- Complexity:` word (`tests/issue_pipeline/test_route_floor.py:231`); Task 2 adds a second, standard-library-only parser with its own rules, and no test pins the two to agree. remediate.py may not import package code (remediate.py:1182-1184). | plan:63; tests/issue_pipeline/test_route_floor.py:231; remediate.py:1182-1184 | LOW |
| 17 | Drift | REQ-1454001 delivery, source.md:147, :163 | Note: the effect of the Wave 4 sentence on a quick first review is disclosed as UNVERIFIED and left to the coordinator's recorded run (plan:209, plan:28). It is not a defect of the plan as written, but "the plan is ready" does not imply REQ-1454001 holds at the first review. | source.md:147, :163; plan:28, :209 | LOW |

## Adherence summary

- Spec units audited: 19 (5 requirements plus 14 tasks)
- Fully adherent: 11 (Tasks 3, 4, 7, 10, 11, 12, 13 and REQ-1454002 to REQ-1454005; the Revision 1 rulings for Tasks 1, 3, 4, 6 and 7 hold as written)
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 5 units with a Blocking or Medium row (Tasks 5, 6, 8, 9, 14) | Regression: 0; Note-level rows only: Tasks 1 and 2, REQ-1454001 and the Constraints

## Notes

- Revision 1 rulings confirmed in the plan text and against the code: the `decided` exception keeps `test_cli_route_repeat_at_the_cap_skips_link_checks` green (remediate.py:136-137; tests:3605-3609); only the front-matter `slug:` line is neutralised (remediate.py:519-520); the place golden is edited (tests:1944-1981); the strict expected-failure test has a sibling precondition test (plan:174); Task 5 refuses when either source says Safety (row 1 above is a gap in the lookup, not in the refusal); the label read tolerates non-UTF-8 bytes (plan:63, :67).
- Every existing `--review` call in `tests/skills/test_workflow_remediation.py:3508-3622` keeps its outcome under Task 6: calls without `--review` use a `source.md` of "the source" (non-Simple); calls with `--review` are either in the narrow state with `_two_surgical` or the cap case.
- Tasks 7 and 9 to 13: the placement targets exist and appear once; the inserted texts keep the pins at `tests/skills/test_workflow_remediation.py:2677-2682, :2804, :2815-2846, :3628-3659`, `tests/skills/test_review_severity_rule.py:197-204`, `tests/skills/test_review_prompt_overrides.py:123` and the single-line Wave 4 call (`tests/review/test_review_loop_end_to_end.py:194-204`).
- Test count: 5+5+1+2+7+9+5+4+1+3+3+1+1 = 47, as Task 14 says; `-k changed_sections` and `-k complexity` select only the new tests.
- Reviewer coverage: reviewer 1 (haiku class) read Tasks 1 to 6, reviewer 2 (opus class) read Tasks 7 to 14 and the whole-plan questions; reviewer 2 needed a second attempt after its first stopped at the turn limit with no report. No repository test was run in this review.

Not checked: no test or command was run; whether real Tier 1 and Tier 2 reports carry the finding id on a graded row beyond the one earlier report read (REPORT.md:74-81); the effect of the Wave 4 sentence on a quick first review.


## Grounding Gaps (dropped citations)

These citations were dropped by the evidence validator and corrected above; the statements they carried are true unless a gap says otherwise. No evidence-insufficient hunk exists, so there is no `grounding-gaps.yaml` and `needs_human_decision` stays false.

### Gap G-1
- **Original claim:** Notes: the single-line Wave 4 pin is cited as `tests/skills/test_review_loop_end_to_end.py:194-204`.
- **What the file shows:** No file exists at that path; the file is `tests/review/test_review_loop_end_to_end.py`, and lines 194-204 there say what the Notes claim. Corrected in the Notes above.

### Gap G-2
- **Original claim:** Row 14: Task 6's first test needs `_with_reviews` "which the task does not name" (plan:151).
- **What the file shows:** Plan:151 does name `_with_reviews` (cycle 1, and `_two_surgical` for cycle 2). What is missing is a `_with_reviews` call for the three-link cycle-3 chain, and the mention of `_set_label`. Corrected in row 14.


## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 118` = 0.03

## Recommendations

Priority order P0 to P2; every item names the file, the change and the check that confirms it.

### Recommendation R-1: Make the Task 5 grade lookup refuse when no row names the id
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-070259/TASK-WF-designSpec-20261222-070259.md` (Task 5, lines 119-134) and `artifacts/required-texts.md` T-R5 (line 38)
- **Change:** drop "(or a blocking line)" from the accept rule (line 125); define the report row as the table row whose first cell is the id and refuse when two lines qualify or any qualifying line says Safety; refuse a duplicate prior id; add a test with a numbered table row whose grade is mid-row; tell the re-reviewer to use `regraded` only when the review before has a findings block or rows that carry the id.
- **Verifier:** `uv run pytest tests/skills/test_workflow_remediation.py -k regraded -v`: a `category: other` line with no naming row is refused, and a numbered real-format row is read.
- **Linked deviation(s):** rows 1, 6, 7, 8
- **Priority:** P0

### Recommendation R-2: Name the bullet that receives the "Simple plan:" line
- **File:** the same plan (Task 8, lines 191-199), `artifacts/required-texts.md` T-R5 (lines 38 and 40) and `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (section 4, lines 94-103, and line 41)
- **Change:** put the re-review line in the bullet at remediation.md:98 and pin that bullet alone with text the regraded sentence does not hold; align the Scope bullet (line 99) with the changed `return-contract.md:36`; add the Simple-head case to remediation.md:41.
- **Verifier:** the Task 8 test fails on the unchanged file and passes only with the line in that bullet.
- **Linked deviation(s):** rows 2, 4, 10
- **Priority:** P0

### Recommendation R-3: Make the Task 14 acceptance checks hold in this worktree
- **File:** the same plan (Task 14, lines 305 and 306)
- **Change:** allow paths untracked before the run (`docs/memory/reflect/`) in the `git status --short` bullet; say "no failure other than one shown to fail identically on origin/integration" in the `make test` bullet.
- **Verifier:** the bullet's check passes in this worktree before any task runs.
- **Linked deviation(s):** rows 3, 9
- **Priority:** P0

### Recommendation R-4: Spell out `REM` at Wave 4 and pin the coordinator step
- **File:** the same plan (Task 9, lines 209 and 211) and `artifacts/required-texts.md` T-R2 (lines 14 and 16)
- **Change:** write the script path, or point to remediation.md:5, in the Wave 4 sentence; pin "before the reflect call the coordinator runs `REM complexity --package <pkg>`" in the test.
- **Verifier:** the Task 9 test fails when only T-R2's first sentence is present.
- **Linked deviation(s):** rows 5, 11
- **Priority:** P1

### Recommendation R-5: Settle the Notes
- **File:** the same plan (Constraints line 23, Task 1 line 41, Task 2 line 63, Task 5 line 126, Task 6 line 151, Task 14 line 299)
- **Change:** cite the real byte-equality test; note the comma-label, code-fence and parser-agreement limits; name `_with_reviews` and `_set_label` for the cycle-3 test; add the suites README and the `.yaml` fixture rule to Task 14.
- **Verifier:** the repaired plan's re-review lists no Note row of these kinds.
- **Linked deviation(s):** rows 12 to 17
- **Priority:** P2

## Telemetry

```yaml
telemetry:
  t2_engine_requested: panel
  t2_engine_effective: legacy
  panel_fallback_reason: gateway aliases (claude-gw-tier1a, claude-gw-tier1b, claude-gw-tier2) cannot launch the panel's pinned native model ids
  executor_class_source: log-heuristic   # the session's own model (claude-gw-tier1b) equals the sonnet alias
  executor_class_resolved: true
  executor_exclusion_degraded: false
  t2_model_class_diversity: degraded
  t2_vendor_diversity: single
  t2_effective_diversity: none
  calibrator_diversity: degraded
  reviewer_models: [claude-gw-tier2, claude-gw-tier1a]
  reviewer_personas: [analyzer, qa]
  degraded_components: ["graph:stale"]
  memory_hits: 2
  memory_misses: 0
```
