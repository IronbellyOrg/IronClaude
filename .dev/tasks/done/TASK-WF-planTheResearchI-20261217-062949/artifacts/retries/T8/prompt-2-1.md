7b987ab9cdd1a272195756fbcf6630b2228bdaf3
Review one task for spec compliance.

Task brief: ## Task 8: Render the incumbent and the three variants on each sample

Depends on: Task 7

Create the twelve renderings in `./artifacts/renderings/`, named `<sample>-<variant>.md` with sample in `pr951`, `small`, `large` and variant in `incumbent`, `variant-a`, `variant-b`, `variant-c`. For each sample the incumbent rendering is the template at the baseline commit filled from the fact sheet; for PR 951 also keep its recorded body (`./artifacts/samples/pr-951-body.md`) beside it as the as-merged reference and say how the incumbent rendering differs from it. Each rendering uses only the facts in that sample's fact sheet. A fact the sheet does not have stays as `not run`, `not applicable` or `not known`, never an invented result; a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used; a checklist line is ticked only when the fact sheet supports it. For the size-aware variant, apply its size rule using the sample's real line count and say which path applied.
Acceptance criteria (ids):
T8.AC1: Twelve files exist in `./artifacts/renderings/` with the names above, and each one begins with a one-line header naming the sample, the variant, and the template or variant version used.
T8.AC2: In every rendering, a grep for an inserted `Closes` keyword matches only for a sample whose fact sheet says the work finished the issue, and every `not run` or `not known` in a fact sheet appears in the rendering.
T8.AC3: The renderings of PR 951 state which fetched body version they were drawn from.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: 7b987ab9cdd1a272195756fbcf6630b2228bdaf3
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-as-merged-reference.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/check-renderings.py. The full text of these files as written is in /tmp/reflect-961/review/T8-2-1-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
index 8121f91f9..7a682537f 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
@@ -8,7 +8,7 @@ Rendering of sample large (pull request 1427, body fetched 2026-12-17T07:36:48Z
 
 Pass large values to jq through files in the release-testing scripts and fix five runbook gaps from the first live rehearsal (issue 1423).
 
-Look at first: Start with src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh (18 additions, 6 deletions), then the three test files under tests/skills (594 additions); 53 of the 61 files are plan package files under .dev/tasks.
+Look at first: Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.
 
 ## Changes
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
index b90c20f10..b63978ac8 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
@@ -13,7 +13,7 @@ Rendering of sample large (pull request 1427, body fetched 2026-12-17T07:36:48Z
 
 Pass large values to jq through files in the release-testing scripts and fix five runbook gaps from the first live rehearsal (issue 1423).
 
-Look at first: Start with src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh (18 additions, 6 deletions), then the three test files under tests/skills (594 additions); 53 of the 61 files are plan package files under .dev/tasks.
+Look at first: Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.
 
 ## Changes
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
index 91606f6ac..4945b3ae5 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
@@ -10,7 +10,7 @@ Pass large values to jq through files in the release-testing scripts and fix fiv
 
 ## Look at first
 
-Start with src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh (18 additions, 6 deletions), then the three test files under tests/skills (594 additions); 53 of the 61 files are plan package files under .dev/tasks.
+Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.
 
 ## Changed areas
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md
index 25b6ed78f..df44b3b96 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md
@@ -7,9 +7,9 @@
 | 1.1 | The as-merged reference is the unchanged body fetched on 2026-12-17T07:36:07Z, when the pull request was last updated at 2026-12-10T20:06:38Z, and it is saved as `./artifacts/renderings/pr951-as-merged-reference.md` | [SOURCE] | `./artifacts/samples/pr-951-fetch-time.txt`, the field updatedAt of `./artifacts/samples/pr-951-fetch.json`, and `cmp ./artifacts/samples/pr-951-body.md ./artifacts/renderings/pr951-as-merged-reference.md` printed nothing |
 | 1.2 | Both documents use the same eight section headings, and only the incumbent rendering has the four group headings under Checklist | [MEASURED] | `grep -n '^#'` over the as-merged body and over the rendering without its header |
 | 1.3 | The as-merged checklist has 9 boxes of which 6 are ticked, none of the 19 incumbent checklist lines appears in it word for word, and it holds neither the launch-contexts line nor the real-host line | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over the as-merged body, and a line-by-line search for each of the 19 template lines |
-| 1.4 | The incumbent rendering has 19 checklist boxes of which 3 are ticked | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over `./artifacts/renderings/pr951-incumbent.md` without its header |
+| 1.4 | The incumbent rendering has 19 checklist boxes of which 2 are ticked | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over `./artifacts/renderings/pr951-incumbent.md` without its header |
 | 1.5 | 25 non-blank lines of the as-merged body are absent from the rendering, 40 non-blank lines of the rendering are absent from the as-merged body, and 10 non-blank lines are identical in both | [MEASURED] | `grep -vxFf` run both ways between the two files, counting non-blank lines |
-| 1.6 | The as-merged body has 728 words and the rendering has 689 words | [MEASURED] | `wc -w` over each file, the rendering without its header |
+| 1.6 | The as-merged body has 728 words and the rendering has 678 words | [MEASURED] | `wc -w` over each file, the rendering without its header |
 | 1.7 | The as-merged Related Issues line reads `Refs #376. This PR does not establish whole-issue acceptance or authorize closure.` and the rendering writes the same non-closing reference with a shorter bracketed note | [SOURCE] | `./artifacts/samples/pr-951-body.md:16` and the Related Issues section of `./artifacts/renderings/pr951-incumbent.md` |
 | 1.8 | The as-merged Notes holds paragraphs on the reflect rejection status, a prepared witness recipe marked NOT RUN and the preserved branches, and the body ends with a generated-by line, while the rendering Notes holds only the three not-known lines because the fact sheet does not carry those paragraphs | [SOURCE] | `./artifacts/samples/pr-951-body.md:43` to `./artifacts/samples/pr-951-body.md:49` |
 | 1.9 | The rendering loses the long reasoning of the as-merged Summary and Notes, because a rendering may use only the fact sheet, and it gains the incumbent shape with unticked lines wherever the sheet is silent | [JUDGMENT] | rows 1.3 to 1.8 |
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md
index ec3bafa34..594ef5a46 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md
@@ -36,7 +36,7 @@ This is an explicitly authorized existing bug-fix PR. Real callers checked: refl
 
 - [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
 - [ ] For collaborators: Used a topic branch (not directly committed to main).
-- [x] Branch rebased onto `origin/integration` (no conflicts). (the body says the existing PR branch was rebased onto fork origin/integration)
+- [ ] Branch rebased onto `origin/integration` (no conflicts).
 - [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).
 
 ### Code Quality
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md
index be90553ce..d95b0c1ff 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md
@@ -8,7 +8,7 @@ Rendering of sample pr951 (pull request 951, body fetched 2026-12-17T07:36:07Z (
 
 Continue the 30-criterion scoring repair on integration by closing the original-candidate and readable-report agreement gaps.
 
-Look at first: Start with src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py, the largest source change (393 additions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
+Look at first: Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
 
 ## Changes
 
@@ -37,7 +37,7 @@ This is an explicitly authorized existing bug-fix PR. Real callers checked: refl
 
 - [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
 - [ ] For collaborators: Used a topic branch (not directly committed to main).
-- [x] Branch rebased onto `origin/integration` (no conflicts). (the body says the existing PR branch was rebased onto fork origin/integration)
+- [ ] Branch rebased onto `origin/integration` (no conflicts).
 - [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).
 
 ### Code Quality
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md
index 9d1c80426..36bc22bd2 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md
@@ -13,7 +13,7 @@ Rendering of sample pr951 (pull request 951, body fetched 2026-12-17T07:36:07Z (
 
 Continue the 30-criterion scoring repair on integration by closing the original-candidate and readable-report agreement gaps.
 
-Look at first: Start with src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py, the largest source change (393 additions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
+Look at first: Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
 
 ## Changes
 
@@ -71,7 +71,7 @@ This is an explicitly authorized existing bug-fix PR. Real callers checked: refl
 
 - [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
 - [ ] For collaborators: Used a topic branch (not directly committed to main).
-- [x] Branch rebased onto `origin/integration` (no conflicts). (the body says the existing PR branch was rebased onto fork origin/integration)
+- [ ] Branch rebased onto `origin/integration` (no conflicts).
 - [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).
 
 ### Code Quality
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
index 5d67bc978..fa7161bb0 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
@@ -10,7 +10,7 @@ Continue the 30-criterion scoring repair on integration by closing the original-
 
 ## Look at first
 
-Start with src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py, the largest source change (393 additions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
+Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).
 
 ## Changed areas
 
@@ -58,7 +58,7 @@ This is an explicitly authorized existing bug-fix PR. Real callers checked: refl
 
 - [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
 - [ ] For collaborators: Used a topic branch (not directly committed to main).
-- [x] Branch rebased onto `origin/integration` (no conflicts). (the body says the existing PR branch was rebased onto fork origin/integration)
+- [ ] Branch rebased onto `origin/integration` (no conflicts).
 - [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).
 
 ### Code Quality
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
index 7791b4be9..a0e1f526d 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
@@ -42,9 +42,9 @@ Not applicable: this PR does not change a skill, command or agent.
 
 ### Code Quality
 
-- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines in 2 files, one purpose per the body)
+- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)
 - [ ] Follows existing code conventions and patterns.
-- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated; the body adds no new test)
+- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated)
 - [ ] Lint/Format/Typecheck all pass. (ruff check and format check clean and make lint passes; typecheck not known)
 - [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
 - [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
index c62ea3d40..92612fdb4 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
@@ -43,9 +43,9 @@ Not applicable: this PR does not change a skill, command or agent.
 
 ### Code Quality
 
-- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines in 2 files, one purpose per the body)
+- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)
 - [ ] Follows existing code conventions and patterns.
-- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated; the body adds no new test)
+- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated)
 - [ ] Lint/Format/Typecheck all pass. (ruff check and format check clean and make lint passes; typecheck not known)
 - [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
 - [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
index 71255f6fb..cc95002c4 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
@@ -48,9 +48,9 @@ Not applicable: this PR does not change a skill, command or agent.
 
 ### Code Quality
 
-- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines in 2 files, one purpose per the body)
+- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)
 - [ ] Follows existing code conventions and patterns.
-- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated; the body adds no new test)
+- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated)
 - [ ] Lint/Format/Typecheck all pass. (ruff check and format check clean and make lint passes; typecheck not known)
 - [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
 - [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
index a781ae39b..6a5013bb6 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
@@ -62,9 +62,9 @@ Not applicable: this PR does not change a skill, command or agent.
 
 ### Code Quality
 
-- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines in 2 files, one purpose per the body)
+- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)
 - [ ] Follows existing code conventions and patterns.
-- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated; the body adds no new test)
+- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated)
 - [ ] Lint/Format/Typecheck all pass. (ruff check and format check clean and make lint passes; typecheck not known)
 - [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
 - [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
index cba598bef..02cab9bcd 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
@@ -48,7 +48,7 @@ S951 = dict(
         "Continues the existing 30-criterion scoring repair on current integration; the 2026-12-09 continuation closes the remaining original-candidate and readable-report agreement gaps.",
         "It does not claim a successful paid or live debate or an observed model-backed reflect recovery.",
     ],
-    look_first="Start with src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py, the largest source change (393 additions), then tests/adversarial/test_scoring_contract_376.py (773 additions).",
+    look_first="Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).",
     changes=[
         "src: five files of the sc-adversarial-protocol skill (SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py), 627 additions and 103 deletions",
         "tests: tests/adversarial/test_scoring_contract_376.py (773 additions) and tests/unit/test_cli_install.py (1 addition)",
@@ -82,7 +82,6 @@ S951 = dict(
         "Not known: whether the body was edited after the merge beyond the update time of 5 seconds after it.",
     ],
     ticks={
-        "K3": (True, "(the body says the existing PR branch was rebased onto fork origin/integration)"),
         "K5": (False, "(1504 lines of difference, above the guideline of about 200)"),
         "K7": (True, "(tests/adversarial/test_scoring_contract_376.py adds 773 lines)"),
         "K8": (False, "(lint and format checks passed in targeted form; typecheck not run)"),
@@ -135,8 +134,8 @@ S1408 = dict(
         "Not known: the commit list of the pull request was not fetched.",
     ],
     ticks={
-        "K5": (True, "(10 lines in 2 files, one purpose per the body)"),
-        "K7": (False, "(existing test expectations are updated; the body adds no new test)"),
+        "K5": (True, "(10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)"),
+        "K7": (False, "(existing test expectations are updated)"),
         "K8": (False, "(ruff check and format check clean and make lint passes; typecheck not known)"),
         "K10": (False, "Not known: the fact sheet names no LC- row."),
         "K11": (False, "Not known: the fact sheet records no read-only run against the real host."),
@@ -154,7 +153,7 @@ S1427 = dict(
         "Fixes issue 1423 (the first live rehearsal of /sc:release-testing, issue 1267): record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156,408 bytes passed as one command-line argument of 131,072 bytes.",
         "The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, say the stub seed proves only C1 and R1, and paginate the first probe.",
     ],
-    look_first="Start with src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh (18 additions, 6 deletions), then the three test files under tests/skills (594 additions); 53 of the 61 files are plan package files under .dev/tasks.",
+    look_first="Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.",
     changes=[
         "src: scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, 26 additions and 9 deletions",
         "docs: docs/testing/release/rehearsal.md and docs/testing/release/a6-baseline.md, 29 additions and 9 deletions",
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md:39 anchor="a checklist line is ticked only when the fact sheet supports it" chk=n,n,n,y family=unsupported-checklist-tick fix=either add a row for the rebase claim to pr-951-facts.md, citing ./artifacts/samples/pr-951-body.md:22, or untick the "Branch rebased onto" line in all four PR 951 renderings and change the count in row 1.4 of pr951-incumbent-vs-as-merged.md from 3 ticked to 2 covers="a checklist line is ticked only when the fact sheet supports it" first=A1 origin=new: All four PR 951 renderings tick the Branch rebased onto origin/integration line, and the bracketed reason says the body says. The fact sheet pr-951-facts.md has no rebase fact at all; the tick comes from the raw body (pr-951-body.md:22), not the fact sheet. That also makes README row 1.1 wrong for this line. The comparison row 1.4 count of 3 ticked boxes depends on this tick.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md:11 anchor="Each rendering uses only the facts in that sample's fact sheet." chk=n,n,n,y family=off-sheet-fact fix=add the per-file addition and deletion counts for validate_scoring.py and record.sh to their fact sheets, or drop those numbers from the Look at first text in variants A, B and C first=A1 origin=new: The Look at first lines of the PR 951 renderings say validate_scoring.py is the largest source change (393 additions), and the large renderings say record.sh has 18 additions and 6 deletions. Neither fact sheet has per-file counts for those files; they give only area totals. The numbers are correct against the fetch files, but they come from outside the fact sheet.
Saved-probe re-check hit locations (may be empty): probe unsupported-checklist-tick (probe-1-1.md): the ticked lines of the three incumbent renderings now hold only lines with a fact in the sheet of their sample; the pull request 951 renderings tick the tests line and the CI line.
probe off-sheet-fact (probe-1-1.md): the Look at first lines and the notes of the small sample use only numbers that the fact sheets hold.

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
