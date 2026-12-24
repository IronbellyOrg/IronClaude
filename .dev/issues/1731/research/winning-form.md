# Request form for the duplicate check: the present form stays

## In plain words

Background: issue 1731 tried five other ways of asking Jev (TypeSafe's decision model, `jev-1.14.0`) which existing issues match a new one. None beat the present way.
What each answer does: No answer needed. The issue 1728 worker puts the present form back into the trial script (section "What the trial script must change") before the trial is switched on.
Risks: the script's 1,000,000 token limit per filing is close: today's list is estimated at about 911,000, and the script would refuse every filing at about 750 issues. All figures are tuning results on pairs already seen, not proof of accuracy on new filings.

## Result

No form advanced from the sample step, so nothing was sent on the full list. The present form `A` stays, at score limit 0.23.

Why: under the frozen rule a form with a longer list than the present form cannot win, and all five had longer lists on the sample (1,101, 1,394, 747, 1,515 and 771 issues, against 412).

## The form to use

This is the four-copy form measured by the study of issue 1104: the issue's line is repeated inside each of its four questions.

One request:

```json
{
  "model": "jev-1.14.0",
  "state": {"new_issue": "<the description without its heading line>"},
  "questions": {
    "i<number>_shared_work": {
      "type": "noul",
      "instructions": {"existing_issue": "<that issue's index line>", "question": "<question text>"},
      "criteria": {"true": "<true text>", "false": "<false text>"}
    }
  }
}
```

Each issue has four such entries, with the ids `i<number>_shared_work`, `i<number>_same_code`, `i<number>_needs_existing` and `i<number>_needed_by_existing`.

The texts, word for word:

| Name | Question | True means | False means |
|---|---|---|---|
| `shared_work` | Would finishing `existing_issue` also finish part of the work that `new_issue` asks for? | Some of what `new_issue` asks for would then already be done. | All of what `new_issue` asks for would still be left to do. |
| `same_code` | Would the work in `existing_issue` change a command, file or component that the work in `new_issue` also changes? | Both name, or clearly need to change, one particular command, file or component. | They change different things, or share only general words such as issue, agent, skill, test or docs. |
| `needs_existing` | Does the work in `new_issue` have to wait for the work in `existing_issue`? | `new_issue` uses something that `existing_issue` has still to build, fix or decide. | `new_issue` can be done today without anything from `existing_issue`. |
| `needed_by_existing` | Does the work in `existing_issue` have to wait for the work in `new_issue`? | `existing_issue` uses something that `new_issue` has still to build, fix or decide. | `existing_issue` can be done today without anything from `new_issue`. |

- **Entry rule:** each issue's line is `index_line(record)` from `fetch_candidates.py`, unchanged. A line that `kinds_found` flags as secret-like is left out.
- **Order:** ascending issue number.
- **Batch size:** 32 issues (128 questions) a request.
- **Limit:** an issue is on Jev's list when any of its four answers is 0.23 or more.

## What the trial script must change

`jev_trial.py` now sends each issue line once, in the request's state, and each question points to it. That is form `B`, which lost. It must send the four-copy form again:

1. In `build_requests`, make the state `{"new_issue": new_issue}` only, with no `existing_issues`.
2. In `_question`, put the issue's index line itself in `instructions.existing_issue`, not the pointer `existing_issues.i<number>`.
3. Keep `QUESTIONS`, `entry_text`, `BATCH = 32`, `LIMIT = 0.23` and the withheld rule as they are.
4. Update the test in `tests/skills/test_issue_jev_trial.py` that pins the request shape.

## Size of one filing against the script's limits

Worked out without any request, with the script's own estimate (request bytes divided by 3.5), on the study's saved list of today's issues (658).

| Limit in the script | Value | Four-copy form on 658 issues |
|---|---|---|
| `FILING_TOKENS` | 1,000,000 | about 875,000 (21 requests) |
| `REQUEST_TOKENS` | 60,000 | largest request about 47,200 |
| `QUESTION_TOKENS` | 28,000 | state plus the longest question about 800 |

The repository had 685 issues on 2026-12-24, which scales to about 911,000. The script refuses a filing (`over_token_limit`) above 1,000,000, which this form reaches at about 750 issues. Raising `FILING_TOKENS` to 2,000,000 covers about 1,500 issues. That is a change for the coordinator or owner to decide. The study's reported use was about 1,305 tokens an issue, so the estimate is close to real use. The one-copy form would be about 451,000.

## Figures of every form

A *check* is one new issue against one issue list. The 43 pairs make 31 checks. A *target* is the existing issue of a pair. A *saved match* is an issue the study's large model ruled Overlap or Duplicate. A *protected* issue is a target or saved match that the present form keeps.

### Sample step (1,973 sampled issues over 31 checks)

| Form | What it changes | Targets kept | Saved matches kept | List median | List total | Jev tokens | Screen seconds | Limit | Result |
|---|---|---|---|---|---|---|---|---|---|
| `A` present | nothing (saved results, not sent again) | 42/43 | 95/96 | 12 | 412 | 21,558,442 (full list) | 50.9 (full list) | 0.23 | pass |
| `B` one copy | each issue line sent once | 43/43 | 96/96 | 34 | 1,101 | 1,308,775 | 7.2 | 0.10 | pass |
| `C` three questions | `B` without `needs_existing` | 43/43 | 96/96 | 47 | 1,394 | 1,110,932 | 7.5 | 0.08 | pass |
| `D` shared work first | `B` in two passes; the other three questions only if the first answer is 0.05 or more | 43/43 | 96/96 | 23 | 747 | 1,578,896 | 13.6 | 0.13 | pass |
| `E` richer entry | `B` with the body's list items in the line | 43/43 | 96/96 | 51 | 1,515 | 1,378,381 | 8.0 | 0.08 | pass |
| `F` shorter wording | `B` with shorter texts | 43/43 | 96/96 | 23 | 771 | 1,219,990 | 6.9 | 0.19 | pass |

"Pass" means every check is complete and every protected issue reaches the form's limit. It does not mean the form can win.

### Full list

| Form | Targets kept | Saved matches kept | List median | List total | Jev tokens | Screen seconds | Limit | Result |
|---|---|---|---|---|---|---|---|---|
| `A` present (saved) | 42/43 | 95/96 | 82 | 2,531 | 21,558,442 | 50.9 | 0.23 | pass, stays |
| `B` to `F` | not sent | not sent | not sent | not sent | not sent | not sent | not set | no form advanced |

## Sizes written before each paid step

| Step | Forms | Checks | Requests | Estimated tokens | Decision it could change |
|---|---|---|---|---|---|
| Sample, first check | `B` to `F` | 1 | 12 | 214,133 | which forms are worth sampling, and whether one or two can fit on the full list |
| Sample, the rest | `B` to `F` | 30 | 396 | 6,709,460 | which one or two forms go to the full list |
| Full list | none | 0 | 0 | 0 | nothing sent |

Reported use of both sample sends together: 6,596,974 tokens. No send stopped.

## The one-check projection

Worked out afterwards from the saved record of the first check, with the frozen projection rule.

| Form | Tokens of that check | Projected sample step | Projected full list |
|---|---|---|---|
| `B` | 39,996 | 1,293,641 | 10,820,557 |
| `C` | 33,896 | 1,096,341 | 9,170,257 |
| `D` | 49,848 | 1,619,910 | 13,471,056 |
| `E` | 42,480 | 1,373,984 | 11,492,581 |
| `F` | 37,251 | 1,204,856 | 10,077,922 |

The plan asked for this projection to be recorded before the second send was asked for. That did not happen: the second send followed step 2 of `RUNBOOK.md`, and the projection was recorded after it. So it did not decide what was sampled. It could not have changed the choice: the highest projected sample was 1,619,910, against a limit of 5,000,000. After the whole sample the full-list projections were `B` 10,956,688, `C` 9,300,994, `D` 13,098,626, `E` 11,531,297 and `F` 10,214,053.

## The five steps of the issue

| Step | State | Limit that applied |
|---|---|---|
| 1. Define at most six forms and fix the winner rule before any paid call | done; frozen in `freeze.json` (sha256 `803bf16a790fb8060d73c3f6f8d8167f05e82342b32e8fe4267ce10edfb9e9d0`) before the first request | six forms |
| 2. Build small samples from saved rulings and add offline tests | done; per check every target and saved match plus 60 others; tests in `tests/skills/test_issue_jev_forms*.py` | no paid large-model call |
| 3. Record each paid step's size and purpose, run one case, project, then run the sample and full-list steps | sample step done, but the one-case projection was recorded only after the second send, not before it; full-list step not run, because no form advanced | 5,000,000 a form in the sample step, 40,000,000 in all |
| 4. Record the five measures and apply the fixed rule | done; winner `A` | the frozen rule |
| 5. Put the winning form or fallback into the trial script | changed by the coordinator: this issue only writes it here; the issue 1728 worker puts it in; not yet done | no file of issue 1728 changed here |

## The winner rule as frozen

The coordinator's words, 2026-12-24: "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."

Two rulings added before the freeze, the coordinator's words: "1) If the first form's projection does not fit the 40 million, it is skipped and the next form in the order that does fit goes. 2) The present form takes part in the 5 percent tie: a form whose total list is within 5 percent of the present form's wins only with fewer Jev tokens than it; otherwise the present form stays."

## A fault in that rule

The coordinator named it on 2026-12-24: the other forms had to take off the 0.08 margin, and the present form kept 0.23 without one. The rule therefore compared the five forms on harder terms than the present form. The protected set also favours the present form, because it holds only what that form keeps at 0.23.

## Same terms for all six (exploratory)

Made after the result was known, so it does not replace the frozen rule. It uses only saved scores on the sample. Script: `equal_terms.py` beside this file.

| Form | List with the 0.08 margin (limit) | List with no margin (limit) | List at 0.23 | Protected lost at 0.23 (of 111) |
|---|---|---|---|---|
| `A` | 510 (0.18) | 379 (0.26) | 412 | 0 |
| `B` | 1,101 (0.10) | 533 (0.18) | 404 | 3 |
| `C` | 1,394 (0.08) | 577 (0.16) | 397 | 2 |
| `D` | 747 (0.13) | 445 (0.21) | 402 | 2 |
| `E` | 1,515 (0.08) | 608 (0.16) | 429 | 2 |
| `F` | 771 (0.19) | 512 (0.27) | 613 | 0 |

The result holds: on the same terms the present form still lists the fewest.

## What this suggests, not what it shows

- **Repeating the issue line may help the weakest matches.** `A` and `B` ask the same words, and only `A` repeats the line in every question. `A` keeps all protected issues at 0.26, `B` only at 0.18. Over all 113 targets and saved matches `A` scored higher 61 times and `B` 44; over the other 1,860 sampled issues `B` scored higher 1,141 times and `A` 523. But among the 20 weakest matches each was higher 10 times, and `F`, with one copy and shorter texts, reaches 0.27. So the wording matters too.
- **`D` comes close for about 61 percent of the tokens, at a price.** At 0.23 it lists 402 against 412 and loses 2 of the 111 protected issues. At 0.22 it lists 427, about 4 percent longer, and loses 1. Its projected full list is 13,098,626 tokens against the present form's reported 21,558,442.

## How far to trust the figures

- These are tuning results on pairs already seen, never proof of accuracy on new filings.
- Each form was sent once. Between identical saved requests a score moved by up to 0.19, and a protected issue's by up to 0.08, so a narrow miss at a limit may be noise.
- The present form's figures come from the study's run; the other forms were measured later.

## Files

All under `.dev/issues/1731/research/`: `jevforms.py` (the forms), `jevscore.py` (rule and scorer), `jevrun.py` (runner), `RUNBOOK.md`, `freeze.json`, `sizes.jsonl`, `equal_terms.py`, this file. Raw replies and scores are in `data/`, which git ignores.
