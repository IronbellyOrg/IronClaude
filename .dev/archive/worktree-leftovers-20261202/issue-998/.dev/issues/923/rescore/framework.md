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
| Feature | 1 | One of five open points, which layout users need, is unverified; the other four are known |
| Task | 0 | Nothing is unknown |
| Decision | 2 | One of two points is unverified: disk use of the artifacts is measured, what the audit needs is not |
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
| Decision | 1 | 2 | 2 | 2 | 1 | 2 | 2 | 12 |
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
