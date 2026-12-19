# Shipped issue-template conventions and what a pull request template should do with them (issue 961, Task 2)

## 1 What shipped and what was only proposed

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The seven factors and the tier rule shipped in 6.4.0 as the core file `ISSUE-TIERS.md`, which installs to `~/.claude/` | [SOURCE] | `docs/reference/complexity-framework.md:5` |
| 1.2 | The issue templates `ISSUE-TIERS.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` shipped in 6.4.0 together with rule 10 of the distributed `CLAUDE.md` | [SOURCE] | `docs/reference/complexity-framework.md:353` |
| 1.3 | One consumer reads the framework today, the issue-template tier, and an agent scores each decision by hand | [SOURCE] | `docs/reference/complexity-framework.md:5` and `docs/reference/complexity-framework.md:373` |
| 1.4 | The area rule and the bands are still a proposal, and the evaluator that would apply them is a separate decision | [SOURCE] | `docs/reference/complexity-framework.md:5` |
| 1.5 | The right-hand column of the Consumers table is a proposal for each consumer's own issue and not a decision | [SOURCE] | `docs/reference/complexity-framework.md:345` |
| 1.6 | The cutoffs of the tier table are provisional and were fitted on 24 labelled issues | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:32` |

## 2 Convention C1: complexity and scope stated up front

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The tier of an issue follows how complex and how wide the work is, scored on seven factors from 0 to 3 | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:3` and `src/superclaude/core/ISSUE-TIERS.md:7-17` |
| 2.2 | Status is shipped for the scoring and the tier rule, and proposed for the area rule and the bands | [SOURCE] | rows 1.1 and 1.4 |
| 2.3 | Adapt: a pull request template should ask the author to state size and scope in plain words, such as the areas touched and the lines of difference, and not a seven-factor score, because a pull request author has no scored decisions to add up | [JUDGMENT] | rows 2.1 and 2.2 |

## 3 Convention C2: explicit unknowns

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The factor Unknowns measures the share of causes, answers or methods not yet verified, and a scorer notes any gap the text leaves | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:7` and `src/superclaude/core/ISSUE-TIERS.md:13` |
| 3.2 | A part that could not be found out is written as N/A, not known, and what was searched | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:6` |
| 3.3 | Status is shipped, because both files shipped in 6.4.0 | [SOURCE] | rows 1.1 and 1.2 |
| 3.4 | Adopt: a verification prompt should ask for what was not run and what is not known, because a reviewer cannot see an omission but can read a stated gap | [JUDGMENT] | rows 3.1 and 3.2 |

## 4 Convention C3: evidence labels

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The Full template tells the author to tag every claim VERIFIED, INFERRED or UNVERIFIED | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:7` |
| 4.2 | Status is shipped, because the Full template shipped in 6.4.0 | [SOURCE] | row 1.2 |
| 4.3 | Adapt: ask for the three labels only on testing and verification claims, because a label on every sentence of a pull request description costs the author more than the reviewer gains | [JUDGMENT] | row 4.1 |

## 5 Convention C4: N/A with a reason

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The Full template writes N/A and a reason for a part with nothing to say, and never deletes a part | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:6` |
| 5.2 | The incumbent template already uses a not applicable line with a reason after the colon | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:21` |
| 5.3 | The incumbent lines 45 and 46 offer not applicable as a result word and do not use the colon-and-reason form | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:45-46` |
| 5.4 | Status is shipped, because the Full template shipped in 6.4.0 | [SOURCE] | row 1.2 |
| 5.5 | Adopt: keep not applicable and ask for one line of reason after it, because a bare not applicable cannot be told apart from a skipped part | [JUDGMENT] | rows 5.1 and 5.3 |

## 6 Convention C5: a short path for small work

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | The tier table says that the lowest tier needs a sentence in the issue and the next tier one short block | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:27-28` |
| 6.2 | The tier follows how complex and how wide the work is and never how many decisions the issue holds | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:3` |
| 6.3 | Status is shipped, because the tier table shipped in 6.4.0 | [SOURCE] | row 1.1 |
| 6.4 | Adapt: a size-aware variant should give small changes a short path, with a rule written for pull requests, because the seven factors score issue decisions and not pull requests | [JUDGMENT] | rows 6.1 and 6.2 |

## 7 Convention C6: what the reader is asked to do comes first

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 7.1 | The Full template summary must say what the reader is asked to do, in bold | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:24` |
| 7.2 | The Full template tells the author to keep Done when inside the first 20,000 characters because the closeout step reads only that much | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:10` |
| 7.3 | Status is shipped, because the Full template shipped in 6.4.0 | [SOURCE] | row 1.2 |
| 7.4 | Adapt: put one line near the top that tells the reviewer what to look at first, and leave out the 20,000 character limit, because that limit belongs to the issue closeout step | [JUDGMENT] | rows 7.1 and 7.2 |

## 8 No pull request size selector exists

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 8.1 | A search of the three files for pull request size wording finds 0 hits in `ISSUE-TIERS.md`, 0 in `ISSUE-FULL.md` and 1 in `complexity-framework.md` | [MEASURED] | `grep -icE 'PR size\|PR-size\|lines of diff\|diff size\|lines changed\|pull request size\|size of the pull request\|lines of difference' <file>` for each of the three files, with each pipe escaped here only for the table cell |
| 8.2 | The one hit uses pull request size as outcome evidence when reference bands were written for labelled issues, and it is not a rule that picks a template or a path | [SOURCE] | `docs/reference/complexity-framework.md:220` |
| 8.3 | The factor Size is hours of active work and not lines of difference | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:11` |
| 8.4 | The factor Breadth counts areas of the repository, and tests, `.dev/` and root files never count | [SOURCE] | `src/superclaude/core/ISSUE-TIERS.md:12` |
| 8.5 | Nothing computes a score or a band for any consumer other than the issue-template tier | [SOURCE] | `docs/reference/complexity-framework.md:5` |
| 8.6 | The only size figure in the incumbent pull request template is the guideline of about 200 lines of difference at line 40 | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:40` |
| 8.7 | No pull request size selector exists in the issue tiers or the complexity framework, so a size-aware variant needs its own rule | [JUDGMENT] | rows 8.1 to 8.5 |
