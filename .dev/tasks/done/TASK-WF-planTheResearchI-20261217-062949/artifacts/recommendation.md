# Recommendation: a reviewer-first pull request template (issue 961, Task 11)

Covers: REQ-961001

## 0 What this document is

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 0.1 | This document answers REQ-961001 of issue 961: a reviewer can find the change scope and the validation quickly without losing evidence or checklist truth, and the recommendation says how it lines up with the issue templates and how automated pull requests would use it | [SOURCE] | `.dev/issues/961/issue-summary.md:55` |
| 0.2 | Each claim below carries exactly one of the tags MEASURED, JUDGMENT, SOURCE and NOT KNOWN, and a measurement and a judgment never share a row | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:21` |
| 0.3 | This research is research only: it edits no repository file and no old pull request, implements no formatter, and leaves the rollout until after review | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:17-25` |
| 0.4 | At the time this file was built `git status --short` showed no change outside the `.dev/` folder | [MEASURED] | `./artifacts/recommendation-tools/status-check.txt` |

## 1 The baseline

The full baseline is `./artifacts/baseline.md`.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The incumbent template `.github/PULL_REQUEST_TEMPLATE.md` at commit `acc38359bd2cfb771bddab09a445ef3c9061fb70` has 72 lines and 19 checkbox lines in four checklist groups | [MEASURED] | `./artifacts/baseline.md:8-11` |
| 1.2 | Its sections run in this order: Summary, Changes, Related Issues, the not-yet-available contribution section, the Checklist, Testing Methods, Screenshots and Notes | [SOURCE] | `./artifacts/baseline.md:17-29` |
| 1.3 | The only size figure in the incumbent is a guideline of about 200 lines of difference | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:40` |
| 1.4 | Its Related Issues section pre-fills only the closing word `Closes #` and offers no reference that does not close the issue | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:15` and `./artifacts/baseline.md:72` |
| 1.5 | Three things read the template and any variant must keep them working: the base-branch test, the two launch-context and real-host checklist-line tests, and the Generator-Constraint heading workflow, which reads the pull request body and not the template | [SOURCE] | `./artifacts/baseline.md:66-69` |
| 1.6 | The two template test files report 3 passed on the incumbent | [MEASURED] | `./artifacts/baseline.md:78` |
| 1.7 | GitHub shows the template file on new pull requests, and the example in the contributing guide is called an illustration only | [SOURCE] | `docs/developer-guide/contributing-code.md:221` |
| 1.8 | The pull request command passes a plain supplied body to the creation call | [SOURCE] | `./artifacts/baseline.md:40` |
| 1.9 | No template-loading step was found in the three pull-request command files | [MEASURED] | `./artifacts/baseline.md:42` |
| 1.10 | How the example pull requests 951 to 953 were actually created is not known | [NOT KNOWN] | `./artifacts/baseline.md:44` |

## 2 The sources compared, what was borrowed and what was rejected

The full comparison is `./artifacts/source-comparison.md` and `./artifacts/issue-template-conventions.md`.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | Five public templates were read on 2026-12-17: Kubernetes, Django, Home Assistant, NumPy and Airflow, together with GitHub's template documentation and the repository's own issue forms | [SOURCE] | `./artifacts/source-comparison.md:25-33` |
| 2.2 | No ranking of projects by review practice was run, so the five projects are examples and not a sample | [NOT KNOWN] | `./artifacts/source-comparison.md:10` |
| 2.3 | Four of the five public templates carry an AI disclosure prompt and three carry a linked-issue slot | [MEASURED] | rows 4.10 and 4.11 of `./artifacts/source-comparison.md` |
| 2.4 | Borrowed: a one-sentence scope line at the top, because Kubernetes, Home Assistant and NumPy each open with a summary of what the change does and why | [JUDGMENT] | row 7.1 of `./artifacts/source-comparison.md` |
| 2.5 | Borrowed: a note to the reviewer about what to look at first, placed before the checklist, because the incumbent puts its notes last | [JUDGMENT] | row 7.2 of `./artifacts/source-comparison.md` |
| 2.6 | Borrowed: a closing reference and a non-closing reference side by side, because the incumbent can close unfinished work | [JUDGMENT] | row 7.3 of `./artifacts/source-comparison.md` |
| 2.7 | Borrowed: a verification prompt that separates what ran from what did not run and why, and the explicit-unknown wording the repository's own forms already use | [JUDGMENT] | rows 7.5 and 7.6 of `./artifacts/source-comparison.md` |
| 2.8 | Borrowed for the size-aware variant only: the shape of Home Assistant's conditional checklists as an expanded path, and a breaking-change prompt, with their items left behind | [JUDGMENT] | rows 7.4 and 7.7 of `./artifacts/source-comparison.md` |
| 2.9 | Rejected: type-of-change lists, release-note blocks, first-time-contributor introductions, a box for reviewing other pull requests, and tracker or process boxes of other projects, because the incumbent already covers the need or each depends on a system of its own project | [JUDGMENT] | rows 8.1, 8.2, 8.4, 8.5 and 8.6 of `./artifacts/source-comparison.md` |
| 2.10 | Rejected: an AI usage disclosure, because it serves each project's own policy and no policy of this repository was read for this task | [JUDGMENT] | row 8.3 of `./artifacts/source-comparison.md` |
| 2.11 | Rejected: several template files chosen by a query parameter, because the automated path passes a body and a single file can hold a short path and an expanded path | [JUDGMENT] | rows 6.6 and 8.7 of `./artifacts/source-comparison.md` |
| 2.12 | The shipped issue templates state six conventions: size and scope up front, explicit unknowns, evidence labels, not applicable with a reason, a short path for small work, and what the reader is asked to do first | [SOURCE] | `./artifacts/issue-template-conventions.md:14-65` |
| 2.13 | No pull request size selector exists in the issue tiers or the complexity framework, so a size-aware variant needs its own rule | [JUDGMENT] | `./artifacts/issue-template-conventions.md:77` |

## 3 The three variants: what changes and how each was validated

The variant files are under `./artifacts/variants/`.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | Variant A differs from the incumbent in four hunks, which are three reworded prompts and one added line, and no line is removed | [MEASURED] | `./artifacts/variants/variant-a-minimal.md:7` |
| 3.2 | Variant A rewords the Summary prompt to ask for one sentence and what to look at first, rewords the Related Issues prompt to say when `Closes` and `Refs` apply, rewords the Testing Methods prompt to ask what ran and what did not and why, and adds the line `Refs #` | [MEASURED] | `./artifacts/variants/variant-a-minimal.md:8-14` |
| 3.3 | Variant A keeps the base-branch phrase once, the launch-contexts line once with all six required words, and the real-host line once with all four required words | [MEASURED] | `./artifacts/variants/variant-a-minimal.md:21-23` |
| 3.4 | Every other line of variant A is byte-identical to the incumbent, including the workflow, ledger and second-person-review lines and the not applicable and not run cases | [MEASURED] | `./artifacts/variants/variant-a-minimal.md:24` |
| 3.5 | Variant B differs from the incumbent in five hunks, which add 35 lines and reword 3 lines | [MEASURED] | `./artifacts/variants/variant-b-size-aware.md:7` |
| 3.6 | Variant B adds a Size path section with the size rule in a comment and two path boxes, and an Expanded path only section with four subsections: Change map by area, Risk, Rollout or rollback and Verification matrix | [MEASURED] | `./artifacts/variants/variant-b-size-aware.md:8` and `./artifacts/variants/variant-b-size-aware.md:14` |
| 3.7 | The size rule of variant B is written once, is labelled a proposal and not a shipped selector, and puts the threshold between the paths at 180 lines | [MEASURED] | `./artifacts/variants/variant-b-size-aware.md:24` and `./artifacts/variants/variant-b-size-aware.md:27` |
| 3.8 | Variant B keeps the same three must-survive lines and all four checklist groups, and its template text holds 21 checkbox lines, which are the 19 of the incumbent and its two path boxes | [MEASURED] | `./artifacts/variants/variant-b-size-aware.md:35-40` |
| 3.9 | The figures 180 and 200 are not validated against any set of pull requests | [NOT KNOWN] | `./artifacts/variants/variant-b-size-aware.md:29` |
| 3.10 | Variant C reorders the template to open with Scope in one line, Look at first, a Changed areas table and a Verification table, then Related Issues, Changes, the not-yet-available section, the Checklist, Screenshots and Notes, and it drops the Summary and Testing Methods headings | [MEASURED] | `./artifacts/variants/variant-c-reviewer-first.md:8`, `./artifacts/variants/variant-c-reviewer-first.md:10` and `./artifacts/variants/variant-c-reviewer-first.md:18` |
| 3.11 | Variant C also carries the reworded Related Issues prompt and the added line `Refs #` of variant A | [MEASURED] | `./artifacts/variants/variant-c-reviewer-first.md:20` |
| 3.12 | Variant C keeps the base-branch phrase once, the launch-contexts line once with all six required words, the real-host line once with all four required words, all four checklist groups and all 19 checkbox lines | [MEASURED] | `./artifacts/variants/variant-c-reviewer-first.md:29` and `./artifacts/variants/variant-c-reviewer-first.md:35-38` |
| 3.13 | Whether reviewers find the order of variant C easier to read than the incumbent order is not known | [NOT KNOWN] | `./artifacts/variants/variant-c-reviewer-first.md:57` |

## 4 The rendered examples

The renderings are the files under `./artifacts/renderings/`.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The three samples are pull request 951 (merged 2026-12-10), pull request 1408 (merged 2026-12-16) and pull request 1427 (merged 2026-12-17), and each body was fetched live on 2026-12-17 | [SOURCE] | `./artifacts/samples/pr-951-facts.md:7-8`, `./artifacts/samples/small-facts.md:7-8` and `./artifacts/samples/large-facts.md:7-8` |
| 4.2 | Pull request 951 has 1401 additions, 103 deletions and 7 changed files | [SOURCE] | `./artifacts/samples/pr-951-facts.md:10` |
| 4.3 | Pull request 1408 has 5 additions, 5 deletions and 2 changed files | [SOURCE] | `./artifacts/samples/small-facts.md:10` |
| 4.4 | Pull request 1427 has 4325 additions, 19 deletions and 61 changed files | [SOURCE] | `./artifacts/samples/large-facts.md:10` |
| 4.5 | The four renderings of pull request 951 are the files pr951-incumbent.md, pr951-variant-a.md, pr951-variant-b.md and pr951-variant-c.md | [SOURCE] | `./artifacts/renderings/pr951-incumbent.md`, `./artifacts/renderings/pr951-variant-a.md`, `./artifacts/renderings/pr951-variant-b.md` and `./artifacts/renderings/pr951-variant-c.md` |
| 4.6 | The four renderings of pull request 1408 are the files small-incumbent.md, small-variant-a.md, small-variant-b.md and small-variant-c.md | [SOURCE] | `./artifacts/renderings/small-incumbent.md`, `./artifacts/renderings/small-variant-a.md`, `./artifacts/renderings/small-variant-b.md` and `./artifacts/renderings/small-variant-c.md` |
| 4.7 | The four renderings of pull request 1427 are the files large-incumbent.md, large-variant-a.md, large-variant-b.md and large-variant-c.md | [SOURCE] | `./artifacts/renderings/large-incumbent.md`, `./artifacts/renderings/large-variant-a.md`, `./artifacts/renderings/large-variant-b.md` and `./artifacts/renderings/large-variant-c.md` |
| 4.8 | The rules for every rendering are that it uses only the facts of its fact sheet, uses a closing keyword only when the sheet says the work finished the issue, ticks a checklist line only when the sheet supports it, and never invents a result for a missing fact | [SOURCE] | `./artifacts/renderings/README.md:7-10` |
| 4.9 | Every rendering row that holds not run or not known is placed in every rendering of its sample, and a prompt field that no sheet row answers is written as not known | [SOURCE] | `./artifacts/renderings/README.md:13` and `./artifacts/renderings/README.md:16` |
| 4.10 | In variant C a verification row is labelled UNVERIFIED when its sheet row says marked not run or says nothing about a check, and INFERRED when the sheet reports a check as done, because the author of a rendering did not run the checks | [SOURCE] | `./artifacts/renderings/README.md:15` |
| 4.11 | The field Look at first reads not known in all three renderings of variant C, because no sheet row says where a reviewer should look first | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md`, `./artifacts/renderings/small-variant-c.md` and `./artifacts/renderings/large-variant-c.md` |
| 4.12 | The renderings of pull requests 951 and 1408 use a non-closing line `Refs #` and carry no closing keyword, and the four renderings of pull request 1427 carry the closing line `Closes #1423` because its sheet says it finished that issue | [MEASURED] | `grep -c 'Closes #[0-9]'` and `grep -c '^Refs #[0-9]'` over the twelve files of `./artifacts/renderings/`, and `./artifacts/samples/large-facts.md` |
| 4.13 | The as-merged body of pull request 951 has 9 headings and 9 checkbox lines with 6 ticked, and its incumbent rendering has 13 headings and 19 checkbox lines with 1 ticked | [MEASURED] | `./artifacts/renderings/pr951-incumbent-vs-as-merged.md` rows 1.5 and 1.6 |
| 4.14 | The validator printed checked 12 renderings plus the reference and the notes; FAILURES: 0, and its self-test printed SELFTEST OK missed=0 | [MEASURED] | `./artifacts/renderings/README.md:19-20` |
| 4.15 | No author other than the one who wrote the renderings filled a template, so how an independent author would fill each variant is not known | [NOT KNOWN] | `./artifacts/renderings/README.md:21` |
| 4.16 | Outside the `.dev/` folder pull request 1427 changes 668 lines in 8 files | [MEASURED] | `./artifacts/samples/selection.md:28` |
| 4.17 | The variant C rendering of pull request 951 has three Verification rows with the result not run and the label UNVERIFIED, which are the full repository test suite and typecheck, the current-head automated review that reached its timeout, and the model-backed rejected-merge witness with the paid or live full acceptance debate | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:31-33` |
| 4.18 | The same rendering has one Verification row for the test command of the body with the result not known and the label not known | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:27` |
| 4.19 | The same rendering has three Not known lines, which say that how the body was created, the commit list and whether the body was edited after the merge are not known | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:105`, `./artifacts/renderings/pr951-variant-c.md:107` and `./artifacts/renderings/pr951-variant-c.md:109` |
| 4.20 | The variant C rendering of pull request 1408 has two Verification rows with the result not known and the label not known, one on whether the change touches a gate or validator file and one on the statement that nothing is marked not run and that the verify-sync check reports drift | [MEASURED] | `./artifacts/renderings/small-variant-c.md:30-31` |
| 4.21 | The same rendering has three Not known lines, which say that whether an issue tracked the red integration, how the body was created and the commit list are not known | [MEASURED] | `./artifacts/renderings/small-variant-c.md:101`, `./artifacts/renderings/small-variant-c.md:103` and `./artifacts/renderings/small-variant-c.md:105` |
| 4.22 | The variant C rendering of pull request 1427 has six Verification rows with the result not known and the label not known, on the failing-first tests, the jq wrapper tests, the runbook check tests, the unverified Project step, the three listed deviations and the static check claim | [MEASURED] | `./artifacts/renderings/large-variant-c.md:28-29`, `./artifacts/renderings/large-variant-c.md:31` and `./artifacts/renderings/large-variant-c.md:33-35` |
| 4.23 | The same rendering has one Verification row with the result ran and the label INFERRED, which reports that no item is marked not run and that the body reports 5 failures of the full suite with explanations | [MEASURED] | `./artifacts/renderings/large-variant-c.md:36` |
| 4.24 | The same rendering has four Not known lines, which say that the state of issue 1267, how the body was created, whether three failures on a clean origin/integration still occur and the commit list are not known | [MEASURED] | `./artifacts/renderings/large-variant-c.md:108-114` |

## 5 The measurements

The table holds counts only; the judgments are kept apart in section 6. The counting procedure is section 2 of `./artifacts/measurements.md` and the counter is `./artifacts/measurements-tools/count.py`.

| # | Sample | Variant | Lookup scope | Lookup areas | Lookup verification | Lookup steps | Fields to fill | Comments removed | Comments left | Lines to delete | Author effort | Unnecessary lines | Unnecessary words | Tag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | pr951 | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 1 | 9 | 38 | 381 | [MEASURED] |
| 5.2 | pr951 | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 1 | 10 | 39 | 386 | [MEASURED] |
| 5.3 | pr951 | variant-b | 3 | 4 | 20 | 27 | 16 | 11 | 0 | 1 | 17 | 52 | 453 | [MEASURED] |
| 5.4 | pr951 | variant-c | 2 | 4 | 12 | 18 | 13 | 8 | 0 | 1 | 14 | 45 | 415 | [MEASURED] |
| 5.5 | small | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 0 | 8 | 39 | 389 | [MEASURED] |
| 5.6 | small | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 0 | 9 | 40 | 394 | [MEASURED] |
| 5.7 | small | variant-b | 3 | 4 | 14 | 21 | 16 | 11 | 0 | 9 | 25 | 42 | 419 | [MEASURED] |
| 5.8 | small | variant-c | 2 | 4 | 9 | 15 | 13 | 8 | 0 | 0 | 13 | 46 | 423 | [MEASURED] |
| 5.9 | large | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 1 | 9 | 39 | 389 | [MEASURED] |
| 5.10 | large | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 1 | 10 | 40 | 394 | [MEASURED] |
| 5.11 | large | variant-b | 3 | 4 | 20 | 27 | 16 | 11 | 0 | 1 | 17 | 53 | 461 | [MEASURED] |
| 5.12 | large | variant-c | 2 | 4 | 5 | 11 | 13 | 8 | 0 | 1 | 14 | 46 | 423 | [MEASURED] |

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.13 | The lookup steps of a rendering are its heading jumps plus its scrolls at the answer line of each of three questions, which are scope, changed areas and verification | [SOURCE] | `./artifacts/measurements.md:20` |
| 5.14 | The author effort of a rendering is its fields to fill plus its template lines to delete | [SOURCE] | `./artifacts/measurements.md:24` |
| 5.15 | The unnecessary lines of a rendering are its non-blank counted lines without a fact mark, and the unnecessary words are the words of those lines | [SOURCE] | `./artifacts/measurements.md:25` |
| 5.16 | The counts come from one counter following a written procedure, a lookup step is a count and not seconds, and the 40-line screen is an assumption | [SOURCE] | `./artifacts/measurements.md:59` and `./artifacts/measurements.md:61` |
| 5.17 | The rule for the verification answer line takes the last line that carries a verification fact mark as the answer line, so text that repeats verification facts further down raises the lookup count | [SOURCE] | `./artifacts/measurements.md:19` |
| 5.18 | The time a real reviewer needs to answer the three questions on a rendering is not known, because no human reviewer was timed | [NOT KNOWN] | `./artifacts/measurements.md:60` |

## 6 The tradeoffs

These are judgments. They cite the counts of section 5 by row and carry no counts of their own.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | Variant A is the smallest change to roll out and keeps the three reviewer questions where the incumbent has them, so it changes the reading path very little | [JUDGMENT] | rows 5.2, 5.6 and 5.10 of this file and `./artifacts/measurements.md` row 6.1 |
| 6.2 | Variant A helps with unfinished work because it gives the author a non-closing reference line to keep, but its testing prompt still sits after the checklist, so a not-run item is easy to miss | [JUDGMENT] | `./artifacts/measurements.md` rows 6.2 and 6.3 |
| 6.3 | Variant B helps on a large change because its change map and verification matrix answer the area and verification questions in tables, but it costs the author of a small change the work of deleting the expanded section by hand | [JUDGMENT] | `./artifacts/measurements.md` rows 6.4 and 6.5 |
| 6.4 | Variant B can lose evidence when an author ticks the wrong path box, because the rule counts size and not risk and nothing checks the choice against the real line count | [JUDGMENT] | `./artifacts/measurements.md` row 6.6 and `./artifacts/variants/variant-b-size-aware.md:51` |
| 6.5 | Variant C gives the shortest reading path, because scope, changed areas and verification sit at the top and a reviewer does not pass the checklist to reach them | [JUDGMENT] | rows 5.4, 5.8 and 5.12 of this file and `./artifacts/measurements.md` row 6.7 |
| 6.6 | Variant C costs the author two tables and more fields to fill, moves the checklist and the not-yet-available section below the top fields, and has no room for long reasoning in its one-line scope | [JUDGMENT] | rows 5.4, 5.8 and 5.12 of this file and `./artifacts/measurements.md` rows 6.8 and 6.9 |
| 6.7 | For missing evidence the incumbent relies on free text, variants A and B on the small path ask what did not run but do not force a row for it, and variant B on the expanded path and variant C make every check a row that needs a result and a reason | [JUDGMENT] | `./artifacts/measurements.md` row 6.10 |
| 6.8 | All three variants offer a non-closing reference next to the closing one, so unfinished work is not closed by the pre-filled word | [JUDGMENT] | `./artifacts/measurements.md` row 6.11 |
| 6.9 | No variant loses a checklist line of the incumbent, and the re-stated template-side assertions of the existing checks pass on the recommended text, while the whole base-branch test is not known to pass | [JUDGMENT] | `./artifacts/template-checks.md` rows 3.4 to 3.6, 3.8 and 4.15 and row 10.4 of this file |
| 6.10 | Variant C is the recommendation, because it is the strongest for a reader and already carries the reference-line change of variant A, so choosing it gives up none of that gain | [JUDGMENT] | `./artifacts/template-checks.md` rows 1.1 to 1.5 |
| 6.11 | The extra author effort and the extra unnecessary lines of variant C are accepted in return for the shorter reading path, and the choice does not rest on the size of its gap with variant B | [JUDGMENT] | `./artifacts/template-checks.md` row 1.10 |
| 6.12 | These judgments rest on three samples, one author of the renderings and no reviewer who read them, so they describe tendencies and do not prove that a reviewer finds anything faster | [JUDGMENT] | `./artifacts/measurements.md` row 6.13 |

## 7 The recommended diff

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 7.1 | The recommended text is the template text of variant C, and the diff below is the content of `./artifacts/recommended-template.diff`, inlined byte for byte | [SOURCE] | `./artifacts/recommended-template.diff` |
| 7.2 | The diff names one file, `.github/PULL_REQUEST_TEMPLATE.md`, holds two hunks, adds 25 lines and deletes 10 | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` |
| 7.3 | The dry-run check from the repository root printed `Checking patch .github/PULL_REQUEST_TEMPLATE.md...` and exit status 0, with no Skipped patch line | [MEASURED] | `./artifacts/apply-check-output.txt` |
| 7.4 | Applying the diff to a scratch copy of the incumbent outside the repository gives a file identical byte for byte to the recommended copy | [MEASURED] | `./artifacts/template-checks-tools/verify-output.txt` |
| 7.5 | The base-branch assertion, the launch-contexts assertion and the real-host assertion all pass on the recommended copy, as re-stated in a script because the tests read the repository file | [MEASURED] | `./artifacts/template-checks-tools/consumer-assertions-output.txt` lines 1 to 18 |

```diff
diff --git .github/PULL_REQUEST_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md
index 67c3f6699..69dc1624f 100644
--- .github/PULL_REQUEST_TEMPLATE.md
+++ .github/PULL_REQUEST_TEMPLATE.md
@@ -1,18 +1,37 @@
 # Pull Request
 
-## Summary
+## Scope in one line
 
-<!-- Briefly explain the purpose of this PR -->
+<!-- What this PR changes and why, in one line -->
 
-## Changes
+## Look at first
 
-<!-- List the major changes -->
--
+<!-- The file or area a reviewer should open first, and why -->
+
+## Changed areas
+
+<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->
+| Area | Files or directories | What changed |
+|---|---|---|
+| | | |
+
+## Verification
+
+<!-- One row per check. Result is `ran`, `not run` or `not applicable`. A ran row needs evidence, and a not run or not applicable row needs a reason. Label each claim VERIFIED, INFERRED or UNVERIFIED, and write "not known: <what was checked>" for what you could not find out. -->
+| Check | Result | Label | Evidence or reason |
+|---|---|---|---|
+| | | | |
 
 ## Related Issues
 
-<!-- Include related issue numbers, if any -->
+<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->
 Closes #
+Refs #
+
+## Changes
+
+<!-- List the major changes -->
+-
 
 ## Skill, command or agent changes (not available yet)
 
@@ -59,10 +78,6 @@ Not applicable: this PR does not change a skill, command or agent.
 - [ ] Add comments to complex logic.
 - [ ] Properly document API changes.
 
-## Testing Methods
-
-<!-- How to verify this PR works -->
-
 ## Screenshots (if applicable)
 
 <!-- Attach screenshots if there are UI changes -->
```

## 8 How it lines up with the issue templates

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 8.1 | The conventions of the issue templates shipped together with the issue-template rule, and the full issue template tells the author to tag every claim VERIFIED, INFERRED or UNVERIFIED | [SOURCE] | `./artifacts/issue-template-conventions.md:7-8` and `src/superclaude/core/ISSUE-FULL.md:7` |
| 8.2 | Aligned: the verification prompt asks for what was not run and writes not known with what was checked, the wording the issue forms use for an explicit unknown | [JUDGMENT] | `./artifacts/issue-template-conventions.md:29` and `./artifacts/template-checks.md` row 5.4 |
| 8.3 | Aligned: not applicable keeps a stated reason, and the verification table asks for a reason on every not run or not applicable row | [JUDGMENT] | `./artifacts/issue-template-conventions.md:47` |
| 8.4 | Deliberately different: the evidence labels are asked only on the rows of the verification table and not on every claim, because a label on every sentence costs the author more than the reviewer gains | [JUDGMENT] | `./artifacts/issue-template-conventions.md:37` |
| 8.5 | Deliberately different: scope and size are stated in plain words and a changed-areas table, and not as a factor score and tier, because a pull request author has no scored decisions to add up | [JUDGMENT] | `./artifacts/issue-template-conventions.md:20` |
| 8.6 | Deliberately different: a look-first line sits near the top, and the character limit on the first part of the issue template is left out because it belongs to the issue closeout step | [JUDGMENT] | `./artifacts/issue-template-conventions.md:65` |
| 8.7 | Deliberately different: the short path for small work is not in the recommended text, because no pull request size selector exists and the threshold of variant B is not validated, so it stays a variant | [JUDGMENT] | `./artifacts/issue-template-conventions.md:77` and `./artifacts/template-checks.md` row 5.7 |
| 8.8 | Deliberately different: the issue forms write N/A, but the recommended text keeps the words not applicable, because the incumbent checklist lines and the tests use those words | [JUDGMENT] | `./artifacts/template-checks.md` row 5.4 |

## 9 Automated pull requests and the formatter boundary

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 9.1 | The present creation path passes a plain supplied body with the body option and has no template-loading step | [SOURCE] | `./artifacts/baseline.md:40` and `./artifacts/baseline.md:42` |
| 9.2 | Issue 956 is the separate formatter report, and this research implements no formatter and changes no template-loading step | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:19` |
| 9.3 | Issue 956 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:25Z | [SOURCE] | `./artifacts/baseline.md` row 4.1 |
| 9.4 | Closure alone does not show that a formatter was implemented | [JUDGMENT] | `./artifacts/baseline.md` row 4.9 |
| 9.5 | An automated author could fill Scope in one line from the branch name and the commit subjects it already holds, and Changed areas by grouping the changed paths by first folder, as a description of what it could do and not as a formatter | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:46-47` |
| 9.6 | It could fill Verification from the commands it ran with the label VERIFIED only for what it observed, write not run with a reason for the rest, and write a closing word only when the work finished the issue | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:48-49` |
| 9.7 | The Look at first field cannot be derived from facts an automated author holds, so it would write not known there as the renderings do, unless a person or the author's own judgment fills it | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:50` and row 4.11 of this file |
| 9.8 | Any change that makes the creation path load the template or fill a body from it is formatter work outside this research, and it needs its own report because the formatter issue is closed | [JUDGMENT] | rows 9.2 and 9.3 |
| 9.9 | Live pull request creation with the recommended template was not run | [NOT KNOWN] | no creation call was made in this research |

## 10 The open unknowns

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 10.1 | The time a real reviewer needs, and whether a reviewer finds the answer at the counted place, are not known; measuring them needs several reviewers who did not write the renderings, each timed on the same three questions for every rendering in a counterbalanced order | [NOT KNOWN] | `./artifacts/measurements.md:60`, `./artifacts/measurements.md:62` and `./artifacts/measurements.md:63` |
| 10.2 | How an independent author would fill each variant is not known | [NOT KNOWN] | `./artifacts/renderings/README.md:21` |
| 10.3 | Whether the size threshold of variant B and the guideline figure fit this repository's pull requests is not known | [NOT KNOWN] | `./artifacts/variants/variant-b-size-aware.md:29` |
| 10.4 | Whether the whole base-branch test passes with the recommended text applied is not known, because only its template half was re-stated and its CLAUDE.md and hook halves were not run | [NOT KNOWN] | `./artifacts/template-checks.md` row 3.8 |
| 10.5 | How the example pull requests 951 to 953 were created is not known | [NOT KNOWN] | `./artifacts/baseline.md:44` |
| 10.6 | The commit dates of the public templates come from feed and history pages and the Kubernetes date is known to the day only, and the reason for the latest Kubernetes template change was not read | [NOT KNOWN] | rows 1.9 to 1.11 of `./artifacts/source-comparison.md` |
| 10.7 | The comment text inside the public templates was not read, because the extract carried headings and checklist text only | [NOT KNOWN] | row 1.12 of `./artifacts/source-comparison.md` |
| 10.8 | How GitHub's browser form shows the recommended template to a person opening a pull request was not checked | [NOT KNOWN] | no browser check was run in this research |

## 11 What the reviewer must decide

Each decision has one row per answer, and each row says what that answer would do.

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 11.1 | Decision one, replace the template with variant C, answer yes: a separate rollout pull request applies the saved diff to the template file and nothing else, after this review | [JUDGMENT] | section 7 |
| 11.2 | Decision one, replace the template with variant C, answer choose the smaller variant A: the rollout applies variant A instead, and the reviewer-first order is not tried | [JUDGMENT] | `./artifacts/variants/variant-a-minimal.md` |
| 11.3 | Decision one, replace the template with variant C, answer no: the template stays as it is and this research ends as a record | [JUDGMENT] | section 6 |
| 11.4 | Decision two, run a timed reviewer test before the rollout, answer yes: the rollout waits until several reviewers, each timed on the same three questions for every rendering in a counterbalanced order, have answered, and real reviewer time stops being unknown | [JUDGMENT] | row 10.1 |
| 11.5 | Decision two, run a timed reviewer test before the rollout, answer no: the rollout goes ahead on the counts and judgments here, and real reviewer time stays unknown | [JUDGMENT] | row 10.1 |
| 11.6 | Decision three, keep the Look at first field although an automated author cannot fill it, answer yes: the field stays and automated bodies write not known there until a person fills it | [JUDGMENT] | row 9.7 |
| 11.7 | Decision three, keep the Look at first field although an automated author cannot fill it, answer no: the field is dropped from the diff, and the reviewer relies on scope and changed areas alone | [JUDGMENT] | row 9.7 |
| 11.8 | Decision four, add a test that pins the new headings in the rollout, answer yes: the rollout also adds a test file, which is new work beyond the template change | [JUDGMENT] | `./artifacts/template-checks.md` row 6.2 |
| 11.9 | Decision four, add a test that pins the new headings in the rollout, answer no: only the template changes, and the existing tests keep guarding the three lines they read | [JUDGMENT] | `./artifacts/template-checks.md` row 6.2 |
| 11.10 | Decision five, update the contributing guide example in the rollout, answer yes: the rollout edits the guide so its example shows the new sections | [JUDGMENT] | `./artifacts/template-checks.md` rows 6.3 to 6.5 |
| 11.11 | Decision five, update the contributing guide example in the rollout, answer no: the guide stays as it is, and it remains an illustration that already differs from the template | [JUDGMENT] | `./artifacts/template-checks.md` rows 6.3 to 6.5 |
| 11.12 | Decision six, open a new report so the automated creation path can fill the template, answer yes: the formatter work gets a report of its own, since the earlier formatter report is closed, and this research changes nothing in it | [JUDGMENT] | rows 9.2, 9.3 and 9.8 |
| 11.13 | Decision six, open a new report so the automated creation path can fill the template, answer no: the automated path keeps passing a plain supplied body and authors fill the template by hand | [JUDGMENT] | rows 9.1 and 9.8 |

## 12 What was changed and what was not checked

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 12.1 | No repository file was changed: `git status --short` shows nothing outside `.dev/` | [MEASURED] | `./artifacts/recommendation-tools/status-check.txt` |
| 12.2 | No old pull request and no issue was changed, because the author issued only read calls on GitHub, although a complete log of every call was not audited | [JUDGMENT] | the author's account; the plan limits GitHub access to read calls at `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:17-25` |
| 12.3 | The rollout waits for the reviewer's answers to the decisions in the section headed What the reviewer must decide | [JUDGMENT] | section 11 |
| 12.4 | Live pull request creation, the browser's default template display and real reviewer timing were not checked | [NOT KNOWN] | rows 9.9, 10.1 and 10.8 |

## 13 Related issues

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 13.1 | Issue 958 is related context only and is not part of the acceptance text | [SOURCE] | `.dev/issues/961/issue-summary.md:26` |
| 13.2 | Issue 958 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:52Z | [SOURCE] | `./artifacts/baseline.md` row 4.5 |
