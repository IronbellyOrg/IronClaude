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

- A result line carries no freeze hash. `results.freeze` ties the lines of `results.jsonl` that are not superseded
  to one freeze as a whole.
- Who may mark a line `superseded` is a rule for the coordinator that no code enforces.
- The pilot has not run. The limits of the seats and the chance figures are first values.
- The pilot runs both repeats of the two pilot cases (8 side runs), where the specification's run plan says 4.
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
  (the whole number 1 or 2), `state` (`valid` or `broken`) and `reason` (a text, may be empty). `superseded`, when
  present, is true or false. No line holds the random code of a run.
- Also on every line: `calls`, a list with one object per call (one start of a model) in call order, adviser a
  before adviser b. Each object has `role` (the seat), `requested` (the id asked for), `served` (the id that
  answered, or null when unknown), `tokens` (the whole numbers `input`, `cache_write`, `cache_read`, `output`, or
  absent when the call reported none), `partial` (true only when the tokens were summed from the replies because
  the call ended without a final record) and `seconds` (a number with at most three decimals). `served` is the list
  of the `served` texts of `calls` in the same order, nulls left out. `tokens` is the sum of the calls' tokens per
  kind. `seconds` is the sum of the calls' seconds, rounded to three decimals: time between calls is not counted
  and two advisers that ran at the same time both count in full, so it is not the wall time of the run, and an
  adviser b without a final record also counts its wait for adviser a.
- On a valid line also: `accepted` (true or false) and `added` (the whole numbers `total`, `code`, `tests` and
  `chars`). `reason` on a valid line is empty when the side built its final files, and otherwise exactly one of
  `rulings`, `dispute`, `advice-rejected`, `limit: <role> turns`, `limit: <role> time` or
  `limit: <role> time (tokens partial)`. Such a run is "not accepted": its `accepted` is false and its `added`
  numbers are all 0.
- On a side B line `rulings` holds `not_keep`, the number of accepted rulings whose word is not `keep`. Part 05 adds
  `came_back` (removed parts, ruled `remove` or `undo`, that the final files hold again), early exits included.
- On every valid line of either side `repair` is true exactly when a fixer call started; then `fixer` holds
  `rulings_block` (true or false), `findings` (the number of finding lines given) and `sha256` of the fixer's prompt.
  A broken line carries none of `repair`, `fixer` and `came_back`.
- A broken line has `state` `broken`, no `accepted` and no `added`. Its `reason` is `<cause>: <detail>` with the
  cause exactly one of `served-model`, `outside-read`, `service-error`, `no-tokens`. Its `tokens` object is present
  only when every call of the run reported tokens, and is otherwise left out (the scorer counts an absent kind as
  0). `calls`, `served` and `seconds` cover the calls made up to the break.
- Broken or not accepted. Broken, and only these four: another model served a call; a call read outside its
  folders; a service error; no token figures. Everything else that stops a side early is "not accepted": a helper
  answer refused twice, a valid adviser dispute, three failed adviser answers, a turn or time limit. A side is run
  again once after its first break. That one rerun is counted over the whole result file and not per start of the
  command. A second break leaves the pair out and pauses the command.
- `results.jsonl` holds lines of scored cases only. The pilot's lines go to a file of their own.
- A valid line is appended once, and only when its `accepted` value is known. A broken line is appended when the
  run breaks. A side that has a valid line is never run again.
- A side is judged and its valid line appended as soon as its pair is final: both sides have a valid result, or
  the other side broke twice. When the run ends for any reason, every finished side still held is judged and its
  line appended before `report` runs. Until then the runner holds the finished, unjudged run outside
  `results.jsonl` and does not run it again.

## Limits of the runner

What the runner does not claim:

- The model's shell runs as the same user with permission prompts off, so it can read files of this user outside
  its folders (a credential file, the settings file of the real home, another process's environment). Such a read
  makes the run broken when its path shows in a tool input, but a value read that way is not a known credential
  value and can remain in a saved transcript under `private/`, which is never committed.
- A forced kill of the runner (signal 9, power loss) leaves the raw files in the work folder until the next start
  of `run` removes them. A second Ctrl-C during the cleanup can cut it short, leaving a model process running or a
  cleaned transcript unsaved.
- A path that a model builds at run time inside a shell command (a variable, a command inside a command, a script
  the model writes and runs) is not seen by the outside-read check.
- A read through a link that was removed or repointed before the check is not seen either. That no other run's
  folder exists during a run hides other runs from such a path, not this checkout.
- A `grep` or `rg` call whose search text the check cannot tell from a path has that word tested like any other
  word, so a harmless call can count as an outside read.
- A child process that opened a process group of its own is not stopped.
- A file the executor delivers inside a folder of the fixed exclude list (`.replay`, `.venv`, `venv`,
  `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `node_modules`, `.tox`) is not counted.
- The freeze text of a pilot never changes. A person who repeats a pilot after a prompt change, or reruns a
  superseded pair, also removes the held records of those runs under `private/held/<kind>/`.
- The in-run review and the repair were tried with a stand-in for the models only; no real run of the executor or
  fixer seat was made in part 05. The reviewer's folder also holds the two earlier reviews under `.replay/`.
- The in-run reviewer gets the list of changed files and no diff.
- A required outcome that is missing does not bar a repair, unlike `retry.md` line 159.
- After a fixer limit `came_back` is counted in the folder the fixer left half done, while `final/` holds the files
  saved before the repair.
- No real run of the executor or fixer seat before a sandbox confines them or the owner says so in their own words.
  Both run a shell with permission prompts off and the service credentials in their environment, and the fixer's
  prompt holds the reviewer's findings word for word, which text in an old case could steer. Until then `run.py run`
  is refused; lifting it means a reviewed change of `UNCONFINED_SEATS_ALLOWED` in `run.py`.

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
  "seats": {
    "helper": "claude-fable-5-2",
    "adviser_a": "gpt-6.3-astra",
    "adviser_b": "claude-opus-5-5",
    "executor": "claude-sonnet-5-6",
    "fixer": "claude-sonnet-5-6",
    "reviewer": "gpt-6.1-terra",
    "judge": "qwen4-max"
  },
  "adviser_b_fallback": "muse-wonder-1.0",
  "limits": {
    "helper": {"turns": 30, "seconds": 900},
    "adviser_a": {"turns": 30, "seconds": 900},
    "adviser_b": {"turns": 30, "seconds": 900},
    "executor": {"turns": 100, "seconds": 3600},
    "fixer": {"turns": 100, "seconds": 3600},
    "reviewer": {"turns": 30, "seconds": 900},
    "judge": {"turns": 30, "seconds": 900}
  },
  "differences": [
    "A scripted program replays the step instead of a live session.",
    "Every seat uses one fixed model id instead of the session's models.",
    "There is no fourth and no fifth attempt.",
    "Adviser b is claude-opus-5-5, chosen by the owner; its trial call was served under that id, so the fallback is not used."
  ]
}
```

The limits of the fixer and reviewer seats are first values (those of the executor and of an adviser).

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
- `seats`: the model id of every seat (the job a model holds). The runner has no default for any seat. No id may
  contain `glm` or be `claude-opus-5-6`. The fixer shares the executor's id; the six other seats hold six different
  ids.
- `adviser_b_fallback`: the id that stands in for adviser b only when a person writes it into `seats.adviser_b`.
  No code uses it on its own.
- `limits`: the most turns and seconds one call of a seat may take. These are first values that nothing has
  measured; part 07 may change them from the pilot before the freeze.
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

## Seeds and the second repeat

The case draw uses the fixed seed `exp-subtract-first` (`run.prepare`). The order of the runs uses `run_order` with
the overall hash of the freeze and the repeat number (the pilot uses the fixed seed in place of the hash): it sets the
order of the cases and which side of each goes first. The second repeat of a case is a separate run of both sides
from the same snapshot. No model is given a seed: a model sees no difference between the two repeats. The repeat
number also says which two results form a pair.

## How added lines are counted

Added lines are the lines present in a side's final files and not in the start snapshot (`size.added_lines`), over
the files the side created or changed. Binary files count nothing. The paths of `sides.EXCLUDE` are not counted: the
cache and tool folders named under "Limits of the runner", compiled `.pyc` files, and the records a building run
writes about itself (`run.PAST`). `total` is the added lines of every counted file and is the number the pass rule
uses; `tests` is the part in a `tests` folder, and `code` the part in code files outside one.

## The freeze

- `run.py freeze` redraws the cases on a copy of `frozen/`, checks the plan's model and limit values and, for each
  planned case, its goal file, check list (`map.json`), saved archives and judge entry, and writes
  `frozen/manifest.json`: the sha256 of each input on its list and one hash over them, under `overall`. The built
  container, the `claude` program and other package code are not on the list. `run.py verify` names every difference.
- A scored `run`, `score` and `report` refuse while `verify` finds a difference. The pilot needs no manifest.
- A scored run that finds no result line that is not superseded writes the overall hash to `results.freeze`. Such
  lines are only run further, scored or reported under that hash. `results.md` prints the hash recorded before the
  run (or says that there is no result line yet) and the one computed when the report is written.
- A frozen item that changes after the first scored call means a new freeze and a full rerun of the scored runs.
- The freeze has not been made: no `frozen/manifest.json` exists yet.

## Stop rules

1. Fewer than 12 valid cases after the reserves: stop and report.
2. A pilot run cannot finish because of the runner: fix and repeat the pilot, at most twice, then stop and report.
3. No followed removal after the one helper prompt fix: stop and report.
4. The hidden judge still misses more than 2 of 28 grades after its one prompt fix: stop and report.
