---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheResearchI-20261217-062949
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Reviewer-first PR template research (issue 961)

Source: ./source.md
Goal: A reviewer-ready research package under ./artifacts/ that compares the 72-line incumbent pull request template with at least three variants on the same three real PRs, keeps measurements apart from judgments, and ends in one exact recommended template diff plus a recommendation document that the coordinator can post for review.

## Constraints

- Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.

## Phase 1: Baseline the incumbent and the shipped conventions

## Task 1: Write the incumbent baseline

Create `./artifacts/baseline.md`. Record the repository commit (`git rev-parse HEAD`) and the line count of `.github/PULL_REQUEST_TEMPLATE.md` (72 expected; report the real count). Add a line-numbered map of its sections (Summary, Changes, Related Issues with the pre-filled `Closes #` at line 15, the "Skill, command or agent changes (not available yet)" section at lines 17-27, the four Checklist groups with the workflow, ledger, launch-context, real-host and second-person-review lines, Testing Methods, Screenshots, Notes) and count its checklist lines.

Describe how people and automation fill it, from the files, without a live PR creation: GitHub shows the template on new PRs and `docs/developer-guide/contributing-code.md` (section Pull Request Template, lines 219-221) calls its own example an illustration only; the PR-submit parser in `src/superclaude/pr_submit/fsm.py` (lines 82, 119, 173) stores and forwards a supplied `--body`, and `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (line 323) creates the PR with a plain `--body "..."` and has no template-loading step; `src/superclaude/commands/pr-submit.md` is the public contract. Read the closed issues 956 and 958 with `gh issue view <n> --repo IronbellyOrg/IronClaude --comments` and record what each closing says about a shipped fix, without treating closure as proof that code changed; state the boundary this research keeps with 956.

Add a table of what must survive any variant, each row with its source line: the base-branch phrase checked at `tests/core/test_default_branch_agreement.py:17-29`; the two checklist lines and their required words at `tests/core/test_pr_template_launch_contexts.py:13-31`; the heading regex at `.github/workflows/contract3-generator-constraint-lint.yml:38-47`; the unavailable contribution section; truthful `not run` and `not applicable` cases; and non-closing references. Run `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` once on the unmodified repository and record the result.

Acceptance criteria:
- `./artifacts/baseline.md` states the commit, the real line count of the template, the section map with line numbers and the checklist line count, each tagged `[SOURCE]` or `[MEASURED]`.
- The automated-authoring part cites `fsm.py` lines 82, 119 and 173 and `SKILL.md` line 323 after re-reading them, says plainly that no template-loading step was found, and names no live-creation experiment.
- The file records the closed state of issues 956 and 958 and what their closing says, and says that closure alone does not show an implemented formatter.
- The must-survive table has one row per requirement above, and the pytest result for the two test files on the incumbent is recorded as `[MEASURED]`, or the reason it could not run.

## Task 2: Write the shipped issue-template conventions note

Create `./artifacts/issue-template-conventions.md` from `src/superclaude/core/ISSUE-TIERS.md` (lines 7-30: factors and tier rule), `src/superclaude/core/ISSUE-FULL.md` (lines 6-9: N/A reasons, evidence tags, repository placeholders) and `docs/reference/complexity-framework.md` (lines 3-5 and 21-24: it now says one consumer reads it; other consumers and bands are proposals). Re-read each range before quoting it. For every convention (complexity and scope stated up front, explicit unknowns, evidence labels, N/A with a reason) say whether a PR template should adopt it, adapt it or leave it, and why. Mark what shipped separately from what was only proposed.

Acceptance criteria:
- `./artifacts/issue-template-conventions.md` lists each convention with its source file and line range, a decision (adopt, adapt or leave) tagged `[JUDGMENT]`, and a shipped-or-proposed label.
- The note states that no PR-size selector exists in the issue tiers or the complexity framework, so a size-aware variant needs its own rule.

## Phase 2: Compare maintained templates

## Task 3: Write the source comparison

Depends on: Task 1

Create `./artifacts/source-comparison.md`. Use web search first (Tavily, then extract the page of each likely source to read it) to find at least four maintained public pull request templates and GitHub's own documentation of template mechanics, and add this repository's own issue templates under `.github/ISSUE_TEMPLATE/` as the internal approved source. Do not take a source from memory: record for each one its link, the date it was read, evidence that it is maintained (last commit date of the template file), its length, the reviewer aids it uses (for example a scope or "what does this change" prompt, a verification or "how was this tested" prompt, a linked-issue convention, release-note or risk prompts), and which of those fit or do not fit this repository, citing the baseline in `./artifacts/baseline.md`. Close with a short list of reviewer aids worth testing in the variants and a list of conventions that do not fit (for example ones that need a process this repository does not have).

Acceptance criteria:
- `./artifacts/source-comparison.md` has at least four public sources with link, read date and maintenance evidence, plus the internal issue-template source, each row tagged `[SOURCE]`.
- A separate section lists the reviewer aids carried into the variants and the conventions rejected, each with a one-line reason tagged `[JUDGMENT]`.
- Anything that could not be read or confirmed is recorded as `[NOT KNOWN]` with the search or fetch that failed.

## Phase 3: Draft the variants

## Task 4: Draft the minimal-revision variant

Depends on: Task 3

Create `./artifacts/variants/variant-a-minimal.md`: the incumbent with the smallest set of wording changes that serve a reviewer, such as a scope sentence at the top, a Related Issues line that offers a non-closing reference next to the closing one so unfinished work is not closed, and a Testing Methods prompt that asks for what ran, what did not run and why. Start from a byte copy of `.github/PULL_REQUEST_TEMPLATE.md` and keep, exactly once and with their required words: the base-branch phrase "rebased onto" followed by the integration branch in backticks; the Launch contexts line (words: LC- row, `works`, `not run`, issue #N, `not applicable`, evidence); the real-host line (words: read-only, real host, output pasted, not applicable); the workflow, ledger and second-person-review lines. At the top of the file add a short note (outside the template text) listing every line changed and why, citing `./artifacts/issue-template-conventions.md` or `./artifacts/source-comparison.md` where a convention was borrowed.

Acceptance criteria:
- `./artifacts/variants/variant-a-minimal.md` exists, differs from the incumbent by a listed set of changed lines, and keeps every must-survive item from `./artifacts/baseline.md`.
- A grep of the variant shows the base-branch phrase once, and each of the two checklist lines once with all of its required words.
- The change note says which lines were added, removed or reworded, and each has a one-line reason.

## Task 5: Draft the size-aware variant

Depends on: Task 4

Create `./artifacts/variants/variant-b-size-aware.md`: a template that asks for less on a small change and more on a large one. State the size rule it uses (the incumbent already says a PR should stay near 200 lines of difference at line 40; use that figure or propose another, and label the rule a proposal, not a shipped selector). Give a short path for small changes (scope, verification, reference) and an expanded path for larger ones (change map by area, risk, rollout or rollback, verification matrix with what was not run), while keeping the same must-survive items as `./artifacts/variants/variant-a-minimal.md`: the base-branch phrase once, the Launch contexts line and the real-host line exactly once with their required words, the workflow and second-person-review lines, truthful `not run` and `not applicable` cases, and the non-closing reference option. State where the size rule is applied (the author chooses, with the line count to hand) and what happens when a PR sits near the line. Begin the file with a change note as in Task 4.

Acceptance criteria:
- `./artifacts/variants/variant-b-size-aware.md` states its size rule in one place, labels it a proposal, and names which sections apply to small and to large changes.
- The base-branch phrase appears once and each of the two checklist lines appears once with all required words (checked by grep, result recorded in the change note).
- A change note lists every difference from the incumbent with a reason, and says what a reviewer loses on the small path.

## Task 6: Draft the reviewer-first reordered variant

Depends on: Task 5

Create `./artifacts/variants/variant-c-reviewer-first.md`: a variant that puts what a reviewer asks first at the top (a "scope in one line" field, a table or list of changed areas with the files or directories touched, and a verification block with `ran`, `not run` and `not applicable` rows that each need evidence or a reason), moves the checklist and the not-available contribution section below that, and uses the evidence labels borrowed from the issue templates where `./artifacts/issue-template-conventions.md` recommends them. Keep the same must-survive items as the other variants (base-branch phrase once; Launch contexts and real-host lines once each with their required words; workflow and second-person-review lines; non-closing reference option; truthful unrun cases). Keep it distinct from the minimal variant: it may reorder and add fields but must not drop a checklist group. Begin the file with a change note as in Task 4, and state how an automated author would fill the top fields from facts it already has (branch, commit list, test results) without a template-loading step, as a description only, not a formatter.

Acceptance criteria:
- `./artifacts/variants/variant-c-reviewer-first.md` leads with the scope and verification fields and keeps every checklist group of the incumbent.
- The base-branch phrase appears once and each of the two checklist lines once with all required words, with the grep result recorded in the change note.
- The change note describes the automated-author use as a description and names issue 956 as the owner of any formatter change.

## Phase 4: Render on the same three real PRs and measure

## Task 7: Freeze the three samples and their fact sheets

Depends on: Task 6

Create `./artifacts/samples/` with one body file and one fact sheet per sample. Fetch with `gh pr view <n> --repo IronbellyOrg/IronClaude --json number,title,body,headRefOid,updatedAt,mergedAt,additions,deletions,changedFiles,closingIssuesReferences` and save the exact body, the fetch time, the head commit and the updated time. Samples: PR 951 (body `./artifacts/samples/pr-951-body.md`, fact sheet `./artifacts/samples/pr-951-facts.md`; say which body version was used, since the body can change without a commit); a small fix, PR 1175 unless it fails the stated rule below (`./artifacts/samples/small-body.md`, `./artifacts/samples/small-facts.md`); and a larger change chosen by a rule written in `./artifacts/samples/selection.md` before looking at candidates (for example a merged PR on the integration branch with at least 500 changed lines and at least five changed files, not authored for this research), with the candidates considered and why one was picked (`./artifacts/samples/large-body.md`, `./artifacts/samples/large-facts.md`). Each fact sheet lists the scope, the changed areas, the verification claims and which ones were marked not run, the linked issues and whether the work finished the issue (so a closing keyword is allowed only when it did). The fact sheet is the only source a rendering may draw from. Make no edit to any PR.

Acceptance criteria:
- All six sample files plus `./artifacts/samples/selection.md` exist; each body file is the exact fetched text with the head commit and fetch time recorded beside it.
- `./artifacts/samples/selection.md` states the large-change rule and the small-fix rule, and the large sample satisfies the rule or the file says it does not and why.
- Each fact sheet separates facts taken from the PR from anything unknown, tagged `[SOURCE]` or `[NOT KNOWN]`, and states whether the PR finished its issue.

## Task 8: Render the incumbent and the three variants on each sample

Depends on: Task 7

Create the twelve renderings in `./artifacts/renderings/`, named `<sample>-<variant>.md` with sample in `pr951`, `small`, `large` and variant in `incumbent`, `variant-a`, `variant-b`, `variant-c`. For each sample the incumbent rendering is the template at the baseline commit filled from the fact sheet; for PR 951 also keep its recorded body (`./artifacts/samples/pr-951-body.md`) beside it as the as-merged reference and say how the incumbent rendering differs from it. Each rendering uses only the facts in that sample's fact sheet. A fact the sheet does not have stays as `not run`, `not applicable` or `not known`, never an invented result; a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used; a checklist line is ticked only when the fact sheet supports it. For the size-aware variant, apply its size rule using the sample's real line count and say which path applied.

Acceptance criteria:
- Twelve files exist in `./artifacts/renderings/` with the names above, and each one begins with a one-line header naming the sample, the variant, and the template or variant version used.
- In every rendering, a grep for an inserted `Closes` keyword matches only for a sample whose fact sheet says the work finished the issue, and every `not run` or `not known` in a fact sheet appears in the rendering.
- The renderings of PR 951 state which fetched body version they were drawn from.

## Task 9: Measure and judge the renderings

Depends on: Task 8

Create `./artifacts/measurements.md`. First write the counting procedure and the measures, before counting: lookup steps (the number of section or heading jumps and scrolls a reader needs to answer, from the rendering alone, three questions: what is the scope, which areas changed, and what was verified and what was not run), author effort (the number of fields to fill, placeholder comment lines left or removed, and lines to delete as not applicable), and unnecessary text (words and lines in the rendering that carry no fact from the fact sheet, counted with `wc` on a stated rule). Record the commands and counts per sample and variant in one table of raw numbers tagged `[MEASURED]`. State plainly that the counts come from one counter following the written procedure, that no human reviewer was timed, and that a lookup step is a count, not seconds. Then, in a separate section, write judgments tagged `[JUDGMENT]`: where each variant helps or hurts a reviewer, what evidence or checklist truth each one might lose, and how each handles missing evidence and non-closing references.

Acceptance criteria:
- `./artifacts/measurements.md` has the procedure first, then one table with a row per sample and variant (twelve rows) holding the three counts, then a judgments section; no count appears in the judgments section and no judgment appears in the table.
- The file states the single-counter and no-human-timing limits and what would be needed to measure real reviewer time.
- Each count can be re-derived: the command or rule used is written next to the table.

## Phase 5: Recommend and prepare the review post

## Task 10: Produce the recommended diff and its check consequences

Depends on: Task 9

Choose one variant (or the minimal variant with named additions from another) using `./artifacts/measurements.md` and the judgments, and write the choice with its reason in `./artifacts/template-checks.md`. Produce the exact diff as `./artifacts/recommended-template.diff`: build the recommended text in a copy under the system temp directory (never in the repository) that holds only the template text (the variant's change note removed) and keeps the file mode and the trailing newline (M2), then create the diff with `git diff --no-index --no-prefix .github/PULL_REQUEST_TEMPLATE.md <copy>` and rewrite the two path lines so the diff applies to `.github/PULL_REQUEST_TEMPLATE.md`. Check it without applying it, from the repository root (not from inside the package folder, where git apply prints "Skipped patch" and still exits 0): run `git apply --check -p0 -v` on the diff (the --no-prefix diff has no a/ b/ prefix to strip, so the default level fails) (M2), named by the path of the package folder that holds this plan (resolve that folder by the plan's id at run time) followed by `artifacts/recommended-template.diff`, and record the output, which must contain the line "Checking patch .github/PULL_REQUEST_TEMPLATE.md" and no "Skipped patch" (M1). In `./artifacts/template-checks.md` show, for the recommended text, the result of the three existing consumers: run the same assertions as the base-branch test and the two checklist-line tests against the recommended copy (state that this is a re-statement of those assertions, taken from the test files at the lines named in `./artifacts/baseline.md`, because the tests read the repository file), and say whether the Generator-Constraint Considered workflow is affected. List every deliberate difference from the incumbent and from the issue templates, with its reason, and what a later rollout must also update if wording changed (a test, the contributing guide example, or the command contract).

Acceptance criteria:
- `./artifacts/recommended-template.diff` exists, the check above, run from the repository root on its package folder path, succeeds and its recorded output has the "Checking patch .github/PULL_REQUEST_TEMPLATE.md" line and no "Skipped patch" (M1), and the repository files are unchanged (`git status --short` shows no change outside `.dev/`).
- `./artifacts/template-checks.md` names the chosen variant with its reason, the result of the three consumer assertions on the recommended text, and the deliberate differences from the incumbent and from the issue templates.
- It lists the follow-on edits a rollout would need and states that none was made.

## Task 11: Assemble the recommendation for review

Depends on: Task 10

Covers: REQ-961001

Create `./artifacts/recommendation.md`, the one document the coordinator posts to issue 961 for review. In plain language, in this order: the baseline in a short summary pointing to `./artifacts/baseline.md`; the sources compared and what was borrowed or rejected (`./artifacts/source-comparison.md`); the variants; the rendered examples with links to the files in `./artifacts/renderings/`; the measurements table copied from `./artifacts/measurements.md`, kept apart from the judgments; the tradeoffs; the recommended exact diff, inlined from `./artifacts/recommended-template.diff`; how the recommendation lines up with, or deliberately differs from, the shipped issue templates; how automated PR creation would use it and where the formatter boundary lies (issue 956 owns any formatter or template-loading change, this research implements none, and the present creation path takes a plain supplied body); the open unknowns; and the questions the reviewer must decide, each with what each answer would do. State that no repository file, no old PR and no issue was changed, and that rollout waits for review.

Acceptance criteria:
- `./artifacts/recommendation.md` contains all the sections above in that order, and the diff inlined in it matches `./artifacts/recommended-template.diff` byte for byte.
- A reviewer can find the change scope and the validation of each variant within the document without opening another file, and the document keeps evidence tags and the `not run` or `not known` cases from the renderings.
- It names issue 958 only as related and not as acceptance, states the formatter boundary with issue 956, and records what was not checked (live PR creation, browser defaults, real reviewer timing).
- `git status --short` shows no change outside `.dev/`.
