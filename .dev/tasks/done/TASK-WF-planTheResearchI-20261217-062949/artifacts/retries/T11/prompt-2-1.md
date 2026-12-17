d9cd885dc9072c6d634c71e8973d47a005097727
Review one task for spec compliance.

Task brief: ## Task 11: Assemble the recommendation for review

Depends on: Task 10

Covers: REQ-961001

Create `./artifacts/recommendation.md`, the one document the coordinator posts to issue 961 for review. In plain language, in this order: the baseline in a short summary pointing to `./artifacts/baseline.md`; the sources compared and what was borrowed or rejected (`./artifacts/source-comparison.md`); the variants; the rendered examples with links to the files in `./artifacts/renderings/`; the measurements table copied from `./artifacts/measurements.md`, kept apart from the judgments; the tradeoffs; the recommended exact diff, inlined from `./artifacts/recommended-template.diff`; how the recommendation lines up with, or deliberately differs from, the shipped issue templates; how automated PR creation would use it and where the formatter boundary lies (issue 956 owns any formatter or template-loading change, this research implements none, and the present creation path takes a plain supplied body); the open unknowns; and the questions the reviewer must decide, each with what each answer would do. State that no repository file, no old PR and no issue was changed, and that rollout waits for review.
Acceptance criteria (ids):
T11.AC1: `./artifacts/recommendation.md` contains all the sections above in that order, and the diff inlined in it matches `./artifacts/recommended-template.diff` byte for byte.
T11.AC2: A reviewer can find the change scope and the validation of each variant within the document without opening another file, and the document keeps evidence tags and the `not run` or `not known` cases from the renderings.
T11.AC3: It names issue 958 only as related and not as acceptance, states the formatter boundary with issue 956, and records what was not checked (live PR creation, browser defaults, real reviewer timing).
T11.AC4: `git status --short` shows no change outside `.dev/`.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: d9cd885dc9072c6d634c71e8973d47a005097727
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/status-check.txt. The full text of these files as written is in /tmp/reflect-961/review/T11-2-1-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py
index d49a0ed84..48e81f025 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py
@@ -90,10 +90,10 @@ out.append("## 3 The three variants: what changes and how each was validated\n\n
 ]))
 
 out.append("## 4 The rendered examples\n\nThe renderings are the files under `./artifacts/renderings/`.\n\n" + table([
-    ("4.1", "The three samples are pull request 951 (merged 2026-12-10), pull request 1408 (merged 2026-12-16) and pull request 1427 (merged 2026-12-17), and each body was fetched live on 2026-12-17", "SOURCE", "`./artifacts/samples/pr-951-facts.md:7`, `./artifacts/samples/small-facts.md:7` and `./artifacts/samples/large-facts.md:7`"),
-    ("4.2", "Pull request 951 has 1401 additions, 103 deletions and 7 changed files", "MEASURED", "`./artifacts/samples/pr-951-facts.md:10`"),
-    ("4.3", "Pull request 1408 has 5 additions, 5 deletions and 2 changed files", "MEASURED", "`./artifacts/samples/small-facts.md:10`"),
-    ("4.4", "Pull request 1427 has 4325 additions, 19 deletions and 61 changed files, and outside the `.dev/` folder it changes 668 lines in 8 files", "MEASURED", "`./artifacts/samples/large-facts.md:10` and `./artifacts/samples/selection.md:28`"),
+    ("4.1", "The three samples are pull request 951 (merged 2026-12-10), pull request 1408 (merged 2026-12-16) and pull request 1427 (merged 2026-12-17), and each body was fetched live on 2026-12-17", "SOURCE", "`./artifacts/samples/pr-951-facts.md:7-8`, `./artifacts/samples/small-facts.md:7-8` and `./artifacts/samples/large-facts.md:7-8`"),
+    ("4.2", "Pull request 951 has 1401 additions, 103 deletions and 7 changed files", "SOURCE", "`./artifacts/samples/pr-951-facts.md:10`"),
+    ("4.3", "Pull request 1408 has 5 additions, 5 deletions and 2 changed files", "SOURCE", "`./artifacts/samples/small-facts.md:10`"),
+    ("4.4", "Pull request 1427 has 4325 additions, 19 deletions and 61 changed files", "SOURCE", "`./artifacts/samples/large-facts.md:10`"),
     ("4.5", "The four renderings of pull request 951 are the files pr951-incumbent.md, pr951-variant-a.md, pr951-variant-b.md and pr951-variant-c.md", "SOURCE", "`./artifacts/renderings/pr951-incumbent.md`, `./artifacts/renderings/pr951-variant-a.md`, `./artifacts/renderings/pr951-variant-b.md` and `./artifacts/renderings/pr951-variant-c.md`"),
     ("4.6", "The four renderings of pull request 1408 are the files small-incumbent.md, small-variant-a.md, small-variant-b.md and small-variant-c.md", "SOURCE", "`./artifacts/renderings/small-incumbent.md`, `./artifacts/renderings/small-variant-a.md`, `./artifacts/renderings/small-variant-b.md` and `./artifacts/renderings/small-variant-c.md`"),
     ("4.7", "The four renderings of pull request 1427 are the files large-incumbent.md, large-variant-a.md, large-variant-b.md and large-variant-c.md", "SOURCE", "`./artifacts/renderings/large-incumbent.md`, `./artifacts/renderings/large-variant-a.md`, `./artifacts/renderings/large-variant-b.md` and `./artifacts/renderings/large-variant-c.md`"),
@@ -105,6 +105,15 @@ out.append("## 4 The rendered examples\n\nThe renderings are the files under `./
     ("4.13", "The as-merged body of pull request 951 has 9 headings and 9 checkbox lines with 6 ticked, and its incumbent rendering has 13 headings and 19 checkbox lines with 1 ticked", "MEASURED", "`./artifacts/renderings/pr951-incumbent-vs-as-merged.md` rows 1.5 and 1.6"),
     ("4.14", "The validator printed checked 12 renderings plus the reference and the notes; FAILURES: 0, and its self-test printed SELFTEST OK missed=0", "MEASURED", "`./artifacts/renderings/README.md:19-20`"),
     ("4.15", "No author other than the one who wrote the renderings filled a template, so how an independent author would fill each variant is not known", "NOT KNOWN", "`./artifacts/renderings/README.md:21`"),
+    ("4.16", "Outside the `.dev/` folder pull request 1427 changes 668 lines in 8 files", "MEASURED", "`./artifacts/samples/selection.md:28`"),
+    ("4.17", "The variant C rendering of pull request 951 has three Verification rows with the result not run and the label UNVERIFIED, which are the full repository test suite and typecheck, the current-head automated review that reached its timeout, and the model-backed rejected-merge witness with the paid or live full acceptance debate", "MEASURED", "`./artifacts/renderings/pr951-variant-c.md:31-33`"),
+    ("4.18", "The same rendering has one Verification row for the test command of the body with the result not known and the label not known", "MEASURED", "`./artifacts/renderings/pr951-variant-c.md:27`"),
+    ("4.19", "The same rendering has three Not known lines, which say that how the body was created, the commit list and whether the body was edited after the merge are not known", "MEASURED", "`./artifacts/renderings/pr951-variant-c.md:105`, `./artifacts/renderings/pr951-variant-c.md:107` and `./artifacts/renderings/pr951-variant-c.md:109`"),
+    ("4.20", "The variant C rendering of pull request 1408 has two Verification rows with the result not known and the label not known, one on whether the change touches a gate or validator file and one on the statement that nothing is marked not run and that the verify-sync check reports drift", "MEASURED", "`./artifacts/renderings/small-variant-c.md:30-31`"),
+    ("4.21", "The same rendering has three Not known lines, which say that whether an issue tracked the red integration, how the body was created and the commit list are not known", "MEASURED", "`./artifacts/renderings/small-variant-c.md:101`, `./artifacts/renderings/small-variant-c.md:103` and `./artifacts/renderings/small-variant-c.md:105`"),
+    ("4.22", "The variant C rendering of pull request 1427 has six Verification rows with the result not known and the label not known, on the failing-first tests, the jq wrapper tests, the runbook check tests, the unverified Project step, the three listed deviations and the static check claim", "MEASURED", "`./artifacts/renderings/large-variant-c.md:28-29`, `./artifacts/renderings/large-variant-c.md:31` and `./artifacts/renderings/large-variant-c.md:33-35`"),
+    ("4.23", "The same rendering has one Verification row with the result ran and the label INFERRED, which reports that no item is marked not run and that the body reports 5 failures of the full suite with explanations", "MEASURED", "`./artifacts/renderings/large-variant-c.md:36`"),
+    ("4.24", "The same rendering has four Not known lines, which say that the state of issue 1267, how the body was created, whether three failures on a clean origin/integration still occur and the commit list are not known", "MEASURED", "`./artifacts/renderings/large-variant-c.md:108-114`"),
 ]))
 
 out.append("## 5 The measurements\n\nThe table holds counts only; the judgments are kept apart in section 6. The counting procedure is section 2 of `./artifacts/measurements.md` and the counter is `./artifacts/measurements-tools/count.py`.\n\n"
@@ -126,7 +135,7 @@ out.append("## 6 The tradeoffs\n\nThese are judgments. They cite the counts of s
     ("6.6", "Variant C costs the author two tables and more fields to fill, moves the checklist and the not-yet-available section below the top fields, and has no room for long reasoning in its one-line scope", "JUDGMENT", "rows 5.4, 5.8 and 5.12 of this file and `./artifacts/measurements.md` rows 6.8 and 6.9"),
     ("6.7", "For missing evidence the incumbent relies on free text, variants A and B on the small path ask what did not run but do not force a row for it, and variant B on the expanded path and variant C make every check a row that needs a result and a reason", "JUDGMENT", "`./artifacts/measurements.md` row 6.10"),
     ("6.8", "All three variants offer a non-closing reference next to the closing one, so unfinished work is not closed by the pre-filled word", "JUDGMENT", "`./artifacts/measurements.md` row 6.11"),
-    ("6.9", "No variant loses a checklist line of the incumbent, and the three existing checks still pass on the recommended text", "JUDGMENT", "`./artifacts/template-checks.md` rows 3.4 to 3.6 and 4.15"),
+    ("6.9", "No variant loses a checklist line of the incumbent, and the re-stated template-side assertions of the existing checks pass on the recommended text, while the whole base-branch test is not known to pass", "JUDGMENT", "`./artifacts/template-checks.md` rows 3.4 to 3.6, 3.8 and 4.15 and row 10.4 of this file"),
     ("6.10", "Variant C is the recommendation, because it is the strongest for a reader and already carries the reference-line change of variant A, so choosing it gives up none of that gain", "JUDGMENT", "`./artifacts/template-checks.md` rows 1.1 to 1.5"),
     ("6.11", "The extra author effort and the extra unnecessary lines of variant C are accepted in return for the shorter reading path, and the choice does not rest on the size of its gap with variant B", "JUDGMENT", "`./artifacts/template-checks.md` row 1.10"),
     ("6.12", "These judgments rest on three samples, one author of the renderings and no reviewer who read them, so they describe tendencies and do not prove that a reviewer finds anything faster", "JUDGMENT", "`./artifacts/measurements.md` row 6.13"),
@@ -156,12 +165,11 @@ out.append("## 9 Automated pull requests and the formatter boundary\n\n" + table
     ("9.2", "Issue 956 is the separate formatter report, and this research implements no formatter and changes no template-loading step", "SOURCE", f"`{PLAN}:19`"),
     ("9.3", "Issue 956 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:25Z", "SOURCE", "`./artifacts/baseline.md` row 4.1"),
     ("9.4", "Closure alone does not show that a formatter was implemented", "JUDGMENT", "`./artifacts/baseline.md` row 4.9"),
-    ("9.5", "Issue 958 is related context only and is not part of the acceptance text", "SOURCE", "`.dev/issues/961/issue-summary.md:26`"),
-    ("9.6", "An automated author could fill Scope in one line from the branch name and the commit subjects it already holds, and Changed areas by grouping the changed paths by first folder, as a description of what it could do and not as a formatter", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:46-47`"),
-    ("9.7", "It could fill Verification from the commands it ran with the label VERIFIED only for what it observed, write not run with a reason for the rest, and write a closing word only when the work finished the issue", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:48-49`"),
-    ("9.8", "The Look at first field cannot be derived from facts an automated author holds, so it would write not known there as the renderings do, unless a person or the author's own judgment fills it", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:50` and row 4.11 of this file"),
-    ("9.9", "Any change that makes the creation path load the template or fill a body from it is formatter work outside this research, and it needs its own report because the formatter issue is closed", "JUDGMENT", "rows 9.2 and 9.3"),
-    ("9.10", "Live pull request creation with the recommended template was not run", "NOT KNOWN", "no creation call was made in this research"),
+    ("9.5", "An automated author could fill Scope in one line from the branch name and the commit subjects it already holds, and Changed areas by grouping the changed paths by first folder, as a description of what it could do and not as a formatter", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:46-47`"),
+    ("9.6", "It could fill Verification from the commands it ran with the label VERIFIED only for what it observed, write not run with a reason for the rest, and write a closing word only when the work finished the issue", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:48-49`"),
+    ("9.7", "The Look at first field cannot be derived from facts an automated author holds, so it would write not known there as the renderings do, unless a person or the author's own judgment fills it", "JUDGMENT", "`./artifacts/variants/variant-c-reviewer-first.md:50` and row 4.11 of this file"),
+    ("9.8", "Any change that makes the creation path load the template or fill a body from it is formatter work outside this research, and it needs its own report because the formatter issue is closed", "JUDGMENT", "rows 9.2 and 9.3"),
+    ("9.9", "Live pull request creation with the recommended template was not run", "NOT KNOWN", "no creation call was made in this research"),
 ]))
 
 out.append("## 10 The open unknowns\n\n" + table([
@@ -182,21 +190,26 @@ out.append("## 11 What the reviewer must decide\n\nEach decision has one row per
     q("11.3", "Decision one, replace the template with variant C, answer no: the template stays as it is and this research ends as a record", "section 6"),
     q("11.4", "Decision two, run a timed reviewer test before the rollout, answer yes: the rollout waits until several reviewers, each timed on the same three questions for every rendering in a counterbalanced order, have answered, and real reviewer time stops being unknown", "row 10.1"),
     q("11.5", "Decision two, run a timed reviewer test before the rollout, answer no: the rollout goes ahead on the counts and judgments here, and real reviewer time stays unknown", "row 10.1"),
-    q("11.6", "Decision three, keep the Look at first field although an automated author cannot fill it, answer yes: the field stays and automated bodies write not known there until a person fills it", "row 9.8"),
-    q("11.7", "Decision three, keep the Look at first field although an automated author cannot fill it, answer no: the field is dropped from the diff, and the reviewer relies on scope and changed areas alone", "row 9.8"),
+    q("11.6", "Decision three, keep the Look at first field although an automated author cannot fill it, answer yes: the field stays and automated bodies write not known there until a person fills it", "row 9.7"),
+    q("11.7", "Decision three, keep the Look at first field although an automated author cannot fill it, answer no: the field is dropped from the diff, and the reviewer relies on scope and changed areas alone", "row 9.7"),
     q("11.8", "Decision four, add a test that pins the new headings in the rollout, answer yes: the rollout also adds a test file, which is new work beyond the template change", "`./artifacts/template-checks.md` row 6.2"),
     q("11.9", "Decision four, add a test that pins the new headings in the rollout, answer no: only the template changes, and the existing tests keep guarding the three lines they read", "`./artifacts/template-checks.md` row 6.2"),
     q("11.10", "Decision five, update the contributing guide example in the rollout, answer yes: the rollout edits the guide so its example shows the new sections", "`./artifacts/template-checks.md` rows 6.3 to 6.5"),
     q("11.11", "Decision five, update the contributing guide example in the rollout, answer no: the guide stays as it is, and it remains an illustration that already differs from the template", "`./artifacts/template-checks.md` rows 6.3 to 6.5"),
-    q("11.12", "Decision six, open a new report so the automated creation path can fill the template, answer yes: the formatter work gets a report of its own, since the earlier formatter report is closed, and this research changes nothing in it", "rows 9.2, 9.3 and 9.9"),
-    q("11.13", "Decision six, open a new report so the automated creation path can fill the template, answer no: the automated path keeps passing a plain supplied body and authors fill the template by hand", "rows 9.1 and 9.9"),
+    q("11.12", "Decision six, open a new report so the automated creation path can fill the template, answer yes: the formatter work gets a report of its own, since the earlier formatter report is closed, and this research changes nothing in it", "rows 9.2, 9.3 and 9.8"),
+    q("11.13", "Decision six, open a new report so the automated creation path can fill the template, answer no: the automated path keeps passing a plain supplied body and authors fill the template by hand", "rows 9.1 and 9.8"),
 ]))
 
 out.append("## 12 What was changed and what was not checked\n\n" + table([
     ("12.1", "No repository file was changed: `git status --short` shows nothing outside `.dev/`", "MEASURED", "`./artifacts/recommendation-tools/status-check.txt`"),
     ("12.2", "No old pull request and no issue was changed, because the author issued only read calls on GitHub, although a complete log of every call was not audited", "JUDGMENT", "the author's account; the plan limits GitHub access to read calls at `" + PLAN + ":17-25`"),
     ("12.3", "The rollout waits for the reviewer's answers to the decisions in the section headed What the reviewer must decide", "JUDGMENT", "section 11"),
-    ("12.4", "Live pull request creation, the browser's default template display and real reviewer timing were not checked", "NOT KNOWN", "rows 9.10, 10.1 and 10.8"),
+    ("12.4", "Live pull request creation, the browser's default template display and real reviewer timing were not checked", "NOT KNOWN", "rows 9.9, 10.1 and 10.8"),
+]))
+
+out.append("## 13 Related issues\n\n" + table([
+    ("13.1", "Issue 958 is related context only and is not part of the acceptance text", "SOURCE", "`.dev/issues/961/issue-summary.md:26`"),
+    ("13.2", "Issue 958 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:52Z", "SOURCE", "`./artifacts/baseline.md` row 4.5"),
 ]))
 
 text = "\n".join(out)
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md
index ebfe1315a..a7a989b87 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md
@@ -74,10 +74,10 @@ The renderings are the files under `./artifacts/renderings/`.
 
 | # | Claim | Tag | Evidence |
 |---|---|---|---|
-| 4.1 | The three samples are pull request 951 (merged 2026-12-10), pull request 1408 (merged 2026-12-16) and pull request 1427 (merged 2026-12-17), and each body was fetched live on 2026-12-17 | [SOURCE] | `./artifacts/samples/pr-951-facts.md:7`, `./artifacts/samples/small-facts.md:7` and `./artifacts/samples/large-facts.md:7` |
-| 4.2 | Pull request 951 has 1401 additions, 103 deletions and 7 changed files | [MEASURED] | `./artifacts/samples/pr-951-facts.md:10` |
-| 4.3 | Pull request 1408 has 5 additions, 5 deletions and 2 changed files | [MEASURED] | `./artifacts/samples/small-facts.md:10` |
-| 4.4 | Pull request 1427 has 4325 additions, 19 deletions and 61 changed files, and outside the `.dev/` folder it changes 668 lines in 8 files | [MEASURED] | `./artifacts/samples/large-facts.md:10` and `./artifacts/samples/selection.md:28` |
+| 4.1 | The three samples are pull request 951 (merged 2026-12-10), pull request 1408 (merged 2026-12-16) and pull request 1427 (merged 2026-12-17), and each body was fetched live on 2026-12-17 | [SOURCE] | `./artifacts/samples/pr-951-facts.md:7-8`, `./artifacts/samples/small-facts.md:7-8` and `./artifacts/samples/large-facts.md:7-8` |
+| 4.2 | Pull request 951 has 1401 additions, 103 deletions and 7 changed files | [SOURCE] | `./artifacts/samples/pr-951-facts.md:10` |
+| 4.3 | Pull request 1408 has 5 additions, 5 deletions and 2 changed files | [SOURCE] | `./artifacts/samples/small-facts.md:10` |
+| 4.4 | Pull request 1427 has 4325 additions, 19 deletions and 61 changed files | [SOURCE] | `./artifacts/samples/large-facts.md:10` |
 | 4.5 | The four renderings of pull request 951 are the files pr951-incumbent.md, pr951-variant-a.md, pr951-variant-b.md and pr951-variant-c.md | [SOURCE] | `./artifacts/renderings/pr951-incumbent.md`, `./artifacts/renderings/pr951-variant-a.md`, `./artifacts/renderings/pr951-variant-b.md` and `./artifacts/renderings/pr951-variant-c.md` |
 | 4.6 | The four renderings of pull request 1408 are the files small-incumbent.md, small-variant-a.md, small-variant-b.md and small-variant-c.md | [SOURCE] | `./artifacts/renderings/small-incumbent.md`, `./artifacts/renderings/small-variant-a.md`, `./artifacts/renderings/small-variant-b.md` and `./artifacts/renderings/small-variant-c.md` |
 | 4.7 | The four renderings of pull request 1427 are the files large-incumbent.md, large-variant-a.md, large-variant-b.md and large-variant-c.md | [SOURCE] | `./artifacts/renderings/large-incumbent.md`, `./artifacts/renderings/large-variant-a.md`, `./artifacts/renderings/large-variant-b.md` and `./artifacts/renderings/large-variant-c.md` |
@@ -89,6 +89,15 @@ The renderings are the files under `./artifacts/renderings/`.
 | 4.13 | The as-merged body of pull request 951 has 9 headings and 9 checkbox lines with 6 ticked, and its incumbent rendering has 13 headings and 19 checkbox lines with 1 ticked | [MEASURED] | `./artifacts/renderings/pr951-incumbent-vs-as-merged.md` rows 1.5 and 1.6 |
 | 4.14 | The validator printed checked 12 renderings plus the reference and the notes; FAILURES: 0, and its self-test printed SELFTEST OK missed=0 | [MEASURED] | `./artifacts/renderings/README.md:19-20` |
 | 4.15 | No author other than the one who wrote the renderings filled a template, so how an independent author would fill each variant is not known | [NOT KNOWN] | `./artifacts/renderings/README.md:21` |
+| 4.16 | Outside the `.dev/` folder pull request 1427 changes 668 lines in 8 files | [MEASURED] | `./artifacts/samples/selection.md:28` |
+| 4.17 | The variant C rendering of pull request 951 has three Verification rows with the result not run and the label UNVERIFIED, which are the full repository test suite and typecheck, the current-head automated review that reached its timeout, and the model-backed rejected-merge witness with the paid or live full acceptance debate | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:31-33` |
+| 4.18 | The same rendering has one Verification row for the test command of the body with the result not known and the label not known | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:27` |
+| 4.19 | The same rendering has three Not known lines, which say that how the body was created, the commit list and whether the body was edited after the merge are not known | [MEASURED] | `./artifacts/renderings/pr951-variant-c.md:105`, `./artifacts/renderings/pr951-variant-c.md:107` and `./artifacts/renderings/pr951-variant-c.md:109` |
+| 4.20 | The variant C rendering of pull request 1408 has two Verification rows with the result not known and the label not known, one on whether the change touches a gate or validator file and one on the statement that nothing is marked not run and that the verify-sync check reports drift | [MEASURED] | `./artifacts/renderings/small-variant-c.md:30-31` |
+| 4.21 | The same rendering has three Not known lines, which say that whether an issue tracked the red integration, how the body was created and the commit list are not known | [MEASURED] | `./artifacts/renderings/small-variant-c.md:101`, `./artifacts/renderings/small-variant-c.md:103` and `./artifacts/renderings/small-variant-c.md:105` |
+| 4.22 | The variant C rendering of pull request 1427 has six Verification rows with the result not known and the label not known, on the failing-first tests, the jq wrapper tests, the runbook check tests, the unverified Project step, the three listed deviations and the static check claim | [MEASURED] | `./artifacts/renderings/large-variant-c.md:28-29`, `./artifacts/renderings/large-variant-c.md:31` and `./artifacts/renderings/large-variant-c.md:33-35` |
+| 4.23 | The same rendering has one Verification row with the result ran and the label INFERRED, which reports that no item is marked not run and that the body reports 5 failures of the full suite with explanations | [MEASURED] | `./artifacts/renderings/large-variant-c.md:36` |
+| 4.24 | The same rendering has four Not known lines, which say that the state of issue 1267, how the body was created, whether three failures on a clean origin/integration still occur and the commit list are not known | [MEASURED] | `./artifacts/renderings/large-variant-c.md:108-114` |
 
 ## 5 The measurements
 
@@ -132,7 +141,7 @@ These are judgments. They cite the counts of section 5 by row and carry no count
 | 6.6 | Variant C costs the author two tables and more fields to fill, moves the checklist and the not-yet-available section below the top fields, and has no room for long reasoning in its one-line scope | [JUDGMENT] | rows 5.4, 5.8 and 5.12 of this file and `./artifacts/measurements.md` rows 6.8 and 6.9 |
 | 6.7 | For missing evidence the incumbent relies on free text, variants A and B on the small path ask what did not run but do not force a row for it, and variant B on the expanded path and variant C make every check a row that needs a result and a reason | [JUDGMENT] | `./artifacts/measurements.md` row 6.10 |
 | 6.8 | All three variants offer a non-closing reference next to the closing one, so unfinished work is not closed by the pre-filled word | [JUDGMENT] | `./artifacts/measurements.md` row 6.11 |
-| 6.9 | No variant loses a checklist line of the incumbent, and the three existing checks still pass on the recommended text | [JUDGMENT] | `./artifacts/template-checks.md` rows 3.4 to 3.6 and 4.15 |
+| 6.9 | No variant loses a checklist line of the incumbent, and the re-stated template-side assertions of the existing checks pass on the recommended text, while the whole base-branch test is not known to pass | [JUDGMENT] | `./artifacts/template-checks.md` rows 3.4 to 3.6, 3.8 and 4.15 and row 10.4 of this file |
 | 6.10 | Variant C is the recommendation, because it is the strongest for a reader and already carries the reference-line change of variant A, so choosing it gives up none of that gain | [JUDGMENT] | `./artifacts/template-checks.md` rows 1.1 to 1.5 |
 | 6.11 | The extra author effort and the extra unnecessary lines of variant C are accepted in return for the shorter reading path, and the choice does not rest on the size of its gap with variant B | [JUDGMENT] | `./artifacts/template-checks.md` row 1.10 |
 | 6.12 | These judgments rest on three samples, one author of the renderings and no reviewer who read them, so they describe tendencies and do not prove that a reviewer finds anything faster | [JUDGMENT] | `./artifacts/measurements.md` row 6.13 |
@@ -230,12 +239,11 @@ index 67c3f6699..69dc1624f 100644
 | 9.2 | Issue 956 is the separate formatter report, and this research implements no formatter and changes no template-loading step | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:19` |
 | 9.3 | Issue 956 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:25Z | [SOURCE] | `./artifacts/baseline.md` row 4.1 |
 | 9.4 | Closure alone does not show that a formatter was implemented | [JUDGMENT] | `./artifacts/baseline.md` row 4.9 |
-| 9.5 | Issue 958 is related context only and is not part of the acceptance text | [SOURCE] | `.dev/issues/961/issue-summary.md:26` |
-| 9.6 | An automated author could fill Scope in one line from the branch name and the commit subjects it already holds, and Changed areas by grouping the changed paths by first folder, as a description of what it could do and not as a formatter | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:46-47` |
-| 9.7 | It could fill Verification from the commands it ran with the label VERIFIED only for what it observed, write not run with a reason for the rest, and write a closing word only when the work finished the issue | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:48-49` |
-| 9.8 | The Look at first field cannot be derived from facts an automated author holds, so it would write not known there as the renderings do, unless a person or the author's own judgment fills it | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:50` and row 4.11 of this file |
-| 9.9 | Any change that makes the creation path load the template or fill a body from it is formatter work outside this research, and it needs its own report because the formatter issue is closed | [JUDGMENT] | rows 9.2 and 9.3 |
-| 9.10 | Live pull request creation with the recommended template was not run | [NOT KNOWN] | no creation call was made in this research |
+| 9.5 | An automated author could fill Scope in one line from the branch name and the commit subjects it already holds, and Changed areas by grouping the changed paths by first folder, as a description of what it could do and not as a formatter | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:46-47` |
+| 9.6 | It could fill Verification from the commands it ran with the label VERIFIED only for what it observed, write not run with a reason for the rest, and write a closing word only when the work finished the issue | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:48-49` |
+| 9.7 | The Look at first field cannot be derived from facts an automated author holds, so it would write not known there as the renderings do, unless a person or the author's own judgment fills it | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md:50` and row 4.11 of this file |
+| 9.8 | Any change that makes the creation path load the template or fill a body from it is formatter work outside this research, and it needs its own report because the formatter issue is closed | [JUDGMENT] | rows 9.2 and 9.3 |
+| 9.9 | Live pull request creation with the recommended template was not run | [NOT KNOWN] | no creation call was made in this research |
 
 ## 10 The open unknowns
 
@@ -261,14 +269,14 @@ Each decision has one row per answer, and each row says what that answer would d
 | 11.3 | Decision one, replace the template with variant C, answer no: the template stays as it is and this research ends as a record | [JUDGMENT] | section 6 |
 | 11.4 | Decision two, run a timed reviewer test before the rollout, answer yes: the rollout waits until several reviewers, each timed on the same three questions for every rendering in a counterbalanced order, have answered, and real reviewer time stops being unknown | [JUDGMENT] | row 10.1 |
 | 11.5 | Decision two, run a timed reviewer test before the rollout, answer no: the rollout goes ahead on the counts and judgments here, and real reviewer time stays unknown | [JUDGMENT] | row 10.1 |
-| 11.6 | Decision three, keep the Look at first field although an automated author cannot fill it, answer yes: the field stays and automated bodies write not known there until a person fills it | [JUDGMENT] | row 9.8 |
-| 11.7 | Decision three, keep the Look at first field although an automated author cannot fill it, answer no: the field is dropped from the diff, and the reviewer relies on scope and changed areas alone | [JUDGMENT] | row 9.8 |
+| 11.6 | Decision three, keep the Look at first field although an automated author cannot fill it, answer yes: the field stays and automated bodies write not known there until a person fills it | [JUDGMENT] | row 9.7 |
+| 11.7 | Decision three, keep the Look at first field although an automated author cannot fill it, answer no: the field is dropped from the diff, and the reviewer relies on scope and changed areas alone | [JUDGMENT] | row 9.7 |
 | 11.8 | Decision four, add a test that pins the new headings in the rollout, answer yes: the rollout also adds a test file, which is new work beyond the template change | [JUDGMENT] | `./artifacts/template-checks.md` row 6.2 |
 | 11.9 | Decision four, add a test that pins the new headings in the rollout, answer no: only the template changes, and the existing tests keep guarding the three lines they read | [JUDGMENT] | `./artifacts/template-checks.md` row 6.2 |
 | 11.10 | Decision five, update the contributing guide example in the rollout, answer yes: the rollout edits the guide so its example shows the new sections | [JUDGMENT] | `./artifacts/template-checks.md` rows 6.3 to 6.5 |
 | 11.11 | Decision five, update the contributing guide example in the rollout, answer no: the guide stays as it is, and it remains an illustration that already differs from the template | [JUDGMENT] | `./artifacts/template-checks.md` rows 6.3 to 6.5 |
-| 11.12 | Decision six, open a new report so the automated creation path can fill the template, answer yes: the formatter work gets a report of its own, since the earlier formatter report is closed, and this research changes nothing in it | [JUDGMENT] | rows 9.2, 9.3 and 9.9 |
-| 11.13 | Decision six, open a new report so the automated creation path can fill the template, answer no: the automated path keeps passing a plain supplied body and authors fill the template by hand | [JUDGMENT] | rows 9.1 and 9.9 |
+| 11.12 | Decision six, open a new report so the automated creation path can fill the template, answer yes: the formatter work gets a report of its own, since the earlier formatter report is closed, and this research changes nothing in it | [JUDGMENT] | rows 9.2, 9.3 and 9.8 |
+| 11.13 | Decision six, open a new report so the automated creation path can fill the template, answer no: the automated path keeps passing a plain supplied body and authors fill the template by hand | [JUDGMENT] | rows 9.1 and 9.8 |
 
 ## 12 What was changed and what was not checked
 
@@ -277,4 +285,11 @@ Each decision has one row per answer, and each row says what that answer would d
 | 12.1 | No repository file was changed: `git status --short` shows nothing outside `.dev/` | [MEASURED] | `./artifacts/recommendation-tools/status-check.txt` |
 | 12.2 | No old pull request and no issue was changed, because the author issued only read calls on GitHub, although a complete log of every call was not audited | [JUDGMENT] | the author's account; the plan limits GitHub access to read calls at `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:17-25` |
 | 12.3 | The rollout waits for the reviewer's answers to the decisions in the section headed What the reviewer must decide | [JUDGMENT] | section 11 |
-| 12.4 | Live pull request creation, the browser's default template display and real reviewer timing were not checked | [NOT KNOWN] | rows 9.10, 10.1 and 10.8 |
+| 12.4 | Live pull request creation, the browser's default template display and real reviewer timing were not checked | [NOT KNOWN] | rows 9.9, 10.1 and 10.8 |
+
+## 13 Related issues
+
+| # | Claim | Tag | Evidence |
+|---|---|---|---|
+| 13.1 | Issue 958 is related context only and is not part of the acceptance text | [SOURCE] | `.dev/issues/961/issue-summary.md:26` |
+| 13.2 | Issue 958 is CLOSED with the reason NOT_PLANNED at 2026-12-17T03:24:52Z | [SOURCE] | `./artifacts/baseline.md` row 4.5 |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T11.AC2 at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md:71-91 anchor="the document keeps evidence tags and the `not run` or `not known` cases from the renderings" chk=y,n,n,n family=rendering-cases-dropped fix=In section 4, add one row per sample listing the actual not-run and not-known cases from its renderings (for example PR 951: the full test suite and typecheck, the current-head automated review, and the model-backed witness, each not run and UNVERIFIED at renderings/pr951-variant-c.md:31-33, plus the Not known lines at :105-109), each with a tag and a file:line citation: Section 4 (rendered examples) states only the rules for not-run and not-known cases (rows 4.9, 4.10) and gives one concrete case, the Look at first field reading not known (row 4.11). None of the specific not-run checks or Not known facts in t
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md:233 anchor="Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues." chk=n,n,n,y family=issue-958-placement fix=Move row 9.5 under a heading named Related issues, and keep it out of section 9: Issue 958 is named correctly as related only and not as acceptance, so AC3 itself is met. But it is named in section 9, and the document has no related-issues section, so the literal placement constraint is broken. Fixing it changes no decision.
Saved-probe re-check hit locations (may be empty): 43:| 2.7 | Borrowed: a verification prompt that separates wh
60:| 3.4 | Every other line of variant A is byte-identical t
85:| 4.9 | Every rendering row that holds not run or not kno
86:| 4.10 | In variant C a verification row is labelled UNVE
93:| 4.17 | The variant C rendering of pull request 951 has 
95:| 4.19 | The same rendering has three Not known lines, wh
96:| 4.20 | The variant C rendering of pull request 1408 has
97:| 4.21 | The same rendering has three Not known lines, wh
99:| 4.23 | The same rendering has one Verification row with
100:| 4.24 | The same rendering has four Not known lines, wh
142:| 6.7 | For missing evidence the incumbent relies on fre
189:+<!-- One row per check. Result is `ran`, `not run` or `
225:| 8.1 | The conventions of the issue templates shipped t
226:| 8.2 | Aligned: the verification prompt asks for what w
227:| 8.3 | Aligned: not applicable keeps a stated reason, a
243:| 9.6 | It could fill Verification from the commands it 
246:| 9.9 | Live pull request creation with the recommended 
255:| 10.4 | Whether the whole base-branch test passes with 
.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md:294:| 13.1 | Issue 958 i
.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md:295:| 13.2 | Issue 958 i
.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.
.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.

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
