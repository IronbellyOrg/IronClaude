# Why past complexity ratings disagree with the finished work

## In plain words

Background: issues get a complexity rating (Simple, Medium or Complex) when they are filed and again when they are claimed. Many of those ratings disagree with the level judged afterwards from the finished work. This report says why, with counts (issue 1630).
What each answer does: No answer needed. The report feeds the design of the new rating method (issue 1633) and proposes no score.
Risks: the levels compared against are AI-assisted references under human oversight, not independent human ratings, and the case counts are small.

- **At filing**, 24 of 40 ratings are wrong, 22 of them too low. The rating was not a judgement of complexity: the create command copies it from the depth of its research pass, and the default depth gives Simple.
- **At claim**, 35 of 73 ratings are wrong, 27 of them too high. The claim rubric rates hours of work and number of areas, while the reference level rates how much care the change needed (26 cases). In 5 more the work delivered was not the work sized, and 4 are disputed between the judges.
- **Always answering Medium** beats both: 24 of 40 at filing and 47 of 73 at claim. It never finds a Simple or a Complex case, so it is a floor to beat and not a method.

## What was compared

- **Cases.** 118 development issues filed in October and November 2026. No issue filed in December and no case kept for the final test was read. The work on these issues runs into December: 24 of the 73 claim ratings were written from 1 to 4 December, and 29 of the 73 claim cases and 11 of the 40 filing cases have delivering pull request activity in December, up to 13 December. The reference levels and the scope check rest on that work.
- **Reference levels.** Two AI judges read the finished work, a third broke splits, and a level counts only with cited facts. These AI-assisted references under human oversight replace the "sealed answers" named in issue 1630. They are agreement between models, never a true level.
- **Not counted.** An issue with only a rating for a change shared with other issues, or with no clean delivered change, has no level of its own.
- **Filing rating.** The value of the GitHub Complexity field when it was added within 10 minutes of filing.
- **Claim rating.** The `Complexity:` line of the first claim comment that was never edited and was written before the first commit and pull request of the work.

The rules in force for these cases:

| Stage | Rule | Where |
|---|---|---|
| Filing | quick gives Simple, standard gives Medium, deep gives Complex; quick is the default depth | `refs/labels.md`, "Complexity field"; `commands/issue.md`, Options |
| Claim | Simple up to 4 hours in one area; Medium over 4 and up to 16 hours; Complex over 16 hours, more than one subsystem, or a security or data-migration change | `refs/claim.md`, "Effort and complexity rubric" |

`refs/` is under `src/superclaude/skills/sc-issue-protocol/` and `commands/` under `src/superclaude/`.

## Denominators

| Count | At filing | At claim |
|---|---|---|
| Assigned eligible | 118 | 118 |
| Verified | 102 | 102 |
| Unresolved or missing reference | 16 | 16 |
| Verified, no usable rating | 62 | 29 |
| Compared | 40 | 73 |
| Disagreeing | 24 | 35 |

| Disagreeing over | At filing | At claim |
|---|---|---|
| All assigned eligible | 24 of 118 | 35 of 118 |
| Verified | 24 of 102 | 35 of 102 |
| Compared | 24 of 40 | 35 of 73 |

Listed apart:

- **Unresolved or missing reference (16):** 12 have only a shared-change rating and 4 had no clean delivered change.
- **No usable filing rating (62):** no value was added within 10 minutes of filing.
- **No usable claim rating (29):** 26 have no claim comment, 2 have no dated work to compare with and 1 was written after work began.

## Classification

Each disagreement has one class. A case goes to "reference disputes" first, when the judges were split and one of them chose the rating's own value.

### At filing

| Class | Cases | Evidence |
|---|---|---|
| bad original ratings | 20 | The value is the depth word, not a judgement of the work. 17 have a saved filing record naming the depth, 1 has the saved field write and the issue template, 2 have the issue template only. All 40 values were added 2 to 27 seconds after filing. |
| reference disputes | 2 | The judges were split and one chose the filed value. Both values also match the depth rule. |
| no supported cause: unknown | 2 | Nothing saved names the depth: 1 has the saved field write only, 1 has no filing record. |

### At claim

| Class | Cases | Evidence |
|---|---|---|
| count versus judgment | 26 | Each value follows the hours-and-areas rubric of `refs/claim.md`; the reference level judges the care the change needed. |
| scope changes | 5 | The delivering pull requests show that the work sized was not the work done: parts left out in 4 cases rated too high, work added in 1 case rated too low. |
| reference disputes | 4 | The judges were split and one chose the claimed value. |

The 26 split by direction:

- **18 rated Complex, level Medium.** 13 had an estimate over 16 hours. 5 had 16 hours or less, so the area or security rule made them Complex.
- **1 rated Medium, level Simple.**
- **7 rated too low** (2 Medium for a Complex case, 5 Simple for a Medium case). Few hours and one area, but hard to get right.

The delivered scope was compared with the claim for all 35 cases: 27 matched, 4 were narrower, 3 were wider and 1 could not be told. A live check or an owner decision left open does not count as narrower. A case is classed as a scope change only when the change points the same way as the error. Two cases grew and were still rated too high.

## Two simple baselines

| Method, same cases | Filing: right of 40 | Too low | Too high | Claim: right of 73 | Too low | Too high |
|---|---|---|---|---|---|---|
| The rating as given | 16 | 22 | 2 | 38 | 8 | 27 |
| Always Medium | 24 | 12 | 4 | 47 | 18 | 8 |
| Areas named in the filing text | 13 | 8 | 19 | 21 | 32 | 20 |

`scripts/complexity_facts.py` computes no band from counted facts alone (its `band` function needs seven judged scores). The third row uses the one counted fact that maps onto the framework: the areas of the repository paths the original filing text names (up to one area Simple, two or three Medium, four or more Complex). It does worse than always Medium at both stages.

## What the filing text already showed

One AI reader per case read the original filing text of the 51 issues with a wrong rating at either stage. The reader knew the deciding fact of the finished work, so "stated" is the most a rater working from the text alone could have caught, not what one would catch.

| The deciding difficulty, or ease, was | Wrong at filing (24) | Wrong at claim (35) |
|---|---|---|
| Stated in the filing text | 9 | 8 |
| Only signalled: the area or mechanism is named, not how hard it is | 12 | 25 |
| Visible only once the work was done | 3 | 2 |

What this means for a new method:

- **Signs of a harder case.** In the 22 cases rated too low at filing, the most common were: existing behaviour or data had to be kept (11), rules about state or order (9), an outside tool's behaviour (7), and agreement across several files (7). One case can carry more than one sign.
- **Signs of an easier case were drowned out.** In 25 of the 27 cases rated too high at claim, the size of the text, the number of files or areas, or alarming wording pointed away from the right level.
- **Not knowable from the filing.** 3 filing and 2 claim cases had no usable sign; the difficulty came out only in planning, review, testing, a live probe or work added later. In the signalled cases the text named the area, but not how hard it would be.

## Contrary examples

- **Depth is not pure noise.** The filed value matched the level in 16 of 40 cases: 4 of 6 Complex (the deep value), 8 of 12 Medium (standard) and 4 of 22 Simple (quick). The error is mostly the quick depth.
- **The claim rubric is often right.** It matched 38 of 73: 15 of 39 rated Complex, 18 of 24 rated Medium and 5 of 10 rated Simple. Its weakest answer is Complex.
- **Disputed cases.** 6 disagreements across the two stages rest on a split between judges.

## Unknowns

- Whether a quick depth was typed by the person or taken as the default. The saved records name the depth, not who chose it.
- Whether the reference levels are right. No independent human rating exists.
- Whether the claim hour estimates matched the hours spent. The level does not measure hours, and this report did not compare them.
- Whether a changed scope also affected filing ratings. They were set from depth, so the check was made at claim only.
- How often scope changed in correctly rated cases. Only the 35 wrong claim cases were checked, so the 5 scope changes have nothing to compare against.
- Whether these counts hold outside October and November 2026. The rules above changed during and after this period.
- A rebased branch can carry commit dates later than the real start of work, so a claim written after work began could pass the date check.
