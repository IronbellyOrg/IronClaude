# Analysis plan of the "remove first" experiment (issue 1670)

**This file is not frozen yet.** It is the first part of the analysis plan. Part 07 of the work completes it and
freezes it by hash before the first scored call. Until then its values may change; after the freeze they may not.

## In plain words

Background: the experiment replays the third attempt of past tasks twice. Side A is today's step. Side B adds a
"what can be removed" list. This file states the rule that turns the recorded results into PASS, FAIL or
incomplete, the values the scorer (`score.py`) reads, and how often that rule would pass a version that is truly
better and one that is truly equal.
What each answer does: No answer needed. The pass rule was decided by the owner (see "Change against the issue").
Risks: the chance figures rest on assumed values, because nothing has been measured before the pilot. Under those
values a truly better side B passes less than half the time, so a FAIL does not show that B is no better. The
stop test was checked by hand only (see "Limits").

## Words

- A pair is one case run once on each side. Each of the 12 scored cases is run twice, so 24 pairs are planned.
  Nobody may add pairs beyond the 24.
- A pair is both-accepted when the final result of side A and of side B were both accepted.
- A win is a both-accepted pair in which B added strictly fewer lines than A.
- The cut of a pair is (lines added by A minus lines added by B) divided by the lines added by A. A pair in which A
  added no line counts as 0.
- The tokens of a side in a pair are all tokens, of all four kinds, of every call of that side up to its final
  result. The hidden checks and the hidden judge are outside both sides.

## The pass rule

Counted over the complete pairs only: accepted(A) and accepted(B) are the numbers of pairs in which that side was
accepted, n is the number of both-accepted pairs, and w is the number of wins. All four lines must hold for a PASS.

1. Acceptance line: accepted(B) is at least accepted(A) minus 1.
2. Size line: n is at least 10, and w times 24 is at least 17 times n. With n of 24 that is 17 wins, with n of 10
   it is 8 wins, and with n of 9 or fewer the line cannot hold.
3. Line-cut line: the median cut over the n pairs is at least one fifth (20%).
4. Token line: the median of B's tokens over the n pairs is no higher than the median of A's.

A pair in which B is accepted and A is not is listed in its own row and is never a win. Every decision is made on
whole numbers and exact fractions. The median of an even number of values is the mean of the two middle values.

The stop. There is no early PASS. The run stops with FAIL when the size line can no longer hold, even if every
pair not yet run to the end went as well as it still can. The other three lines never stop the run, so a run can go
on although one of them can no longer hold. After a stop all four lines are still reported over the pairs that ran,
and the pairs not run are listed.

Left-out pairs. A run is broken only for a wrong served model, a read outside the allowed folders, a service error
or missing token figures. A broken run is run once more. A side that broke twice leaves its pair out of both sides
for good. With more than 3 left-out pairs no verdict is given.

The three possible last words of the result:

- PASS: all 24 planned pairs ran to the end or were left out, at most 3 were left out, and all four lines hold.
- FAIL: the same, and at least one line does not hold; or the stop was reached.
- incomplete: planned pairs have not run to the end and the stop is not reached, or more than 3 pairs are left
  out. An outage is never a FAIL.

## Change against the issue

The issue allows the plan to change its numbers before the freeze, never after. Two numbers changed:

- The issue's "17 of 24 pairs" becomes the same share of the both-accepted pairs, with at least 10 such pairs
  (the size line above). Size is compared only over pairs in which both sides were accepted.
- The issue's "B is accepted at least as often as A" becomes: B may be accepted in one pair fewer than A.

The owner decided both in chat to the coordinator on 2026-12-25 21:16 UTC. The owner's own words:
"1670 - your recommendation is approved. one fewer pairs". The recommendation they approve is recorded in
`.dev/issues/1670/worker-spec/decision-pass-rule.md`.

## Limits

- The scorer cannot see which freeze a result line belongs to. The `verify` step of part 07 must tie the lines of
  `results.jsonl` to one freeze, and must control who marks a line `superseded`.
- A left-out pair stays left out, whatever line is added later. The only way back is that the coordinator has that
  pair's lines marked `superseded` and the pair run again.
- The stop test (`reachable` in `score.py`) was checked by hand only: its formula was worked through by hand and is
  held by the example tests in `tests/test_score.py`. No program searched all possible runs for one where it stops
  too early or too late.

## Rule for replacements

When a case is replaced by a reserve, the `reserve` list of `frozen/cases.json` keeps naming every drawn reserve,
also a used one. One entry with `case`, `by` and `reason` is appended to `replaced` for each replacement, in the
order the replacements happen. A reserve found invalid before it stood in is still recorded as a link: one entry
puts it in the case's place and a second entry replaces it.

## Rules for part 04 (the runner)

- A result line has these fields under exactly these names. On every line: `case`, `side` (`A` or `B`), `repeat`
  (the whole number 1 or 2), `state` (`valid` or `broken`) and `reason` (a text, may be empty). On a valid line
  also: `accepted` (true or false), `added` (the whole numbers `total`, `code`, `tests`), `tokens` (the whole
  numbers `input`, `cache_write`, `cache_read`, `output`) and `seconds`. Read for the report only: `served`,
  `repair`, `rulings` (the whole numbers `not_keep` and `came_back`, on a side B line) and `added.chars`.
  `superseded`, when present, is true or false.
- `results.jsonl` holds lines of scored cases only. The pilot's lines go to a file of their own.
- A valid line is appended once, and only when its `accepted` value is known. A broken line is appended when the
  run breaks. A side that has a valid line is never run again.
- A side is judged and its valid line appended as soon as its pair is final: both sides have a valid result, or
  the other side broke twice. When the run ends for any reason, every finished side still held is judged and its
  line appended before `report` runs. Until then the runner holds the finished, unjudged run outside
  `results.jsonl` and does not run it again.

## Rerun rule

- Before the freeze, part 07 reruns the function `prepare` with `frozen` set to a copy of the `frozen/` folder and
  compares the `scored`, `pilot` and `reserve` lists with the frozen ones.
- The command `prepare` is never run over the frozen case file once `replaced` holds an entry.
- When the test of the `no_product_change` numbers fails after the freeze, the failure is reported with the two
  computed numbers. The frozen numbers are not edited.

## Values

The scorer reads these values from this block. It has no default for any of them.

```json
{
  "allowance": 1,
  "size_over": "both-accepted",
  "planned_pairs": 24,
  "scenarios": {
    "accept": 0.75,
    "better_cut": 0.30,
    "cut_spread": 0.35,
    "better_tokens": 0.95,
    "token_spread": 0.20,
    "link": 0.5
  },
  "no_product_change": {"scored": 1, "pilot": 1},
  "differences": [
    "A scripted program replays the step instead of a live session.",
    "Every seat uses one fixed model id instead of the session's models.",
    "There is no fourth and no fifth attempt.",
    "Adviser b substitution: not decided yet; part 07 writes the final entry before the freeze."
  ]
}
```

What the values mean:

- `allowance`: how many pairs B may be behind A on the acceptance line.
- `size_over`: the pairs over which size is compared.
- `scenarios`: the assumed values of the chance figures below. `accept` is the chance that a side's result is
  accepted. `better_cut` is the median share by which a truly better B adds fewer lines. `cut_spread` is how widely
  the size ratio scatters from pair to pair. `better_tokens` is the median ratio of B's tokens to A's for a truly
  better B. `token_spread` is how widely tokens scatter. `link` is the chance that the second pair of a case simply
  repeats the first.
- `no_product_change`: how many scored and pilot cases changed no file under `src/`, `scripts/` or `plugins/`,
  counted from the file lists the past tasks recorded. A test computes both numbers again.
- `differences`: the differences from today's live step, printed in the result.

## Chance figures

How often the whole pass rule gives PASS, from 200,000 simulated runs per figure with seed 1670 (the command
`chances` of `run.py` prints them):

| Side B is truly | The 24 pairs are independent | The two pairs of a case are linked |
|---|---|---|
| better | 40.4% | 32.3% |
| equal | 0.5% | 0.9% |

The scenario values behind these figures are assumed, not measured. Part 07 may replace them with figures from
the pilot before the freeze, and then writes the new chance figures here.

Limits of the figures: they hold only for the assumed values; left-out pairs and the stop are not simulated; the
two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases.

## What later parts add to this file

- the model ids of every seat, and the final entry on adviser b;
- the limits of a run (turns and time);
- the seeds, and what the second seed of a case means;
- how added lines are counted;
- the hash lines of the freeze.
