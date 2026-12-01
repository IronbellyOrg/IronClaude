Review one task for spec compliance.

Task brief: ## Task 5: Write the framework document: factors, scale, area rule, consumers and the tier rule for 921

Depends on: Task 2

First read, with read-only `gh issue view <N> --repo IronbellyOrg/IronClaude --json title,body,state,comments`, issues 721, 898, 899, 930 and 921 and note what each reads from a complexity or depth signal. Then create `docs/reference/complexity-framework.md` with: what the framework is and what it replaces (the claim rubric hours rule at `refs/claim.md` lines 66 to 72, the Complexity field set from `--depth` at `refs/labels.md` lines 28 to 36, the open tier choice of issue 921); the seven factors with the meaning the source fixes for each, Size (hours of active work, summed per piece), Breadth (areas touched, counted by the area rule of the Constraints), Unknowns (share of causes, answers or methods not yet verified), Consequence (harm and reversibility, outward action, security, data loss, spend), Coupling (blocked-by, overlapping issues and PRs), Authority (who must decide) and Options (credible alternatives and how close they are), each with a 0 to 3 anchor and one worked line per kind (bug, feature, task, decision, question); the area rule as the definition of "subsystem" for issue 721; why cost of waiting is not a factor (urgency belongs to Priority), flagged for Clay to confirm; the consumer map (721, 898 and 899, 930, 921 and the GitHub Complexity field: what each reads and the band-to-value mapping, plus the rule that `/sc:implement` and every other consumer read the band and never score again); and the tier rule for issue 921 decision D2 (None, Lite, Standard, Full) written in terms of factor scores and marked as ready-to-post text that is not posted. State plainly that nothing here is wired into any consumer yet. The sections Bands and Labelled set are added by Task 6.

Acceptance criteria:
T5.AC1: The document names all seven factors, each with the meaning above, a 0 to 3 anchor for every score and a worked line for each of the five kinds.
T5.AC2: The consumer map has one row each for issues 721, 898, 899, 930, 921 and the Complexity field, a line naming which of those five issues were read, and states that no file of those consumers is changed.
T5.AC3: The 921 tier rule is a table keyed on factor scores and is labelled as not posted to GitHub.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 3fdd6ac88fa401420e930c2989d59ce14f26373e
Diff against the start snapshot: New file docs/reference/complexity-framework.md (full text):
# Complexity framework

One way to say how complex a piece of work is, for bugs, features, tasks, decisions and questions. It scores seven factors from 0 to 3, adds them up, and turns the sum into a band (Simple, Medium or Complex). Every part of the pipeline that needs "how big is this?" is meant to read that band and never score on its own.

**Status: a document only.** Nothing here is wired into any consumer yet. No skill, command, template, hook or script reads these scores, and no file of the consumers listed below is changed. The factors, the area rule and the tier rule are the proposal; the evaluator that applies them is a separate decision (see [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md)).

Origin: issue 923 (one reusable scoring framework and evaluator). Related issues read for this document, all with read-only `gh issue view`: 721, 898, 899, 930 and 921.

## What it is and what it replaces

Today complexity is decided in three unconnected places:

| Where | What it does today | What changes under this framework |
|---|---|---|
| The claim rubric, `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 66 to 72 | Rates an issue by hours: simple up to 4 hours in one area, medium over 4 and up to 16, complex over 16 hours, or more than one subsystem, or a security or data-migration change. "Subsystem" is not defined. | The hours become the factor Size, summed per piece. "Subsystem" gets a definition: the area rule below. Security and data loss become the factor Consequence. Issue 721 owns the change to the claim rubric; this document does not edit it. |
| The Complexity field, `src/superclaude/skills/sc-issue-protocol/refs/labels.md` lines 28 to 36 | Set from the depth chosen at create time: quick gives Simple, standard gives Medium, deep gives Complex. The issue text plays no part. | The field is set from the band, and the depth follows the band, not the other way round. |
| The tier choice of the new issue templates, issue 921 decision D2 | Open. The owner asked that the tier follow complexity and scope, not a count of decisions, and that the factors be defined in issue 923. | The tier rule at the end of this document, keyed on factor scores. |

## How to score

1. Score each of the seven factors from 0 to 3 using only what the issue or item says at the time of scoring. If the text does not say, score the higher of the two nearest anchors and note the gap.
2. Add the seven scores. The sum is 0 to 21.
3. The band comes from the sum (and from a few overrides) as set in the Bands section. Scores and band are written next to each other so a reader can check them.
4. For a decision or a question, score the work to reach the decision or the answer, not the work that may follow it.
5. Cost of waiting is not scored (see "Why cost of waiting is not a factor").

## The seven factors

Five illustrative cases are scored below, one for each kind. They are invented for this document: none is a real issue, and none is one of the closed issues used for the labelled examples.

| Kind | Case |
|---|---|
| Bug | The `--output` option of a report command writes to the wrong folder when the path contains a space. The cause is known: one unquoted variable in one script. A regression test is needed. |
| Feature | Add a `--json` output option to a command that prints a table today. It touches the command, the shared formatter, the docs and the tests. A flat layout and a nested layout are both plausible and the owner has not chosen. Another open pull request edits the formatter. |
| Task | Move five scripts from `scripts/old/` to `scripts/` and fix the references in those scripts. No design choice. |
| Decision | Choose how long to keep review artifacts: 30 days, 90 days or forever. It affects disk use in the review tool and the audit trail in the docs. The owner must pick. One open issue asks about the audit trail. |
| Question | Find out whether the hook that prints a warning about overlong commit messages also fires for commits made inside a subagent. Nobody has tried it. |

### 1. Size

Meaning (from the claim rubric and issue 721): hours of active work, summed per piece. List each piece with its hours, add them, then read the anchor. Active work excludes waiting for a person, holds and sleep.

| Score | Anchor |
|---|---|
| 0 | Up to 1 hour in total |
| 1 | Over 1 and up to 4 hours |
| 2 | Over 4 and up to 16 hours |
| 3 | Over 16 hours |

| Kind | Score | Why |
|---|---|---|
| Bug | 1 | Fix 0.5 hours plus test 1 hour: 1.5 hours |
| Feature | 2 | Command 3, formatter 2, docs 1, tests 2: 8 hours |
| Task | 1 | Move and fix references: 2 hours |
| Decision | 1 | 2 hours to gather how much disk the artifacts use and what the audit needs |
| Question | 1 | 2 hours to set up and run one trial |

### 2. Breadth

Meaning: how many areas the work touches or must look at, counted by the area rule below. Files under `tests/` and `.dev/`, and files at the repository root, never count.

| Score | Anchor |
|---|---|
| 0 | No counted area (only tests, notes or root files, or no file at all) |
| 1 | One area |
| 2 | Two or three areas |
| 3 | Four or more areas |

| Kind | Score | Why |
|---|---|---|
| Bug | 1 | One script in `scripts`; the test is in `tests` and does not count |
| Feature | 2 | `cli/report` and `docs` (two areas); the formatter in `cli` makes three |
| Task | 1 | All five scripts and their references are in `scripts` |
| Decision | 2 | `cli/review` (the tool) and `docs` (the audit text) |
| Question | 1 | The hook lives in `hooks` |

### 3. Unknowns

Meaning: the share of causes, answers or methods that are not yet verified. A cause that is claimed but not reproduced counts as unverified.

| Score | Anchor |
|---|---|
| 0 | Everything needed is verified |
| 1 | Less than a quarter is unverified |
| 2 | A quarter to three quarters is unverified |
| 3 | More than three quarters is unverified, or nobody knows how to find out |

| Kind | Score | Why |
|---|---|---|
| Bug | 0 | The cause is known and reproduced |
| Feature | 1 | Which layout users need is unverified; everything else is known |
| Task | 0 | Nothing is unknown |
| Decision | 1 | How large the artifacts get is measured; what the audit needs is not |
| Question | 3 | Nobody has tried it, so the answer itself is the unknown |

### 4. Consequence

Meaning: the harm if the work is wrong, and how hard it is to undo. It covers outward action (a push, a post, a release), security, data loss and spend.

| Score | Anchor |
|---|---|
| 0 | A mistake is undone by a revert and touches nobody else |
| 1 | A mistake costs rework for the doer or a reviewer |
| 2 | A mistake reaches other people, or is hard to undo, or is a small outward action or spend |
| 3 | A mistake loses data, opens a security hole, spends real money or cannot be undone |

| Kind | Score | Why |
|---|---|---|
| Bug | 0 | A revert undoes it; nobody else is affected |
| Feature | 1 | Nothing is released yet, so a wrong layout pick costs the doer a rework and nobody else |
| Task | 1 | A missed reference breaks a caller until someone finds it |
| Decision | 2 | A wrong pick reaches the people who audit the reviews: a too-short time loses artifacts, which can be rebuilt by running the reviews again |
| Question | 1 | A wrong "yes" means a message goes out without the warning and a reviewer asks for a rewrite |

### 5. Coupling

Meaning: how much else the work depends on or collides with: blocked-by links, overlapping issues and overlapping pull requests.

| Score | Anchor |
|---|---|
| 0 | Stands alone |
| 1 | One linked issue or pull request, no shared files |
| 2 | Two or three links, or a file shared with an open pull request |
| 3 | Four or more links, or blocked by unfinished work, or must be done in a fixed order with other work |

| Kind | Score | Why |
|---|---|---|
| Bug | 0 | Stands alone |
| Feature | 2 | An open pull request edits the same formatter file |
| Task | 0 | Stands alone |
| Decision | 1 | One open issue about the audit trail |
| Question | 0 | Stands alone |

### 6. Authority

Meaning: who must decide or approve beyond the normal review of a pull request.

| Score | Anchor |
|---|---|
| 0 | The doer decides; normal review only |
| 1 | One named person outside the normal review must approve (a code owner or the area's maintainer) |
| 2 | The owner must choose or approve |
| 3 | The owner and another person or an outside party must agree, or the decision changes a rule that binds others |

| Kind | Score | Why |
|---|---|---|
| Bug | 0 | The doer decides |
| Feature | 2 | The owner has to choose the layout |
| Task | 0 | The doer decides |
| Decision | 2 | The owner picks the retention time |
| Question | 0 | The doer runs the trial and reports |

### 7. Options

Meaning: how many credible alternatives exist and how close they are. For a question, the alternatives are the credible ways to find out.

| Score | Anchor |
|---|---|
| 0 | One credible way |
| 1 | Two ways and one is clearly better |
| 2 | Two or three ways that are close, so they must be compared |
| 3 | Four or more ways, or close ways whose costs cannot be compared without a trial |

| Kind | Score | Why |
|---|---|---|
| Bug | 0 | Quote the variable |
| Feature | 2 | Flat and nested layouts are close |
| Task | 0 | One way to move files |
| Decision | 2 | 30 and 90 days are close; forever is the third |
| Question | 1 | Read the hook code or run a trial; the trial is clearly better |

### The five cases added up

| Kind | Size | Breadth | Unknowns | Consequence | Coupling | Authority | Options | Sum |
|---|---|---|---|---|---|---|---|---|
| Bug | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| Feature | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 12 |
| Task | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 |
| Decision | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 11 |
| Question | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 7 |

## The area rule (what "subsystem" means)

Issue 721 reports that "more than one subsystem" in the claim rubric is undefined and fired on a single folder. This rule defines it, and it is also how Breadth counts. It looks only at product areas, and it is computed from file paths:

| Path | Area |
|---|---|
| `src/superclaude/skills/<name>/...` | `skills/<name>` |
| `src/superclaude/cli/<name>/...` | `cli/<name>` |
| any other file under `src/superclaude/` | the first folder under it (`agents`, `commands`, `core`, `hooks`, and the like); a file directly under `src/superclaude/` is `superclaude`; a top-level file of `skills` or `cli` is `skills` or `cli` |
| `docs/...` | `docs` |
| `scripts/...` | `scripts` |
| any other first folder (for example `.github/...`) | that folder |
| `tests/...` | `tests` |
| `.dev/...`, `plugins/...` and files at the repository root | `meta` |

`tests` and `meta` never count as an area. Two files in the same area count once. The rule is implemented by `area_of` and `areas_of` in `scripts/complexity_facts.py`, with a test for each row above except a top-level file of `skills` in `tests/complexity_facts/test_complexity_facts.py`.

Limits: a path named in an issue body is only a lead, so the script picks paths up with a simple pattern and can miss one or take a wrong one. Where a pull request lists more than 100 files, GitHub cuts the list, and the areas of the cut files are unknown.

## Why cost of waiting is not a factor

How long an issue may wait is urgency, not complexity. A tiny fix can be urgent and a large redesign can wait. Urgency belongs to Priority, which the issue templates already carry, and mixing it into the score would make a rush look like difficulty. **Clay to confirm:** this exclusion is the author's recommendation and has not been confirmed by the owner. If the owner wants it scored, it can be added as an eighth factor without changing the other seven.

<!-- complexity-framework: Bands and Labelled set are inserted here by the next step -->

## Consumers

The rule for every consumer: **read the band and never score again.** That includes `/sc:implement`, which must not score or set complexity itself. One evaluator, one score, one band.

All five issues below were read for this document (721, 898, 899, 930 and 921), with read-only `gh issue view`. No file of any consumer is changed by this document or by the change that adds it. Each consumer decides in its own issue whether and how to use the band, so the right-hand column is a proposal for that issue and not a decision.

| Consumer | State | What it reads today or wants to read | Band or score it would read |
|---|---|---|---|
| Issue 721, the claim estimate | Open | Hours with no per-piece breakdown, the first guess anchoring the detail worker, an undefined "subsystem", and the 16-hour line that sets the launch level | Size summed per piece, Breadth by the area rule as the definition of "subsystem". The hours rule is not changed here; issue 721 owns it. |
| Issue 898, workflow passes its depth to reflect | Open | The depth of the workflow run: a quick workflow should request a quick review | Simple gives quick, Medium gives standard, Complex gives deep |
| Issue 899, reflect and the acceptance criteria of an issue | Open | Its own effort and complexity line, which the claim rubric rates complex because the work spans more than one subsystem (the claim and reflect skills). Its research question, how reflect reads an issue's acceptance criteria, is separate, and the depth fix is left to 898. | No depth from the band: 899 leaves depth to 898. It reads Breadth, by the area rule, as the definition of "subsystem" for its own estimate. How reflect reads acceptance criteria does not depend on the score. |
| Issue 930, size trigger for `/sc:implement --commit-tasks` | Open, blocked by 923 | One complexity signal, so that `/sc:implement` does not score | The band. Simple: no suggestion. Medium and Complex: suggest the flag. It stays a suggestion; the rule that only the person types the flag is not touched. The project Size field (XS to XL) is a possible input to the factor Size, not a second scorer. |
| Issue 921, issue templates | Open | A tier for a new issue: None, Lite, Standard or Full | The factor scores through the tier rule below |
| The GitHub Complexity field | Set today at create time | The depth chosen at create time, in `refs/labels.md` lines 28 to 36 | Band to option name: Simple, Medium, Complex, matched without regard to case. A Trivial item (a floor below Simple, see Bands) is Simple in the field, because the field has no Trivial option. |

## Tier rule for issue 921 (ready to post, NOT posted)

**This text is not posted to GitHub.** Issue 921 decision D2 was answered by the owner on 2026-11-27: the tier follows complexity as well as scope and not a count of decisions, so ten very simple decisions need no template and one very complex decision needs Full. The text below is written so it can be pasted as a comment on issue 921 or 923 if the owner agrees. Until then an agent asks the owner which tier to use, as the owner said.

Score each decision on its own with the seven factors. The tier of an issue is the highest tier any one of its decisions reaches. The number of decisions never raises the tier: ten decisions that each score None stay None. Read the rows from the top; the first row whose condition holds wins, and Full takes everything the rows above it leave.

| Tier | Factor scores of the highest-scoring decision | What it means |
|---|---|---|
| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | No template: a sentence in the issue is enough |
| Lite | Sum 8 or less, and Consequence 1 or less, and Authority 1 or less | One short block: the question, the pick, the reason |
| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
| Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | The decision needs its own card with options, evidence and a risk line |

Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Lite (sum 7, Consequence 1, Authority 0), and the feature and the decision are Standard (sums 12 and 11, Authority 2). The sums are provisional: the final cutoffs are the ones fitted on the labelled examples in the Bands section, and the sums above are changed to match them when that section is added. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide.

## Nothing is wired in yet

To repeat plainly: no consumer reads this framework today. The claim rubric, the Complexity field logic, the issue templates and the files of issues 721, 898, 899, 930 and 921 are unchanged. Wiring a consumer is a separate piece of work for that consumer's own issue, after the owner decides where the evaluator lives.

Context for the reviewer: the five issues named by the task were read with read-only gh issue view (721, 898, 899, 930, 921); you may re-read them with 'gh issue view N --repo IronbellyOrg/IronClaude --json title,body,comments'. The sections Bands and Labelled set are added by Task 6 (the HTML comment marks the place) and are not part of this review.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/complexity-framework.md b/docs/reference/complexity-framework.md
index 56a46a427..7459e6729 100644
--- a/docs/reference/complexity-framework.md
+++ b/docs/reference/complexity-framework.md
@@ -34,7 +34,7 @@ Five illustrative cases are scored below, one for each kind. They are invented f
 | Feature | Add a `--json` output option to a command that prints a table today. It touches the command, the shared formatter, the docs and the tests. A flat layout and a nested layout are both plausible and the owner has not chosen. Another open pull request edits the formatter. |
 | Task | Move five scripts from `scripts/old/` to `scripts/` and fix the references in those scripts. No design choice. |
 | Decision | Choose how long to keep review artifacts: 30 days, 90 days or forever. It affects disk use in the review tool and the audit trail in the docs. The owner must pick. One open issue asks about the audit trail. |
-| Question | Find out whether the hook that blocks unsafe shell commands also fires for commands typed inside a subagent. Nobody has tried it. |
+| Question | Find out whether the hook that prints a warning about overlong commit messages also fires for commits made inside a subagent. Nobody has tried it. |
 
 ### 1. Size
 
@@ -107,10 +107,10 @@ Meaning: the harm if the work is wrong, and how hard it is to undo. It covers ou
 | Kind | Score | Why |
 |---|---|---|
 | Bug | 0 | A revert undoes it; nobody else is affected |
-| Feature | 1 | Once users script against the output, the layout is hard to change, so a wrong pick costs rework |
+| Feature | 1 | Nothing is released yet, so a wrong layout pick costs the doer a rework and nobody else |
 | Task | 1 | A missed reference breaks a caller until someone finds it |
-| Decision | 2 | Deleting artifacts after 30 days cannot be undone and shortens the audit trail |
-| Question | 2 | A wrong "yes" leaves an unsafe command unblocked |
+| Decision | 2 | A wrong pick reaches the people who audit the reviews: a too-short time loses artifacts, which can be rebuilt by running the reviews again |
+| Question | 1 | A wrong "yes" means a message goes out without the warning and a reviewer asks for a rewrite |
 
 ### 5. Coupling
 
@@ -177,7 +177,7 @@ Meaning: how many credible alternatives exist and how close they are. For a ques
 | Feature | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 12 |
 | Task | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 |
 | Decision | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 11 |
-| Question | 1 | 1 | 3 | 2 | 0 | 0 | 1 | 8 |
+| Question | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 7 |
 
 ## The area rule (what "subsystem" means)
 
@@ -194,7 +194,7 @@ Issue 721 reports that "more than one subsystem" in the claim rubric is undefine
 | `tests/...` | `tests` |
 | `.dev/...`, `plugins/...` and files at the repository root | `meta` |
 
-`tests` and `meta` never count as an area. Two files in the same area count once. The rule is implemented by `area_of` and `areas_of` in `scripts/complexity_facts.py`, with a test for each row above in `tests/complexity_facts/test_complexity_facts.py`.
+`tests` and `meta` never count as an area. Two files in the same area count once. The rule is implemented by `area_of` and `areas_of` in `scripts/complexity_facts.py`, with a test for each row above except a top-level file of `skills` in `tests/complexity_facts/test_complexity_facts.py`.
 
 Limits: a path named in an issue body is only a lead, so the script picks paths up with a simple pattern and can miss one or take a wrong one. Where a pull request lists more than 100 files, GitHub cuts the list, and the areas of the cut files are unknown.
 
@@ -214,7 +214,7 @@ All five issues below were read for this document (721, 898, 899, 930 and 921),
 |---|---|---|---|
 | Issue 721, the claim estimate | Open | Hours with no per-piece breakdown, the first guess anchoring the detail worker, an undefined "subsystem", and the 16-hour line that sets the launch level | Size summed per piece, Breadth by the area rule as the definition of "subsystem". The hours rule is not changed here; issue 721 owns it. |
 | Issue 898, workflow passes its depth to reflect | Open | The depth of the workflow run: a quick workflow should request a quick review | Simple gives quick, Medium gives standard, Complex gives deep |
-| Issue 899, reflect and the acceptance criteria of an issue | Open | The depth a plan made from an issue asks for, so that a simple issue does not fall into the slow review | The same depth mapping as 898. How reflect reads acceptance criteria is separate and does not depend on the score. |
+| Issue 899, reflect and the acceptance criteria of an issue | Open | Its own effort and complexity line, which the claim rubric rates complex because the work spans more than one subsystem (the claim and reflect skills). Its research question, how reflect reads an issue's acceptance criteria, is separate, and the depth fix is left to 898. | No depth from the band: 899 leaves depth to 898. It reads Breadth, by the area rule, as the definition of "subsystem" for its own estimate. How reflect reads acceptance criteria does not depend on the score. |
 | Issue 930, size trigger for `/sc:implement --commit-tasks` | Open, blocked by 923 | One complexity signal, so that `/sc:implement` does not score | The band. Simple: no suggestion. Medium and Complex: suggest the flag. It stays a suggestion; the rule that only the person types the flag is not touched. The project Size field (XS to XL) is a possible input to the factor Size, not a second scorer. |
 | Issue 921, issue templates | Open | A tier for a new issue: None, Lite, Standard or Full | The factor scores through the tier rule below |
 | The GitHub Complexity field | Set today at create time | The depth chosen at create time, in `refs/labels.md` lines 28 to 36 | Band to option name: Simple, Medium, Complex, matched without regard to case. A Trivial item (a floor below Simple, see Bands) is Simple in the field, because the field has no Trivial option. |
@@ -232,7 +232,7 @@ Score each decision on its own with the seven factors. The tier of an issue is t
 | Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
 | Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | The decision needs its own card with options, evidence and a risk line |
 
-Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Standard (sum 8 but Consequence 2), and the feature and the decision are Standard (sums 12 and 11, Authority 2). The sums are provisional: the final cutoffs are the ones fitted on the labelled examples in the Bands section, and the sums above are changed to match them when that section is added. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide.
+Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Lite (sum 7, Consequence 1, Authority 0), and the feature and the decision are Standard (sums 12 and 11, Authority 2). The sums are provisional: the final cutoffs are the ones fitted on the labelled examples in the Bands section, and the sums above are changed to match them when that section is added. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide.
 
 ## Nothing is wired in yet
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/complexity-framework.md:112 anchor="A mistake loses data, opens a security hole, spends real money or cannot be undone" chk=n,y,n,n family=anchor-score-mismatch first=A1 origin=new: the Decision worked line says "cannot be undone" but scores Consequence 2; the anchor for 3 says cannot be undone.
F1.2 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/complexity-framework.md:113 anchor="opens a security hole" chk=n,y,n,n family=anchor-score-mismatch first=A1 origin=new: the Question worked line says a wrong yes leaves an unsafe command unblocked (a security hole) but scores Consequence 2.
F2.1 sev=blocking trigger=B2 ac=T5.AC2 at=docs/reference/complexity-framework.md:217 anchor="issue 899 body line 62: The depth propagation fix stays in #898" chk=n,y,n,n family=consumer-misdescribed first=A1 origin=new: the 899 row says it reads the depth a plan asks for and maps the band to depth like 898; 899 excludes depth propagation (898 owns it) and reads the claim rubric (complex through more than one subsystem).
Saved-probe re-check hit locations (may be empty): worked lines of Consequence (Feature, Decision, Question) and the five-cases table and tier check
row of issue 899 in the consumer map
area-rule paragraph claim about tests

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
