# Complexity framework

One way to say how complex a piece of work is, for bugs, features, tasks, decisions and questions. It scores seven factors from 0 to 3, adds them up, and turns the sum into a band (Simple, Medium or Complex). Every part of the pipeline that needs "how big is this?" is meant to read that band and never score on its own.

**Status: one consumer reads it.** The seven factors and the tier rule shipped on `master` after the `v6.1.0` tag as the core file `ISSUE-TIERS.md` (installed to `~/.claude/`), and rule 10 of the distributed `CLAUDE.md` tells agents to read it before they file an issue (issue 921; see the [CHANGELOG](../../CHANGELOG.md) `[Unreleased]` section). Nothing computes a score or a band for any other consumer: the area rule and the bands below are still a proposal, and the evaluator that would apply them is a separate decision (see [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md)). The `v6.1.0` tag does not ship `ISSUE-TIERS.md`.

Origin: issue 923 (one reusable scoring framework and evaluator). Related issues read for this document, all with read-only `gh issue view`: 721, 898, 899, 930 and 921.

## What it is and what it replaces

Today complexity is decided in three unconnected places:

| Where | What it does today | What changes under this framework |
|---|---|---|
| The claim rubric, `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 66 to 72 | Rates an issue by hours: simple up to 4 hours in one area, medium over 4 and up to 16, complex over 16 hours, or more than one subsystem, or a security or data-migration change. "Subsystem" is not defined. | The hours become the factor Size, summed per piece. "Subsystem" gets a definition: the area rule below. Security and data loss become the factor Consequence. Issue 721 owns the change to the claim rubric; this document does not edit it. |
| The Complexity field, `src/superclaude/skills/sc-issue-protocol/refs/labels.md` lines 28 to 36 | Set from the depth chosen at create time: quick gives Simple, standard gives Medium, deep gives Complex. The issue text plays no part. | The field is set from the band, and the depth follows the band, not the other way round. |
| The tier choice of the new issue templates, issue 921 decision D2 | Decided and shipped. The owner asked that the tier follow complexity and scope, not a count of decisions, and that the factors be defined in issue 923. Rule 10 of the distributed `CLAUDE.md` now picks the tier by that rule. | The tier rule at the end of this document, keyed on factor scores; it is the table in `ISSUE-TIERS.md`. |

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

Meaning: how many areas the work changes, counted by the area rule below. For a bug, a feature or a task, an area counts when the work edits, adds, moves or deletes a file in it. For a decision or a question, an area counts when its files must be read or compared to reach the decision or the answer. An area that the text only mentions, or that a bug, feature or task only reads, does not count. Paths listed in the text are leads, not the count: write down the areas you counted and the step that puts the work in each. If the text names no path and you cannot tell which files change or are read, score the higher of the two nearest anchors. Files under `tests/` and `.dev/`, and files at the repository root, never count.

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

## Bands

The band is computed from the seven scores by `band` in `scripts/complexity_facts.py`. The cutoffs are on the sum (0 to 21):

| Band | Rule |
|---|---|
| Trivial | Sum 3 or less, and Consequence 0, and Authority 1 or less. A floor below Simple: no template and no plan are needed. In the GitHub Complexity field it is Simple. |
| Simple | Sum 6 or less (and not Trivial) |
| Medium | Sum 7 to 14 |
| Complex | Sum 15 or more |

Override: Consequence 3 makes a Simple result Medium (a change that can lose data, open a security hole, spend real money or cannot be undone is never Simple). Nothing else overrides the sum.

How the cutoffs were set, in this order:

1. Reference bands for the 36 labelled items were written first, from outcome evidence only (the pull request size and areas, comment and review counts and the closing text), and frozen: `artifacts/reference-bands.md`, with its sha256 in `artifacts/ledger.txt`. Every third item is a `holdout` item (12), the rest are `fit` items (24).
2. The main agent wrote `artifacts/issue-inputs.json` from the facts: number, title, kind, labels, body size, referenced issues, the areas the body names and the raw body. It holds no pull request block, no closing text, no state reason and no comment count.
3. A fresh subagent, given only that file and the factor definitions, scored the seven factors of every item (`artifacts/scores.md`, hash in the ledger). That file lists what the scorer read and names the fields it used for each row; none is a pull request field. Blindness is an instruction to the scorer, not something enforced: the scorer had shell tools and says in its file that it kept to the instruction. The body of an item can still tell how it ended (an issue may name its own fix). The visibility of the repository was not checked when those bodies were sent; a check on 2026-12-01 printed `visibility=PUBLIC` (see gate 4 of [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md)), which describes the state now and not the state at the time of the send.
4. The cutoffs were fitted on the 24 fit items only, by trying every pair of sum cutoffs and keeping the pair with the most items in their reference band. The best pair agreed on 12 of 24 fit items, and several Medium cutoffs (12, 14, 15, 19, 20) tied; 14 was chosen so that Complex starts at 15 of 21. The 12 holdout items were then checked and the cutoffs were not changed.
5. One thing went against the order above: while fitting, the listing of all 36 sums was printed once next to the reference bands, so the holdout reference bands were seen before the cutoffs were chosen. The choice itself came from the fit-only search.

The Trivial floor is the same condition as the tier None below, so Trivial and None are one rule. No labelled item has a sum under 4, so the floor is not tested by any example, and the Consequence override changes no labelled item. Both are reasoned, not validated.

Simple is rarely reached from the text, and the cutoffs wait for outcome-based labels. In the Labelled set table 4 of 36 items compute as Simple (545, 404, 610 and 60), none as Trivial, 26 as Medium and 6 as Complex. 9 items are labelled Simple, and 7 of them compute Medium (see "Reference band against computed band" in Agreement). In the re-score of the 12 holdout items by a scorer of another model family, no item came out Simple (its lowest sum was 9), and all 3 holdout items labelled Simple (324, 387 and 573) came out Medium, as they did for the first scorer. The two scorers, from different model families, gave the same band on 11 of the 12 holdout items, so the gap is between the labels and the bands computed from the text, and not scoring noise. Some Simple labels are defaults (the evidence "none reached" means no outcome criterion fired), and some Complex labels reflect how big the work turned out to be, which the text did not show when the issue was filed. The cutoffs are not changed here. They are refitted on the fit items, and checked on the holdout items as before, only when outcome-based labels exist: labels built from recorded outcome evidence by a rule agreed before scoring, not from one agent's reading. Until then a computed Medium is the usual result and says little. The evidence is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).

## Labelled set

36 closed issues of this repository, 8 bugs, 9 features, 6 tasks, 7 decisions and 6 questions, picked from the closed issues for the five kinds. The kind follows the rule of the plan (see `artifacts/facts-notes.md`). `outcome` is `done` or `answered-no` (a decision or question closed as not planned, where the closure is the answer). The `evidence` column names the criterion that fixed the reference band; the full evidence of each row is in `artifacts/reference-bands.md`. The scores are the scorer's, unchanged.

The Breadth column of the table below was scored under the earlier wording of Breadth ("touches or must look at", with the first scorer counting the areas the text names), before the wording of section 2 was adopted. It has not been re-scored. A re-score of the 36 Breadth values by a scorer who sees the new wording, with the sums, computed bands, agreement figures and cutoff fit that follow from them, waits for outcome-based labels (see "Bands"). The table and every figure derived from it are unchanged. The evidence of the re-scores that were run is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).

| item | kind | outcome | Size | Breadth | Unknowns | Consequence | Coupling | Authority | Options | sum | computed band | reference band | split | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 545 | bug | done | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 5 | Simple | Simple | fit | none reached |
| 404 | bug | done | 1 | 2 | 1 | 1 | 1 | 0 | 0 | 6 | Simple | Simple | fit | none reached |
| 387 | bug | done | 2 | 1 | 1 | 2 | 2 | 0 | 1 | 9 | Medium | Simple | holdout | none reached |
| 517 | bug | done | 2 | 1 | 1 | 2 | 1 | 0 | 2 | 9 | Medium | Complex | fit | 10+ comments |
| 780 | bug | done | 2 | 0 | 3 | 2 | 3 | 2 | 2 | 14 | Medium | Medium | fit | 6-9 comments |
| 607 | bug | done | 3 | 3 | 1 | 2 | 0 | 0 | 2 | 11 | Medium | Medium | holdout | 100-299 counted lines |
| 566 | bug | done | 2 | 1 | 1 | 2 | 2 | 0 | 1 | 9 | Medium | Complex | fit | 2+ pull requests |
| 456 | bug | done | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 7 | Medium | Medium | fit | 2-3 counted areas |
| 926 | feature | done | 2 | 3 | 2 | 2 | 1 | 1 | 1 | 12 | Medium | Complex | holdout | 4+ counted areas |
| 523 | feature | done | 2 | 2 | 1 | 2 | 3 | 2 | 1 | 13 | Medium | Simple | fit | none reached |
| 330 | feature | done | 2 | 2 | 3 | 2 | 0 | 0 | 1 | 10 | Medium | Medium | fit | 2-3 counted areas |
| 438 | feature | done | 2 | 2 | 2 | 2 | 2 | 0 | 2 | 12 | Medium | Complex | holdout | 4+ counted areas |
| 305 | feature | done | 3 | 2 | 3 | 2 | 0 | 0 | 3 | 13 | Medium | Complex | fit | file list cut, 100+ files, 5+ commits |
| 323 | feature | done | 3 | 3 | 3 | 2 | 0 | 2 | 3 | 16 | Complex | Complex | fit | 10+ comments |
| 375 | feature | done | 2 | 2 | 2 | 2 | 0 | 0 | 2 | 10 | Medium | Medium | holdout | file list cut, 100+ files |
| 891 | feature | done | 3 | 3 | 2 | 2 | 3 | 2 | 1 | 16 | Complex | Complex | fit | 2+ pull requests |
| 922 | task | done | 2 | 3 | 1 | 1 | 2 | 0 | 0 | 9 | Medium | Medium | fit | 2-3 counted areas |
| 610 | task | done | 0 | 2 | 0 | 0 | 1 | 0 | 1 | 4 | Simple | Medium | holdout | 2-3 counted areas |
| 703 | task | done | 2 | 3 | 1 | 1 | 3 | 1 | 1 | 12 | Medium | Medium | fit | 6-9 comments |
| 60 | task | done | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 5 | Simple | Complex | fit | 4+ counted areas |
| 324 | task | done | 2 | 3 | 2 | 2 | 0 | 2 | 3 | 14 | Medium | Simple | holdout | none reached |
| 239 | task | done | 2 | 3 | 2 | 2 | 0 | 1 | 1 | 11 | Medium | Simple | fit | none reached |
| 357 | feature | done | 2 | 2 | 1 | 2 | 0 | 0 | 2 | 9 | Medium | Complex | fit | 300+ counted lines |
| 290 | decision | done | 1 | 2 | 2 | 2 | 0 | 3 | 2 | 12 | Medium | Medium | holdout | 6-9 comments |
| 289 | decision | done | 1 | 2 | 2 | 2 | 0 | 3 | 2 | 12 | Medium | Medium | fit | 2-3 counted areas |
| 580 | decision | answered-no | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 11 | Medium | Medium | fit | answered-no count 4-8 |
| 551 | decision | answered-no | 2 | 2 | 2 | 2 | 1 | 3 | 3 | 15 | Complex | Complex | holdout | answered-no count 9+ |
| 723 | decision | answered-no | 1 | 2 | 2 | 2 | 2 | 3 | 2 | 14 | Medium | Medium | fit | answered-no count 4-8 |
| 826 | decision | done | 1 | 2 | 1 | 2 | 3 | 2 | 2 | 13 | Medium | Complex | fit | 2+ pull requests |
| 571 | decision | done | 2 | 3 | 2 | 3 | 3 | 3 | 3 | 19 | Complex | Complex | holdout | 10+ comments |
| 444 | question | answered-no | 2 | 2 | 3 | 1 | 2 | 0 | 1 | 11 | Medium | Simple | fit | answered-no count 3 or fewer |
| 463 | question | answered-no | 2 | 1 | 3 | 1 | 0 | 0 | 2 | 9 | Medium | Simple | fit | answered-no count 3 or fewer |
| 320 | question | answered-no | 3 | 3 | 3 | 1 | 2 | 0 | 1 | 13 | Medium | Medium | holdout | answered-no count 4-8 |
| 574 | question | done | 3 | 2 | 3 | 3 | 3 | 3 | 2 | 19 | Complex | Medium | fit | closing text of 3+ steps |
| 575 | question | done | 3 | 1 | 3 | 3 | 3 | 3 | 2 | 18 | Complex | Medium | fit | closing text of 3+ steps |
| 573 | question | answered-no | 2 | 3 | 2 | 1 | 2 | 1 | 1 | 12 | Medium | Simple | holdout | answered-no count 3 or fewer |

## Agreement

Agreement means the computed band equals the reference band. A computed Trivial counts as agreeing with a reference Simple and is shown separately. "Within one band" counts a miss by one step as close. "Closing pull request" means a pull request the issue lists as closing it (15 items); the work pull request rows count only the pull requests that did the work, so item 545, whose only closing pull request (640) is a release pull request and was skipped, is in the first pair of rows as "with" and in the second pair as "without".

| Group | Items | Agree | Within one band |
|---|---|---|---|
| all items | 36 | 18 | 35 |
| fit items | 24 | 12 | 23 |
| holdout items | 12 | 6 | 12 |
| with a closing pull request (listed by the issue) | 15 | 9 | 14 |
| without a closing pull request | 21 | 9 | 21 |
| with a work pull request (pr block of the facts) | 14 | 8 | 13 |
| without a work pull request | 22 | 10 | 22 |
| answered-no items | 7 | 4 | 7 |
| done items | 29 | 14 | 28 |
| items with an edited body | 8 | 4 | 8 |
| items with an unedited body | 28 | 14 | 27 |
| kind bug | 8 | 5 | 8 |
| kind feature | 9 | 4 | 9 |
| kind task | 6 | 2 | 5 |
| kind decision | 7 | 6 | 7 |
| kind question | 6 | 1 | 6 |

Computed Trivial rows: 0 (none; the lowest sum is 4).

Every disagreeing row (18 of 36), computed band against reference band:

| item | kind | split | sum | computed | reference |
|---|---|---|---|---|---|
| 387 | bug | holdout | 9 | Medium | Simple |
| 517 | bug | fit | 9 | Medium | Complex |
| 566 | bug | fit | 9 | Medium | Complex |
| 926 | feature | holdout | 12 | Medium | Complex |
| 523 | feature | fit | 13 | Medium | Simple |
| 438 | feature | holdout | 12 | Medium | Complex |
| 305 | feature | fit | 13 | Medium | Complex |
| 610 | task | holdout | 4 | Simple | Medium |
| 60 | task | fit | 5 | Simple | Complex |
| 324 | task | holdout | 14 | Medium | Simple |
| 239 | task | fit | 11 | Medium | Simple |
| 357 | feature | fit | 9 | Medium | Complex |
| 826 | decision | fit | 13 | Medium | Complex |
| 444 | question | fit | 11 | Medium | Simple |
| 463 | question | fit | 9 | Medium | Simple |
| 574 | question | fit | 19 | Complex | Medium |
| 575 | question | fit | 18 | Complex | Medium |
| 573 | question | holdout | 12 | Medium | Simple |

Reference band against computed band (counts):

| reference \ computed | Trivial | Simple | Medium | Complex |
|---|---|---|---|---|
| Simple | 0 | 2 | 7 | 0 |
| Medium | 0 | 1 | 12 | 2 |
| Complex | 0 | 1 | 7 | 4 |

What this says, plainly:

- The sum of the seven scores gets the exact band for 18 of 36 items (12 of 24 on the fit items, 6 of 12 on the holdout items) and is within one band for 35 of 36. That is better than nothing and far from reliable: a person should not treat a computed band as an answer, only as a first estimate to check.
- The labels are not ground truth. They are one agent's reading of how each issue turned out, they were written by the same agent that wrote the framework, and nobody else has checked them. The reference bands use comment counts and pull request counts that reward long discussions, and the scores use only the text of the issue; some disagreement is the labels' fault, not the framework's.
- The cutoffs are provisional. They are the best pair on 24 items and tied with four other pairs; a different sample would move them.
- Bodies may have been edited after filing. 8 of the 36 were (517, 780, 607, 523, 323, 571, 574, 575); the scorer saw the present-day body, which can already hold the outcome. Agreement for these items is reported on its own line in the table above.
- The referenced issues feed both sides: the reference-band writer listed them as part of the evidence (for the items without a pull request they are part of what the band rests on), and the scorer used them for Coupling. No band criterion counts them, but both sides saw them, so the bands and the scores are not fully independent.
- Every field is a present-day value read when this was built. None is reconstructed filing-time evidence.
- **The re-score was done.** 5 fit items were re-scored blind by a scorer of the same model family, and all 5 are within one band of the table. All 12 holdout items were re-scored by a scorer of another model family: all 12 are within one band of both the script band and the label, equal to the script band on 11 of 12, equal to the label on 7 of 12 (the table's own holdout agreement is 6 of 12), and equal on 58 of 84 factor values. Unknowns and Breadth are the factors that differ most between scorers. The labels are still one agent's reading. The evidence is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).

## Consumers

The rule for every consumer: **read the band and never score again.** That includes `/sc:implement`, which must not score or set complexity itself. One evaluator, one score, one band.

Five issues were read for this document (721, 898, 899, 930 and 921), with read-only `gh issue view`. This document changes no consumer. Each consumer decides in its own issue whether and how to use the band, so the right-hand column is a proposal for that issue and not a decision. The State column was re-checked against `master` commit `51f0c9a1` (after the `v6.1.0` tag); where it says UNVERIFIED, the issue's state on GitHub was not looked up again.

| Consumer | State at `master` 51f0c9a1 | What it reads today or wants to read | Band or score it would read |
|---|---|---|---|
| Issue 721, the claim estimate | Built another way. The `/sc:issue` skill file `refs/estimate.md` defines "subsystem" and the time basis itself and the claim's estimate comes from a reference table built with `superclaude estimate`; no file of the skill names this framework | Hours with no per-piece breakdown, the first guess anchoring the detail worker, an undefined "subsystem", and the 16-hour line that sets the launch level (the problems issue 721 reported) | Size summed per piece, Breadth by the area rule as the definition of "subsystem". The hours rule is not changed here; issue 721 owns it. |
| Issue 898, workflow passes its depth to reflect | UNVERIFIED | The depth of the workflow run: a quick workflow should request a quick review | Simple gives quick, Medium gives standard, Complex gives deep |
| Issue 899, reflect and the acceptance criteria of an issue | The criteria block shipped (CHANGELOG `[Unreleased]`, issue 899); the `/sc:issue` skill names no band | Its own effort and complexity line, which the claim rubric rates complex because the work spans more than one subsystem (the claim and reflect skills). Its research question, how reflect reads an issue's acceptance criteria, is separate, and the depth fix is left to 898. | No depth from the band: 899 leaves depth to 898. It reads Breadth, by the area rule, as the definition of "subsystem" for its own estimate. How reflect reads acceptance criteria does not depend on the score. |
| Issue 930, size trigger for `/sc:implement --commit-tasks` | `--commit-tasks` exists (opt-in, typed by the person) and the commit-step reference of the implement skill reads no band | One complexity signal, so that `/sc:implement` does not score | The band. Simple: no suggestion. Medium and Complex: suggest the flag. It stays a suggestion; the rule that only the person types the flag is not touched. The project Size field (XS to XL) is a possible input to the factor Size, not a second scorer. |
| Issue 921, issue templates | Shipped on `master` after `v6.1.0`: `ISSUE-TIERS.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md`, and rule 10 of the distributed `CLAUDE.md` | A tier for a new issue: None, Lite, Standard or Full | The factor scores through the tier rule below |
| The GitHub Complexity field | Set today at create time | The depth chosen at create time, in `refs/labels.md` lines 28 to 36 | Band to option name: Simple, Medium, Complex, matched without regard to case. A Trivial item (a floor below Simple, see Bands) is Simple in the field, because the field has no Trivial option. |

## Tier rule for issue 921 (shipped as `ISSUE-TIERS.md`)

Issue 921 decision D2 was answered by the owner on 2026-11-27: the tier follows complexity as well as scope and not a count of decisions, so ten very simple decisions need no template and one very complex decision needs Full. The rule below shipped as the core file `ISSUE-TIERS.md`, whose tier table has the same four rows, and rule 10 of the distributed `CLAUDE.md` tells agents to use it before they file an issue. The text here is the version with the worked checks.

Score each decision on its own with the seven factors. The tier of an issue is the highest tier any one of its decisions reaches. The number of decisions never raises the tier: ten decisions that each score None stay None. Read the rows from the top; the first row whose condition holds wins, and Full takes everything the rows above it leave.

| Tier | Factor scores of the highest-scoring decision | What it means |
|---|---|---|
| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | No template: a sentence in the issue is enough |
| Lite | Sum 6 or less, and Consequence 1 or less, and Authority 1 or less | One short block: the question, the pick, the reason |
| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
| Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | The decision needs its own card with options, evidence and a risk line |

Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Standard (sum 7, above the Lite cutoff of 6), and the feature and the decision are Standard (sum 12 each, Authority 2). The sum cutoffs are the Bands cutoffs: None is the Trivial band, Lite is Simple (sum 6 or less) and Standard is Medium (sum 7 to 14); the Bands section says how they were fitted and how weak the fit is, so they are provisional. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide. For the same reason as in [Bands](#bands) (Simple is rarely reached from the text until the cutoffs are refitted), Lite, the tier that follows the Simple band, is rarely reached too.

## What is wired in, and what is not

To repeat plainly: one consumer reads this framework today, the issue-template tier (`ISSUE-TIERS.md` and rule 10 of the distributed `CLAUDE.md`, issue 921). It is read by an agent that scores each decision by hand; no script or evaluator computes a band for it. The claim rubric (`refs/claim.md`) still carries the hours rule that the first table of this page describes, although the claim's lookup script replaces its Complexity line when it can (`refs/estimate.md`). No other consumer in the Consumers table reads a band. Wiring a consumer is a separate piece of work for that consumer's own issue, after the owner decides where the evaluator lives.
