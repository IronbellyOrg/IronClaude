# Blind re-score of 5 labelled items (issue 923)

Date: 2026-12-01. Local only: nothing here was committed or pushed, and neither the framework document nor pull request 986 was changed. This is the check that `docs/reference/complexity-framework.md` ("Agreement", last bullet) asks Clay or a reviewer to do: re-score 5 items blind and see whether the scores and bands fall within one band of the table.

## How it was run

- **Items (picked by me, not at random):** 545 bug, 463 question, 703 task, 826 decision, 323 feature. They cover all five kinds and all three reference bands (Simple 545 and 463, Medium 703, Complex 826 and 323). I picked them knowing their labels, only to spread the bands. All five are `fit` items (the ones the cutoffs were fitted on); none is a `holdout` item.
- **Scorer:** one fresh general-purpose subagent. It was told to read exactly two files, `framework.md` and `items.json`, in `/tmp/impl923/blind/` (outside the repository), and to score the seven factors only, with no band. It returned 2 tool calls and reported "I kept to the rules" and that it read only those two files.
- **What it saw:** (1) lines 1 to 203 of the framework document (how to score, the seven factors with anchors, the invented illustrative cases, the area rule, the cost-of-waiting note). Everything from "Bands" on was removed, so it saw no cutoffs, no labelled-set table, no reference bands, no scores and no agreement figures. (2) For each item the same fields the first scorer had: number, title, type, labels, body size, referenced issues, areas named in the body, and the body. Hashes (sha256): `framework.md` fda51f68bf71fdb5e3206bd1d481bcffa9068147a36fd8634c65daf4693b236d, `items.json` 2e7a227046a441cd4b939b32d645095461ddd09b1a1c42d806a371b0594c97f4.
- **Bands:** computed afterwards by `band()` in `scripts/complexity_facts.py` (the same function that gave the table's computed bands), not by the scorer. The comparison script is `/tmp/impl923/blind/compare.py`; it also checks that the original scores reproduce the table's computed bands (they do for all five).

## Scores

Order of factors: Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options. "orig" is the first scorer's row in the framework table; "blind" is this re-score.

| item | kind | blind scores | sum | orig scores | sum | factors equal | factors within 1 |
|---|---|---|---|---|---|---|---|
| 323 | feature | 3 2 2 2 1 2 3 | 15 | 3 3 3 2 0 2 3 | 16 | 4 of 7 | 7 of 7 |
| 545 | bug | 1 1 0 0 1 0 0 | 3 | 1 3 0 0 1 0 0 | 5 | 6 of 7 | 6 of 7 |
| 826 | decision | 1 2 1 2 3 2 2 | 13 | 1 2 1 2 3 2 2 | 13 | 7 of 7 | 7 of 7 |
| 463 | question | 2 1 3 1 0 0 2 | 9 | 2 1 3 1 0 0 2 | 9 | 7 of 7 | 7 of 7 |
| 703 | task | 2 2 0 1 2 0 1 | 8 | 2 3 1 1 3 1 1 | 12 | 3 of 7 | 7 of 7 |
| all | | | | | | 27 of 35 | 34 of 35 |

Where the two scorers differ (8 factor values of 35):

- 323: Breadth 2 against 3, Unknowns 2 against 3, Coupling 1 against 0. The blind scorer noted that the item names no repository paths and no links; it scored Coupling 1 although no link is named (the "take the higher anchor when the text does not say" rule).
- 545: Breadth 1 against 3. This is the one difference of 2. The body names four areas (`cli`, `cli/recommend`, `docs`, `skills/sc-recommend`); the first scorer counted them, the blind scorer counted the one area where the edit happens (`cli/recommend`).
- 703: Breadth 2 against 3, Unknowns 0 against 1, Coupling 2 against 3, Authority 0 against 1. The blind scorer noted that the `docs` and `src` area hits look imperfect.
- 826 and 463: all seven factors identical to the first scorer's.

## Bands

Trivial is a floor below Simple; the framework counts a computed Trivial as agreeing with a reference Simple, and in the GitHub Complexity field it is Simple. Both readings are shown.

| item | kind | blind band | script band (orig scores) | reference band (label) | blind = script | blind = label |
|---|---|---|---|---|---|---|
| 323 | feature | Complex (15) | Complex (16) | Complex | yes | yes |
| 545 | bug | Trivial (3) | Simple (5) | Simple | no; yes if Trivial counts as Simple | no; yes if Trivial counts as Simple |
| 826 | decision | Medium (13) | Medium (13) | Complex | yes | no (one band low) |
| 463 | question | Medium (9) | Medium (9) | Simple | yes | no (one band high) |
| 703 | task | Medium (8) | Medium (12) | Medium | yes | yes |

## Agreement

| Comparison | Strict | With Trivial counted as Simple | Within one band |
|---|---|---|---|
| blind band against script band | 4 of 5 | 5 of 5 | 5 of 5 |
| blind band against label | 2 of 5 | 3 of 5 | 5 of 5 |
| script band against label (same 5 items) | 3 of 5 | 3 of 5 | 5 of 5 |

For reference, the table's whole set agrees 18 of 36 (50 percent) between script band and label; these 5 items agree 3 of 5 (60 percent), so they are not a harder or easier sample than the whole set by that measure, and 5 items cannot tell a 50 percent rate from a 60 percent one.

## What it means for the bands

1. **The check the document asked for is met.** All 5 blind bands are within one band of the table (both the script band and the label). The scores differ by at most 1 on 34 of 35 factor values and by 2 on one (545 Breadth).
2. **Scoring from the text is fairly repeatable on this sample.** The blind scorer reproduced the first scorer's band on 4 of 5 items strictly and 5 of 5 counting Trivial as Simple, and two of the five items (826, 463) came out identical on all seven factors. Caution: both scorers are the same kind of model reading the same prepared fields (including the areas-named and referenced-issues lists), so this shows consistency of one instrument, not independence.
3. **The weak point is the labels against the bands, not the scoring.** The two misses against the label are 826 (label Complex, both scorers Medium) and 463 (label Simple, both scorers Medium), and the scores were identical, so a re-score would not have fixed them. This matches the framework's own statement that the labels are one agent's reading of how an issue ended and are not ground truth. This re-score does not say whether the label or the band is closer to right on those two items.
4. **Two sums sit on a cutoff.** The blind sum of 323 is 15, exactly the Complex cutoff (one point lower would be Medium), and the blind sum of 545 is 3, exactly the Trivial limit. That is the same boundary sensitivity the document already states for the cutoffs. A one-point disagreement between scorers moves an item across a band there.
5. **Breadth is the least stable factor.** It differed on 3 of 5 items (323, 545, 703). On 545 the cause is a reading question the document does not settle: whether Breadth counts the areas the body names or only the area where the edit happens. The factor text says "touches or must look at" and the scorer input listed named areas, so both readings are defensible. This is a candidate for a wording fix in the framework, which I did not make.
6. **No change to the bands or cutoffs is indicated.** Five items from the fit set do not test the cutoffs, so this does not validate them either. The bands stay a first estimate, and the status line in the framework document ("a person should not treat a computed band as an answer") still stands.

## Not checked

- No `holdout` item was re-scored, so nothing here tests the cutoffs on data they were not fitted on.
- The items were chosen by me, not drawn at random, and with their labels in view.
- Blindness is an instruction: the scorer had file tools. It states that it read only the two files; I did not verify that from its tool log beyond its reported 2 tool calls.
- The scorer saw the stripped framework document, not the separate `factor-definitions.md` the first scorer used. The factor text is the same, but the intro and the cost-of-waiting note were part of this input.
- The item bodies are the present-day text, which can already hold the outcome (8 of the 36 bodies were edited after filing; of these 5, 323 is one of them).
- No second human or different-model scorer was used. A different scorer would be the stronger test of point 2.

## Suggested next steps (not done)

- Re-score the 12 `holdout` items, or 5 of them, with a scorer that is not the same model family, before anyone trusts the cutoffs.
- Decide whether Breadth counts named areas or edited areas; if a decision is made, change the wording in the framework and re-run the table (a change to the framework needs its own commit on the pull request, which this job did not do).
