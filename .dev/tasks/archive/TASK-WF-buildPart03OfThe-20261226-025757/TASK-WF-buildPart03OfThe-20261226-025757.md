---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildPart03OfThe-20261226-025757
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Pass rule and scorer for the "remove first" experiment: result lines in, PASS or FAIL out (issue 1670, part 03)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-subtract-first/` holds a tested `score.py` that turns recorded result lines into the four pass lines and one word (PASS, FAIL or incomplete), says when PASS can no longer be reached, estimates by simulation how often the rule passes a better and an equal version, and writes the report; `run.py` has the commands `score`, `report` and `chances`; and a first `PLAN.md` holds the pass rule, its values and the chance figures.

## Constraints

- The rules come from `.dev/issues/1670/sub-issues/03-pass-rule-and-scorer.md` (the part file), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: section 8 "Measures and pass rule", section 10 paragraph "Broken runs" and paragraph "What the result may claim", requirements FR-15, FR-16, FR-21, FR-22) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: section 4, the signatures of `score.py` and "Pass rule arithmetic"). Read the cited section before building a task.
- Words. "Side A" is today's third attempt, "side B" adds the "what can be removed" list. A "pair" is one case run once on each side; a case is run twice, so a pair is named by its case id and its repeat (1 or 2). A "result line" is one JSON object per run of one side, as FR-15 lists it.
- New and changed files are only these, all under `.dev/eval-workspaces/exp-subtract-first/`: `score.py`, `tests/test_score.py`, `PLAN.md` (new) and `run.py`, `tests/test_cases.py` (changed). No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports this folder already uses.
- No model call and no paid call anywhere in this plan. No `results.jsonl` and no `results.md` is created in the experiment folder by this plan; tests write theirs under pytest's `tmp_path`.
- The owner's decision on the pass rule (chat to the coordinator, 2026-12-25 21:16 UTC, recorded in `.dev/issues/1670/worker-spec/decision-pass-rule.md`): "1670 - your recommendation is approved. one fewer pairs". Meaning as recorded there: B may be accepted in one pair fewer than A, and size is compared only over pairs where both sides were accepted.
- Values, not code paths (design line 10): the acceptance allowance, the population of the size comparison, the number of planned pairs and the simulation's scenario values are read from the plan values that Task 1 loads from `PLAN.md`. No function has a default for any of them; a missing or wrong value raises `ValueError`. The number of simulation runs is not such a value: it only sets how exact the estimate is, and keeps the design's default.
- Fixed in code as named constants of `score.py`, because the specification states them as the rule itself (section 8 and section 10): at least 10 both-accepted pairs; wins times 24 at least 17 times the pairs; a median cut of at least one fifth; more than 3 left-out pairs give no verdict.
- Exact arithmetic for every decision: whole numbers and `fractions.Fraction`, never a rounded or floating value. A median of an even number of values is the mean of the two middle values, as a fraction. Rounded decimals appear only as reading help in printed text.
- The fields of a result line that `score.py` reads, and that part 04 must write under exactly these names: `case` (text), `side` (`"A"` or `"B"`), `repeat` (1 or 2), `state` (`"valid"` or `"broken"`), `reason` (text, may be empty), and on a valid line `accepted` (true or false), `added` (an object with the whole numbers `total`, `code`, `tests`), `tokens` (an object with the whole numbers `input`, `cache_write`, `cache_read`, `output`: all calls of that side up to its final result, specification section 8 "Tokens of a side for one pair") and `seconds` (a number). A line with `superseded` set to true is skipped everywhere (specification section 9: never scored again). Other fields of FR-15 are not read here.
- Each test named in a task is written first and seen to fail before the code that makes it pass. Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Tests use made-up result lines only and read no real result.
- Evidence of a test run is a Markdown summary written by `uv run superclaude evidence capture --kind pytest --out <the named file under ./artifacts/> --owner TASK-WF-buildPart03OfThe-20261226-025757 -- <the command>`; the capture exits with the command's own exit code, so a failing-first run exits non-zero and that is expected.
- Not built here, and named so that nobody takes the report for complete: `hidden_checks`, `judge` and `accepted` of the design (part 06); the check of the frozen hashes before `score` and `report` run, and the overall hash before and after in the report (part 07, the freeze); the report line on how many cases changed no file under `src/`, `scripts/` or `plugins/` and the list of differences from today's live step (FR-16 and FR-24; part 07 adds both before the freeze, because the report code is frozen with it).
- Line limit: only code files count against the limit of 1,300 lines for all eight parts (owner, chat, 2026-12-26 00:50 UTC: "code files only"). The folder holds 603 lines of code after part 02. This part aims at no more than 260 added code lines (`score.py` plus the change to `run.py`); that aim is not a stop rule. The stop rule is in Task 5.

## Phase 1: Plan values and pairs

## Task 1: Write `plan_values` and `pairs` in `score.py`

Create `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

`plan_values(path: Path) -> dict` reads the plan file (a Markdown file) and returns the object of its first fenced block that opens with a line of exactly three backticks followed by `json`. It checks the values and raises `ValueError` naming the key when one is missing or wrong:

- `allowance`: the whole number 0 or 1 (how many pairs B may be behind A on the acceptance line);
- `size_over`: the text `both-accepted` (the only population this scorer builds; any other text is refused, so a plan that asks for another rule cannot be scored by mistake);
- `planned_pairs`: a positive even whole number (24 in the real plan: 12 cases, each twice);
- `scenarios`: an object with the numbers `accept` (above 0, at most 1), `better_cut` (below 1), `cut_spread` (above 0), `better_tokens` (above 0), `token_spread` (above 0) and `link` (0 to 1). Task 3 says what each one means.

A file without such a block, or a block that is not a JSON object, raises `ValueError`.

`pairs(lines: list[dict], planned_pairs: int) -> dict` sorts result lines into pairs by the rules of specification section 10 "Broken runs". Lines with `superseded` true are dropped first. For each side of each pair (case, repeat):

- the side is "in" when it has one valid line;
- the side is "broken twice" when it has no valid line and two or more broken lines (a broken run is rerun once; if it breaks again the whole pair is left out);
- otherwise the side is not yet in (no line, or one broken line that still waits for its rerun).

The result has exactly these keys:

- `complete`: the pairs where both sides are in, sorted by case and repeat, each as an object with `case`, `repeat`, `A` and `B` (the two valid lines);
- `left_out`: the pairs where a side is broken twice, sorted the same way, each with `case`, `repeat` and `reason` (the side and the `reason` texts of its broken lines). A left-out pair is never in `complete`, also when its other side has a valid line: it leaves both sides;
- `broken`: every broken line, in input order, each with `case`, `side`, `repeat`, `reason`;
- `open`: `planned_pairs` minus the number of complete pairs minus the number of left-out pairs: the pairs not yet run to the end.

It raises `ValueError` with a clear text, and never guesses, when: a `side` is not `A` or `B`; a `state` is not `valid` or `broken`; one side of one pair has two valid lines; a valid line lacks `accepted`, `added.total`, one of the four token kinds or `seconds`, or holds a negative or non-whole number where a whole number is asked; or the lines name more pairs than `planned_pairs` (specification section 8: nobody may add pairs beyond the planned ones).

Acceptance criteria:
- A test writes a small Markdown file under `tmp_path` with a `json` block and shows that `plan_values` returns its values; and that each of these raises `ValueError` naming the key: no block, `allowance` of 2, `allowance` missing, `size_over` of another text, `planned_pairs` of 0 and of 23, a `scenarios` object without `link`.
- A test with made-up lines shows: a pair with one valid line per side is complete; a pair with only its A line is neither complete nor left out and counts in `open`; a side with one broken line and then a valid line is in, and the broken line is in `broken`; a side with one broken line only is not yet in; a side with two broken lines makes the pair left out with both reasons in `reason`, also when the other side has a valid line.
- A test shows that a line with `superseded` true changes nothing in the result.
- A test shows each `ValueError` case of the task text: a side `C`, a state `done`, two valid lines for one side of one pair, a valid line without `tokens.output`, a negative `added.total`, and 3 pairs with `planned_pairs` of 2.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t1-red.md`, of the passing run `./artifacts/t1-green.md`.

## Phase 2: The pass rule

## Task 2: Write `pass_rule` and `reachable` in `score.py`

Depends on: Task 1

Add to `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

Counting (specification section 8), over the complete pairs of `pairs(lines, plan["planned_pairs"])` only:

- accepted(A) and accepted(B): the number of complete pairs in which that side's line has `accepted` true;
- n: the number of complete pairs where both sides are accepted;
- a win: a both-accepted pair where B's `added.total` is strictly smaller than A's; w is the number of wins;
- the cut of a both-accepted pair: (A minus B) divided by A, as an exact fraction of the two `added.total` values; a pair where A is zero counts as 0;
- the tokens of a side in a pair: the sum of its four token kinds.

The four pass lines:

- acceptance line: accepted(B) is at least accepted(A) minus `plan["allowance"]`;
- size line: n is at least 10, and w times 24 is at least 17 times n;
- line-cut line: the median of the cuts of the n pairs is at least one fifth; with n of 0 the line is not met;
- token line: the median of B's tokens over the n pairs is no higher than the median of A's; with n of 0 the line is not met.

The four lines are decided by one helper that takes, per complete pair, the two accepted flags, the win flag, the cut and the two token sums, plus the allowance, and returns the four results with their numbers. `pass_rule` feeds it from result lines; Task 3 feeds it from drawn pairs, so the simulation uses the same arithmetic as the verdict.

`reachable(lines: list[dict], planned_pairs: int) -> bool` (design section 4): with r the `open` count, it is true exactly when n plus r is at least 10 and (w plus r) times 24 is at least 17 times (n plus r). False means: PASS cannot be reached even if every pair not yet run were a both-accepted win. A pair of which only one side is in counts as not yet run, whatever that side's result: the runner finishes both sides of a pair before it asks (design section 6), so such a pair exists only while a broken side waits for its rerun, and the stop then fires at the latest one pair late, never early.

`pass_rule(lines: list[dict], plan: dict) -> dict` returns an object with exactly these keys: `planned` (the planned pairs), `complete`, `left_out`, `open` (three counts), `accepted` (an object with the counts `A` and `B`), `n`, `w`, `b_only` (the pairs, as case and repeat, where B is accepted and A is not: they are listed and are never wins), `lines` (an object with the keys `acceptance`, `size`, `line_cut`, `tokens`, each an object with `met` (true or false) and `number` (a short text with the figures the line was decided on, for example `B 11, A 12, allowance 1`)), `verdict` and `why` (one short sentence for the verdict).

The verdict, in this order:

- more than 3 left-out pairs: `incomplete` (specification section 10: no verdict is given);
- else, `reachable` is false: `FAIL` (the stop; it also applies while pairs are still open);
- else, `open` is above 0: `incomplete` (there is no early PASS: no PASS before every planned pair is in);
- else: `PASS` when all four lines are met, `FAIL` otherwise.

All four lines are always computed and returned over the complete pairs, whatever the verdict (specification section 8: after a stop every line is still reported over the pairs that ran).

Acceptance criteria:
- Tests with made-up lines and 24 planned pairs show the size line: with n of 10, 8 wins meet it and 7 do not; with n of 24, 17 wins meet it and 16 do not; with n of 9 and 9 wins it is not met.
- A test shows that a pair where B is accepted and A is not is in `b_only`, is not counted in n or w also when B added fewer lines, and counts in accepted(B).
- Tests show the line-cut line: every pair with A 5 and B 4 gives a median of exactly one fifth and meets it; every pair with A 1000 and B 801 does not; a pair with A 0 and B 0 raises nothing and counts as 0, and a set where most pairs have A 0 does not meet the line; an even number of pairs uses the mean of the two middle cuts (a set whose two middle cuts are one tenth and three tenths meets the line exactly).
- Tests show the token line: equal medians meet it; a B median one token higher does not.
- Tests show the acceptance line with all 24 pairs in: with an allowance of 1, B one pair behind A meets it and two behind does not; with an allowance of 0, one behind does not and equal does.
- A test shows that a left-out pair counts on neither side: its valid, accepted A line does not raise accepted(A). With four left-out pairs the verdict is `incomplete`; with three left-out pairs and all other pairs in, the verdict is `PASS` or `FAIL`.
- A test builds 24 pairs that give `PASS` and shows that every shorter prefix of them (1 to 23 pairs in) gives a verdict other than `PASS`.
- A test shows the stop: pairs are added one at a time, each both-accepted and not a win; `reachable` is true after 7 such pairs and false after 8, and `pass_rule` gives `incomplete` after 7 and `FAIL` after 8, with all four lines still present in the result.
- A test shows that the four `lines` entries each hold `met` and a non-empty `number`, also when n is 0.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t2-red.md`, of the passing run `./artifacts/t2-green.md`.

## Phase 3: Chance figures

## Task 3: Write `simulate` in `score.py`

Depends on: Task 2

Add to `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

`simulate(plan: dict, runs: int = 200_000) -> dict` (the design's signature, section 4; FR-22) estimates how often the whole rule gives PASS, for a B that is truly better and a B that is truly equal, each once with independent pairs and once with a link between the two pairs of one case. It uses `random.Random(1670)`, so the same call gives the same figures. It writes nothing.

The scenario values are assumptions, not measurements: nothing has been measured before the pilot. They are read from `plan["scenarios"]`, so part 07 can replace them with figures from the pilot before the freeze without a code change:

- `accept`: the chance that a side's result is accepted, the same for A and B in both scenarios;
- `better_cut`: the median share by which a truly better B adds fewer lines (an equal B has 0);
- `cut_spread`: how widely the size ratio of B to A scatters from pair to pair;
- `better_tokens`: the median ratio of B's tokens to A's for a truly better B (an equal B has 1);
- `token_spread`: how widely tokens scatter;
- `link`: the chance that the second pair of a case simply repeats the first pair's draws (used only in the linked figures).

One trial draws `planned_pairs` pairs, as half that many cases with two pairs each. One pair is drawn so: A accepted with chance `accept`; B accepted with chance `accept`; the size ratio is e to the power of a normal draw with mean ln(1 minus the scenario's cut) and deviation `cut_spread`, the pair is a win when the ratio is below 1, and its cut is 1 minus the ratio; A's tokens are e to the power of a normal draw with mean 0 and deviation `token_spread`, and B's tokens are A's times e to the power of a normal draw with mean ln(the scenario's token ratio) and deviation `token_spread`. In a linked trial the second pair of each case copies the first pair's draws with chance `link` and is drawn fresh otherwise. All pairs are complete and none is left out. The drawing of one trial is its own function, `trial(rng, plan: dict, better: bool, linked: bool) -> list`, which returns the per-pair values in case order (the two pairs of a case next to each other), so a test can look at the drawn pairs. The trial passes when the helper of Task 2 meets all four lines with `plan["allowance"]`.

The result has exactly these keys: `better` and `equal` (each an object with `independent` and `linked`, the share of passing trials as a number from 0 to 1), `runs`, `seed` and `scenarios` (the values used).

Limits to state wherever the figures are printed (specification section 8, "Chance figures"): the figures hold only for the assumed values; left-out pairs and the stop are not simulated; the two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases.

Acceptance criteria:
- A test shows that two calls with the same plan values and 2,000 runs return equal results, and that each of the four figures is between 0 and 1.
- A test with values that make a pass certain (`accept` 1, `better_cut` 0.9, `cut_spread` 0.01, `better_tokens` 0.5, `token_spread` 0.01) shows 1.0 for both `better` figures; the same values with `better_tokens` 2 show 0.0 for both.
- A test with ordinary values shows that the `better` figure is above the `equal` figure, and that an allowance of 1 gives figures at least as high as an allowance of 0 for the same values and runs.
- A test shows the link on the drawn pairs: with `link` 1.0 a linked `trial` gives two equal pairs for every case; with `link` 0.0, and in a trial that is not linked, at least one case has two different pairs. A test shows that `planned_pairs` is taken from the plan values (a plan with 4 planned pairs can never pass, because n cannot reach 10: all four figures are 0.0).
- A test shows that `simulate` writes nothing: the files under `tmp_path` are the same before and after.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t3-red.md`, of the passing run `./artifacts/t3-green.md`.

## Phase 4: The report

## Task 4: Write `report` in `score.py`

Depends on: Task 2

Add to `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

`report(lines: list[dict], plan: dict, cases: dict) -> str` returns the text of `results.md` (FR-16). `cases` is the content of `frozen/cases.json`; its `replaced` list holds the replaced cases, each an object with the texts `case`, `by` and `reason` (the design's shape, section 5 "Files exchanged"; the list is empty today). The planned cases are the `scored` list in which every replaced `case` that is still listed is swapped for its `by`; the planned pairs are each planned case with repeat 1 and 2. The third argument differs from the design's `manifest`: the frozen hashes belong to part 07, and the list of pairs not run needs the case list. The function raises `ValueError` when twice the number of planned cases is not `plan["planned_pairs"]`, or when a line names a case that is not a planned case.

The text is Markdown and holds, in this order:

- a section `## In plain words` with the three labelled lines `Background:`, `What each answer does:` (it reads `No answer needed.`) and `Risks:`;
- every complete pair as one table row: case, repeat, and for each side whether it was accepted, the lines added as total (code/tests), the tokens in (input plus cache write plus cache read) and out, and the seconds; then whether the pair is a win and its cut;
- the pairs where B is accepted and A is not, in a row of their own that says they are not wins (or `none`);
- every left-out pair with its reason, every broken run with its reason, every replaced case with its reason, and the pairs not run, each named by case and repeat (or `none` for each list);
- for each measure (lines added by A, lines added by B, the cut, tokens of A, tokens of B, seconds of A, seconds of B), over the both-accepted pairs: the smallest value, the lower quartile, the median, the upper quartile and the largest value; with no both-accepted pair the row says so;
- the figures that are reported and not judged (specification section 8): the token totals per side over every line that carries tokens, failed and broken runs included; the median of B's tokens divided by A's per both-accepted pair; the tokens per accepted result of each side (all tokens of the side divided by its accepted runs, or the words `no accepted run`); the summed seconds per side; and the share of both-accepted pairs where B is smaller with a 95% range (the Wilson score range), followed by the sentence that the two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases;
- the four pass lines, each with its number and the words `met` or `not met`;
- the sentence of `why`, and as the very last line one word: `PASS`, `FAIL` or `incomplete`, taken from `pass_rule`.

Quartiles are `statistics.quantiles` with four parts and the inclusive method; one value is its own quartiles. Decimals in the text are rounded for reading (cuts as a fraction and a percentage); nothing in the report is decided on a rounded value.

Acceptance criteria:
- A test builds 24 made-up pairs that pass and shows that the text ends with the line `PASS`, holds one table row per pair and names each of the four pass lines with `met`.
- A test builds a failing set and shows that the text ends with `FAIL` and that the line that failed carries `not met` with its number.
- A test with four left-out pairs shows that the text ends with `incomplete`, lists each left-out pair with its reason and still shows the four pass lines.
- A test shows the lists: a broken run with its reason, a pair where B is accepted and A is not (in its own row, with the words that it is not a win), a replaced case from `cases["replaced"]` with its reason, and the pairs not run named by case and repeat.
- A test shows the spread on known values: for lines added by A of 10, 20, 30, 40 and 50 over five both-accepted pairs the row holds 10, 20, 30, 40 and 50; and the token total of a side includes a broken line's tokens.
- A test shows that `report` raises `ValueError` for a line whose case is not a planned case, and for a `planned_pairs` that is not twice the number of planned cases; and that with one entry in `replaced` the lines of its `by` case are accepted while a line of the replaced `case` raises.
- A test shows that the text holds the section `## In plain words` with its three labelled lines, and no line that starts with a checkbox.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t4-red.md`, of the passing run `./artifacts/t4-green.md`.

## Phase 5: Commands and the first plan file

## Task 5: Add the commands `score`, `report` and `chances` to `run.py` and write `PLAN.md`

Depends on: Task 3, Task 4

Change `.dev/eval-workspaces/exp-subtract-first/run.py` (its command parser `main` is at line 170; the commands `prepare`, `save` and `counts` stay as they are), add the commands' tests to `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`, extend `test_help_lists_the_commands` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` (line 354) to expect the three new names, and create `.dev/eval-workspaces/exp-subtract-first/PLAN.md`.

The three commands share one reader: it loads the plan values with `score.plan_values(<folder>/PLAN.md)` and, for `score` and `report`, the result lines from `<folder>/results.jsonl` (one JSON object per non-empty line) and `<folder>/frozen/cases.json`. When a file is absent, a line is not a JSON object, or `score` raises `ValueError`, the command prints one clear message on the error stream, writes nothing and returns 2. Each command function takes the folder as an argument that defaults to the experiment folder (`HERE`, `run.py` line 22), so the tests pass a folder under `tmp_path`.

- `score`: prints the counts (planned, complete, left out, open, accepted per side, n, w), the four pass lines with their numbers and `met` or `not met`, the line `stop: PASS cannot be reached` when `score.reachable` is false, and the verdict with its sentence. It writes no file and returns 0.
- `report`: writes `<folder>/results.md` with `score.report` through `atomic_write` (already imported in `run.py` at lines 15 to 19), prints the path and the last word, and returns 0.
- `chances`: takes `--runs` (a whole number, default 200,000), prints the four figures of `score.simulate` as percentages with one decimal, the runs, the seed, the scenario values with the words "assumed, not measured", and the three limits of Task 3. It writes no file and returns 0. `chances` is an addition to the two commands the part file names: the part file asks that the figures be printed, and no other command prints them.

`PLAN.md` is the first part of the analysis plan that part 07 freezes. It holds: a section `## In plain words` (Background, What each answer does, Risks); the pass rule in words with its four lines, the stop, the left-out rule and the three possible last words, as section 8 and section 10 of the specification state them; the paragraph "Change against the issue" (specification section 8: "17 of 24 pairs" becomes the same share of the both-accepted pairs with at least 10 such pairs, and the acceptance line allows B one pair fewer) with the owner's words and date from the Constraints; the values block (a fenced `json` block with `allowance` 1, `size_over` `both-accepted`, `planned_pairs` 24 and the `scenarios` values `accept` 0.75, `better_cut` 0.30, `cut_spread` 0.35, `better_tokens` 0.95, `token_spread` 0.20, `link` 0.5); the chance figures copied from the real run of `chances` below, with the sentence that the scenario values are assumed and not measured and that part 07 may replace them with pilot figures before the freeze; and a short list of what the later parts add to the file (model ids, limits, seeds, line counting, the meaning of the second seed). It says at its top that it is not frozen yet.

Then run `uv run python .dev/eval-workspaces/exp-subtract-first/run.py chances` once in this checkout with the default runs and copy the four figures into `PLAN.md`.

Acceptance criteria:
- A test builds a folder under `tmp_path` with a `PLAN.md`, a `frozen/cases.json` and a `results.jsonl` of made-up lines and shows that `score` returns 0, prints the four pass lines and the verdict, and writes nothing (the files of the folder are the same before and after); and that with pairs that make PASS unreachable the output holds the line `stop: PASS cannot be reached` and the verdict `FAIL`.
- A test shows that `report` returns 0, writes `results.md` in that folder, and that the file's last line is the verdict that `score` printed for the same lines.
- A test shows that `chances` with `--runs 500` returns 0, prints four percentages, the words "assumed, not measured" and the limits, and writes nothing.
- A test shows that an absent `results.jsonl`, an absent `PLAN.md`, and a line that is not JSON each give the return value 2, a message on the error stream and no `results.md`.
- `test_help_lists_the_commands` passes with `score`, `report` and `chances` in the expected set, and the existing tests of `prepare`, `save` and `counts` still pass unchanged.
- A test reads the real `.dev/eval-workspaces/exp-subtract-first/PLAN.md` with `score.plan_values` and shows `allowance` 1, `size_over` `both-accepted` and `planned_pairs` 24 (twice the number of scored cases in the real `frozen/cases.json`).
- `./artifacts/t5-chances.md` is the summary of the real `chances` run with 200,000 runs (written with `uv run superclaude evidence capture --kind command`), and the four figures in `PLAN.md` are the ones it shows.
- `PLAN.md` holds the owner's words on the pass rule with their date, the words "not frozen", and no model id.
- `./artifacts/t5-lines.md` holds the line counts (`wc -l`) of the code files `cases.py`, `run.py`, `size.py`, `counter.py`, `score.py` and `conftest.py` and of the test files under `tests/`, with one total for code and one for the whole folder, and compares the code total with 1,300. If the code total is above 1,300, this task is not complete: stop and ask the coordinator how to cut, and commit nothing.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t5-red.md`, of the passing run `./artifacts/t5-green.md`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:170
