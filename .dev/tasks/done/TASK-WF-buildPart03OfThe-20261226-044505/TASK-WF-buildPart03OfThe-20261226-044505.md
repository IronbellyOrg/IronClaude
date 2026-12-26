---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildPart03OfThe-20261226-044505
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Pass rule and scorer for the "remove first" experiment: result lines in, PASS or FAIL out (issue 1670, part 03, second plan)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-subtract-first/` holds a tested `score.py` that turns recorded result lines into the four pass lines and one word (PASS, FAIL or incomplete), never gives PASS before every planned pair has run, says when PASS can no longer be reached, estimates by simulation how often the rule passes a better and an equal version, and writes a report that cannot fail to be written; `run.py` has the commands `score`, `report` and `chances`; and a first `PLAN.md` holds the pass rule, its values and the chance figures.

## Constraints

- The rules come from `.dev/issues/1670/sub-issues/03-pass-rule-and-scorer.md` (the part file), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: section 8 "Measures and pass rule", section 10 paragraphs "Broken runs" and "What the result may claim", requirements FR-15, FR-16, FR-19, FR-21, FR-22, FR-24) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: section 4, the signatures of `score.py` and "Pass rule arithmetic"). Read the cited section before building a task. `./source.md` lists the findings of the first plan's review (M1 to M10); each one is answered in the task named next to its number below.
- Words. "Side A" is today's third attempt, "side B" adds the "what can be removed" list. A "pair" is one case run once on each side; a case is run twice, so a pair is named by its case id and its repeat (1 or 2). A "result line" is one JSON object per run of one side. "Both-accepted" means both sides of a pair were accepted. A "left-out pair" is dropped from both sides because a side broke twice. The "case file" is `frozen/cases.json`.
- New and changed files are only these, all under `.dev/eval-workspaces/exp-subtract-first/`: `score.py`, `tests/test_score.py`, `PLAN.md` (new) and `run.py`, `tests/test_cases.py` (changed). `frozen/cases.json` is not changed. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports this folder already uses.
- No model call and no paid call anywhere in this plan. No `results.jsonl` and no `results.md` is created in the experiment folder by this plan; tests write theirs under pytest's `tmp_path`.
- The owner's decision on the pass rule (chat to the coordinator, 2026-12-25 21:16 UTC, recorded in `.dev/issues/1670/worker-spec/decision-pass-rule.md`): "1670 - your recommendation is approved. one fewer pairs". Meaning as recorded there: B may be accepted in one pair fewer than A, and size is compared only over pairs where both sides were accepted.
- Values, not code paths: the acceptance allowance, the population of the size comparison, the number of planned pairs, the simulation's scenario values, the count of cases that changed no product file and the list of differences from today's live step are read from the plan values that Task 1 loads from `PLAN.md`. No function has a default for any of them; a missing or wrong value raises `ValueError`. The number of simulation runs only sets how exact the estimate is and keeps the design's default.
- Fixed in code as named constants of `score.py`, because the specification states them as the rule itself: at least 10 both-accepted pairs; wins times 24 at least 17 times the pairs; a median cut of at least one fifth; more than 3 left-out pairs give no verdict (note M11 of the review: nothing to change).
- Exact arithmetic for every decision: whole numbers and `fractions.Fraction`, never a rounded or floating value. A median of an even number of values is the mean of the two middle values, as a fraction. Rounded decimals appear only as reading help in printed text.
- Departure from the design's signatures, stated openly (finding M1): `pass_rule`, `reachable` and `report` each take the content of the case file as an argument named `cases`, and `reachable` takes the plan values where the design has a bare count. A count cannot tell a planned case from another one, and the runner calls `reachable` directly (design section 6), so the list of planned cases must reach the deciding functions themselves. Part 04 calls them with these arguments. Departure from the design's step order (M3): design section 6 (its lines 145 to 148) writes the result line and scores the run after; here a side is judged first and its line is appended once, with `accepted` in it, at the times the rules for part 04 give below. A second departure (R1:F1): FR-14 and design section 5 read the table that links random codes to sides only after both runs of a pair are final; here, when a run ends, a held side of a pair that is not yet final is judged and linked too, before its other side is final.
- The fields of a result line that `score.py` reads, and that part 04 must write under exactly these names (findings M8 and M9). On every line: `case` (text), `side` (`"A"` or `"B"`), `repeat` (the whole number 1 or 2), `state` (`"valid"` or `"broken"`), `reason` (text, may be empty: why a run was not accepted or why it broke). On a valid line also: `accepted` (exactly true or false), `added` (an object with the whole numbers `total`, `code`, `tests`), `tokens` (an object with the whole numbers `input`, `cache_write`, `cache_read`, `output`: all calls of that side up to its final result, specification section 8 "Tokens of a side for one pair") and `seconds` (a number, not negative). Read for the report only, and printed as `not recorded` when absent or of another shape: `served` (a list of texts, the served model id of each call in call order), `repair` (true or false: whether the one repair ran) and, on a side B line, `rulings` (an object with the whole numbers `not_keep` and `came_back`, the two counts of FR-19). Read the same way, on a valid line: `added.chars`, the characters added, a whole number that is 0 or more (R2:M5). On a broken line the token kinds and `seconds` may be absent and then count as 0. `superseded`, when present, is exactly true or false. Other fields of FR-15 are not read here.
- Rules for part 04, stated here because the scorer relies on them (findings M1, M8): `results.jsonl` holds lines of scored cases only, and the pilot's lines go to a file of their own; a valid result line is appended once, and only when its `accepted` value is known (after the hidden checks and the judge), never before; a broken line is appended when the run breaks; a side that has a valid line is never run again. A side is judged and its valid line appended as soon as its pair is final (M3): both sides have a valid result, or the other side broke twice. When the run ends for any reason, every finished side still held is judged and its line appended before `report` runs. Until then part 04 holds the finished, unjudged run outside `results.jsonl` and does not run it again, so a restart repeats no paid run.
- Each test named in a task is written first and seen to fail before the code that makes it pass. Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Tests use made-up result lines only and read no real result.
- Evidence of a test run is a Markdown summary written by `uv run superclaude evidence capture --kind pytest --out <the named file under ./artifacts/> --owner TASK-WF-buildPart03OfThe-20261226-044505 -- <the command>` (R1:F2); the capture exits with the command's own exit code, so a failing-first run exits non-zero and that is expected.
- Not built here: `hidden_checks`, `judge` and `accepted` of the design (part 06); the check of the frozen hashes before `score` and `report` run, and the overall hash before and after in the report (part 07 builds `verify` and adds both before it freezes the code).
- Limits to state in `PLAN.md` (Task 5), because the scorer cannot check them itself: the scorer cannot see which freeze a result line belongs to, so the `verify` step of part 07 must tie the lines of `results.jsonl` to one freeze and must control who marks a line `superseded` (finding M9); the specification says a run with more than 3 left-out pairs "resumes under the same freeze" but not how a left-out pair comes back, and in this scorer a left-out pair stays left out whatever line is added, so the only way back is that the coordinator has that pair's lines marked `superseded` and the pair run again (finding M2).
- Line limit (finding M10): only code files count against the limit of 1,300 lines for all eight parts (owner, chat, 2026-12-26 00:50 UTC: "code files only"). The folder holds 603 lines of code after part 02. This part aims at no more than 400 added code lines (`score.py` plus the change to `run.py`), which would leave about 297 for parts 04 to 07. The aim is not a stop rule; when the count ends above 400, the handoff note and the report to the coordinator say so with the figure. The stop rule is in Task 5.

## Phase 1: Plan values, planned cases and pairs

## Task 1: Write `plan_values`, `planned_cases` and `pairs` in `score.py`

Create `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

`plan_values(path: Path) -> dict` reads the plan file (a Markdown file) and returns the object of its first fenced block that opens with a line of exactly three backticks followed by `json`. It checks the values and raises `ValueError` naming the key when one is missing or wrong:

- `allowance`: the whole number 0 or 1 (how many pairs B may be behind A on the acceptance line);
- `size_over`: the text `both-accepted` (the only population this scorer builds; any other text is refused);
- `planned_pairs`: a positive even whole number (24 in the real plan: 12 cases, each twice);
- `scenarios`: an object with the numbers `accept` (above 0, at most 1), `better_cut` (below 1), `cut_spread` (above 0), `better_tokens` (above 0), `token_spread` (above 0) and `link` (0 to 1). Task 3 says what each one means;
- `no_product_change`: an object with the whole numbers `scored` and `pilot`, neither negative (finding M4: how many scored and pilot cases changed no file under `src/`, `scripts/` or `plugins/`; Task 5 says where the two numbers come from);
- `differences`: a list of at least one text, none empty (finding M4: the differences from today's live step, FR-24).

A file without such a block, or a block that is not a JSON object, raises `ValueError`. A value of true or false is never taken as a whole number.

`planned_cases(cases: dict, pilot: bool = False) -> list[str]` builds the list of planned cases from the content of the case file (finding M1). With `pilot=True` it returns the pilot list instead (M1). It starts from the `scored` and `pilot` lists and applies the entries of `replaced` in list order; each entry is an object with the texts `case`, `by` and `reason`. For an entry whose `case` is in one of the two lists at that moment (an original case, or the `by` of an earlier entry, so a chain of replacements is followed to its end), `by` takes the place of `case` in that list (M1). It raises `ValueError` with a clear text when: `scored` and `pilot` together name a case twice; an entry lacks one of the three texts; an entry's `case` is in neither list at that moment (this also refuses a case that is replaced twice); an entry's `by` is not in the `reserve` list; or an entry's `by` is a case of `scored` or `pilot`, or was the `by` of an earlier entry for either list (M1). Rule for the part that first replaces a case, stated in `PLAN.md`: the `reserve` list keeps naming every drawn reserve, also a used one, and `replaced` is appended in the order the replacements happen. A reserve found invalid before it stood in is still recorded as a link: one entry puts it in the case's place and a second entry replaces it (M1).

`pairs(lines: list[dict], plan: dict, cases: dict) -> dict` sorts result lines into pairs by the rules of specification section 10 "Broken runs". It calls `planned_cases(cases)` itself and raises `ValueError` when twice the number of planned cases is not `plan["planned_pairs"]`. The planned pairs are each planned case with repeat 1 and 2. Lines are taken in the order given (the order of the file).

First, lines whose `superseded` is exactly true are dropped, before anything else about them is checked (so the old lines of a case that is no longer planned do no harm); a `superseded` that is present and is neither true nor false raises. Then every remaining line is checked, and each of these raises `ValueError` with a clear text, never a guess: no `case`, or a `case` that is not a planned case (this refuses a pilot line and any added pair); a `side` that is not `A` or `B`; a `repeat` that is not the whole number 1 or 2 (true, `1.0` and the text `"1"` are refused); a `state` that is not `valid` or `broken`; on a valid or a broken line a `reason` that is absent or not a text (R2:M7); on a valid line an `accepted` that is not exactly true or false, an `added` without `total`, `code` or `tests`, a `tokens` without one of the four kinds, a missing `seconds`, or any of these numbers negative or not whole where a whole number is asked (`seconds` may be a decimal); on a broken line a token kind or `seconds` that is present and negative or of a wrong type.

Then, for each side of each planned pair, with its lines in order (finding M2):

- the side is "broken twice" from its second broken line on. That is final: a line of that side that comes later, valid or broken, changes nothing and is listed under `late`;
- otherwise the side is "in" when it has a valid line. A further line of that side after its valid line, valid or broken, raises `ValueError` (the runner never runs a finished side again);
- otherwise the side is not yet in (no line, or one broken line that still waits for its rerun).

The result has exactly these keys:

- `complete`: the pairs where both sides are in and no side is broken twice, sorted by case and repeat, each as an object with `case`, `repeat`, `A` and `B` (the two valid lines);
- `left_out`: the pairs where a side is broken twice, sorted the same way, each with `case`, `repeat`, `sides` (every side that broke twice: one or both), `reason` (the `reason` texts of those sides' broken lines) and `kept` (the valid line of the other side when it has one, else nothing; it counts on neither side and is shown in the report). A left-out pair is never in `complete`;
- `half`: the pairs that are neither complete nor left out and have one side in, each with `case`, `repeat` and that side's valid line;
- `broken`: every broken line, in input order, each with `case`, `side`, `repeat`, `reason`;
- `late`: the lines that came after a side's second broken line, in input order;
- `open`: `plan["planned_pairs"]` minus the number of complete pairs minus the number of left-out pairs: the pairs not yet run to the end (the pairs of `half` are among them).

Acceptance criteria:
- A test writes a small Markdown file under `tmp_path` with a `json` block and shows that `plan_values` returns its values; and that each of these raises `ValueError` naming the key: no block, `allowance` of 2, `allowance` of true, `allowance` missing, `size_over` of another text, `planned_pairs` of 0 and of 23, a `scenarios` object without `link`, `no_product_change` missing, `no_product_change` with a negative `pilot`, `differences` missing, `differences` empty, `differences` with an empty text.
- Tests show `planned_cases`: with an empty `replaced` list it returns the `scored` list; one entry swaps its case for its `by` at the same place; a chain (X by Y, then Y by Z) ends with Z in the place of X; an entry for a pilot case leaves the list unchanged; and each of these raises: a case named twice in `scored`, an entry without `reason`, an entry whose `case` is not planned, the same `case` replaced by two entries, a `by` that is not in `reserve`, a `by` that is already a scored case, one `by` used by two entries.
- Tests show the pilot list (M1): with `pilot=True` a chain of two links on a pilot case ends with the last reserve in its place; one reserve named for a pilot case and then for a scored case raises; and a `by` that is a pilot case raises.
- A test shows that `pairs` raises when twice the number of planned cases is not `plan["planned_pairs"]`.
- A test with made-up lines shows: a pair with one valid line per side is complete; a pair with only its A line is in `half`, is neither complete nor left out and counts in `open`; a side with one broken line and then a valid line is in, and the broken line is in `broken`; a side with one broken line only is not yet in.
- Tests show the broken rules: a side with two broken lines makes the pair left out with both reasons, also when the other side has a valid line, which is then in `kept`; a side with two broken lines and then a valid line stays left out, and that valid line is in `late` and in no complete pair; both sides broken twice give one left-out pair whose `sides` holds `A` and `B`; a broken line after a valid line of the same side raises; a second valid line of one side raises.
- A test shows that a line with `superseded` true changes nothing in the result, also when its case is not a planned case and when its other fields are wrong; that `superseded` false is the same as no such field; and that `superseded` of the text `"true"` or of 1 raises.
- A test shows each remaining `ValueError` case of the task text, one assertion per case: no `case`; a case that is not planned (a pilot case of the case file); a side `C`; a repeat of 3, of true, of `1.0` and of `"1"`; a state `done`; `accepted` of the text `"false"` and of 1; a valid line without `added.code`, without `added.tests`, without `tokens.output`, without `seconds`; a negative `added.total`; negative `seconds`; a broken line with a negative `tokens.input`; a valid line without `reason`; a broken line with `reason` null (R2:M7).
- A test shows that 23 complete planned pairs plus a pair of repeat 3, and 23 complete planned pairs plus a pair of a case that is not planned, both raise instead of giving 24 pairs.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t1-red.md`, of the passing run `./artifacts/t1-green.md`.

## Phase 2: The pass rule

## Task 2: Write `pass_rule` and `reachable` in `score.py`

Depends on: Task 1

Add to `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

Counting (specification section 8), over the complete pairs of `pairs(lines, plan, cases)` only:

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

`reachable(lines: list[dict], plan: dict, cases: dict) -> bool` answers whether PASS can still be reached (findings M2, M3, M7). With more than 3 left-out pairs it returns true: no verdict is given in that state (specification section 10: "An outage is never a FAIL"), so there is nothing to stop with; the runner has already paused for the coordinator at each left-out pair. Otherwise, with z the number of pairs of `half` whose finished side is A, is accepted and has `added.total` 0 (such a pair can still become both-accepted but never a win), and r the `open` count minus z and minus the pairs of `half` whose finished side is not accepted (such a pair can no longer become both-accepted), it is true exactly when n plus r plus z is at least 10 and (w plus r) times 24 is at least 17 times (n plus r plus the larger of 0 and 10 minus n minus r) (R2:M4). False means: PASS cannot be reached even in the best case for the pairs not yet run to the end. A left-out pair is never among them.

`pass_rule(lines: list[dict], plan: dict, cases: dict) -> dict` returns an object with exactly these keys: `planned` (the planned pairs), `complete`, `left_out`, `open` (three counts), `accepted` (an object with the counts `A` and `B`), `n`, `w`, `b_only` (the pairs, as case and repeat, where B is accepted and A is not: they are listed and are never wins), `lines` (an object with the keys `acceptance`, `size`, `line_cut`, `tokens`, each an object with `met` (true or false) and `number` (a short text with the figures the line was decided on, for example `B 11, A 12, allowance 1`)), `verdict` and `why` (one short sentence for the verdict).

The verdict, in this order:

- more than 3 left-out pairs: `incomplete` (no verdict is given);
- else, `reachable` is false: `FAIL` (the stop; it also applies while pairs are still open);
- else, `open` is above 0: `incomplete` (there is no early PASS);
- else: `PASS` when all four lines are met, `FAIL` otherwise.

All four lines are always computed and returned over the complete pairs, whatever the verdict (specification section 8: after a stop every line is still reported over the pairs that ran). `pass_rule` and `reachable` raise only what `pairs` raises.

Acceptance criteria:
- Tests with made-up lines and 24 planned pairs show the size line: with n of 10, 8 wins meet it and 7 do not; with n of 24, 17 wins meet it and 16 do not; with n of 9 and 9 wins it is not met.
- A test shows that a pair where B is accepted and A is not is in `b_only`, is not counted in n or w also when B added fewer lines, and counts in accepted(B).
- Tests show the line-cut line: every pair with A 5 and B 4 gives a median of exactly one fifth and meets it; every pair with A 1000 and B 801 does not; a pair with A 0 and B 0 raises nothing and counts as 0, and a set where most pairs have A 0 does not meet the line; an even number of pairs whose two middle cuts are one tenth and three tenths meets the line exactly; and an even number of pairs whose two middle cuts are 1/10 and 29/100 (mean 39/200) does not meet it (finding M6: code that takes the upper middle value fails this test).
- Tests show the token line: equal medians meet it; a B median one token higher does not; and with an even number of pairs whose two middle token sums are 100 and 103 for B and 101 and 101 for A the line is not met (finding M6: code that takes the lower middle value fails this test).
- Tests show the acceptance line with all 24 pairs in: with an allowance of 1, B one pair behind A meets it and two behind does not; with an allowance of 0, one behind does not and equal does.
- A test shows that a left-out pair counts on neither side: its valid, accepted A line does not raise accepted(A). With four left-out pairs the verdict is `incomplete` and `reachable` is true, also when the other pairs alone could no longer reach PASS (4 left-out pairs and 8 both-accepted pairs that are not wins); with three left-out pairs and all other pairs in, the verdict is `PASS` or `FAIL`.
- A test with the numbers of finding M2: 23 complete both-accepted pairs with 16 wins, plus a pair whose side B has two broken lines and then a valid, accepted line with fewer lines than A. The result has n 23, w 16, one left-out pair, the size line not met (384 against 391) and the verdict `FAIL`.
- A test builds 24 pairs that give `PASS` and shows that every shorter prefix of them (1 to 23 pairs in) gives a verdict other than `PASS`.
- A test shows the stop on the share: pairs are added one at a time, each both-accepted and not a win; `reachable` is true after 7 such pairs and false after 8, and `pass_rule` gives `incomplete` after 7 and `FAIL` after 8, with all four lines still present in the result.
- A test shows the stop on the count of 10 (finding M3): pairs are added one at a time, each complete with neither side accepted; `reachable` is true after 14 such pairs and false after 15.
- A test shows the stop with a left-out pair (finding M3): with 1 left-out pair, `reachable` is true after 6 both-accepted pairs that are not wins and false after 7.
- A test shows the half-run pair (finding M7): 7 both-accepted pairs that are not wins, plus a pair whose A line is valid and not accepted and whose B has one broken line, give `reachable` false; the same set with that A line accepted and its `added.total` above 0 (R2:M4) gives true.
- A test (R2:M4): 7 both-accepted pairs that are not wins plus a half pair whose A line is valid, accepted and has `added.total` 0 give `reachable` false; 14 pairs with neither side accepted plus one such half pair give true.
- A test shows that the four `lines` entries each hold `met` and a non-empty `number`, also when n is 0 and when there is no line at all.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t2-red.md`, of the passing run `./artifacts/t2-green.md`.

## Phase 3: Chance figures

## Task 3: Write `simulate` in `score.py`

Depends on: Task 2

Add to `.dev/eval-workspaces/exp-subtract-first/score.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`.

`simulate(plan: dict, runs: int = 200_000) -> dict` (the design's signature, section 4; FR-22) estimates how often the whole rule gives PASS, for a B that is truly better and a B that is truly equal, each once with independent pairs and once with a link between the two pairs of one case. It uses `random.Random(1670)`, so the same call gives the same figures. It writes nothing and prints nothing: the command `chances` of Task 5 prints the figures (note M12 of the review: nothing to change).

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

`report(lines: list[dict], plan: dict, cases: dict) -> str` returns the text of `results.md` (FR-16). It raises only what `pairs` raises: for every input that `pairs` accepts, also an empty list, it returns a text (finding M5).

The text is Markdown and holds, in this order:

- a section `## In plain words` with the three labelled lines `Background:`, `What each answer does:` (it reads `No answer needed.`) and `Risks:`;
- every run of every complete pair as one table row (findings M4 and M8): case, repeat, side, `accepted` or `not accepted`, the `reason` text (a dash when empty), the lines added as total (code/tests), the characters added (`added.chars`, or `not recorded` when it is absent or not a whole number that is 0 or more) (R2:M5), the four token kinds each in its own column, the seconds, the models served (the distinct ids of `served` in first-seen order), whether a repair ran (`yes` or `no`) and, for side B, the ruling counts as `not keep <number>, came back <number>` (a dash for side A). Each of the last three reads `not recorded` when its field is absent or of another shape;
- the finished side of every pair of `half`, as one full run row each with the same columns, in a table of its own headed `Runs of pairs that did not finish`, with the words that these runs count in no pass line, or `none` (M3);
- every complete pair as one row of a second table: case, repeat, whether it is both-accepted, whether it is a win, and its cut;
- the pairs where B is accepted and A is not, in a row of their own that says they are not wins (or `none`);
- every left-out pair with the sides that broke twice and their reasons, and, when it has a kept valid line, that line's numbers in the same columns as a run row with the words that it counts on neither side; every broken run with its reason; every late line; every superseded line of `lines`, in input order, with case, side, repeat, state and reason, each printed as it is when it is a text or a whole number and as `not recorded` otherwise (M2); every entry of the case file's `replaced` list with its reason; and the pairs not run, each named by case and repeat, with the side that is already in for a pair of `half` (or `none` for each list);
- for each measure (lines added by A, lines added by B, the cut, tokens of A, tokens of B, seconds of A, seconds of B), over the both-accepted pairs: the smallest value, the lower quartile, the median, the upper quartile and the largest value. With no both-accepted pair the row reads `no both-accepted pair`. With exactly one, all five figures are that one value. With two or more, the quartiles are `statistics.quantiles` with four parts and the inclusive method, which is never called with fewer than two values;
- the figures that are reported and not judged (specification section 8): the token totals per side as two figures (M2): over the lines that are not superseded (failed, broken and late runs included), and over the superseded lines, where a token kind is added only when it is a whole number that is not negative and a line whose `side` is not `A` or `B` adds to no side; both are summed over `lines` itself, each line once, because the lists `broken` and `late` overlap; the median of the per-pair ratios (R2:M6), B's tokens divided by A's, over the both-accepted pairs whose A token sum is above 0 (`none` when there is no such pair, and the number of pairs skipped for a zero sum is named when it is not 0); the tokens per accepted result of each side (all tokens of the side in lines that are not superseded (M2), divided by its accepted runs in complete pairs, the number of the acceptance line (M3), or the words `no accepted run`); the summed seconds per side over the lines that are not superseded (M2); and the share of both-accepted pairs where B is smaller with a 95% range (the Wilson score range; `none` with no both-accepted pair), followed by the sentence that the two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases;
- one line that reads `Cases that changed no file under src/, scripts/ or plugins/: <scored> of the scored cases, <pilot> of the pilot cases.`, with the two numbers of `plan["no_product_change"]` (finding M4, FR-16);
- a list headed `Differences from today's live step` with every text of `plan["differences"]`, one per bullet (finding M4, FR-24);
- the three sentences of what the result may claim (specification section 10): `This result covers code tasks with tests that failed review twice, under the frozen configuration only.`, `Later attempts and easy tasks: not tested.` and `A PASS adopts nothing.` (finding M4);
- the four pass lines, each with its number and the words `met` or `not met`;
- the sentence of `why`, and as the very last line one word: `PASS`, `FAIL` or `incomplete`, taken from `pass_rule`.

Decimals in the text are rounded for reading (cuts as a fraction and a percentage); nothing in the report is decided on a rounded value.

Acceptance criteria:
- A test builds 24 made-up pairs that pass and shows that the text ends with the line `PASS`, holds one run row per side of each pair and one pair row per pair, and names each of the four pass lines with `met`.
- A test builds a failing set and shows that the text ends with `FAIL` and that the line that failed carries `not met` with its number.
- A test with four left-out pairs shows that the text ends with `incomplete`, lists each left-out pair with its sides and reasons and still shows the four pass lines; and that a left-out pair with a kept valid line shows that line's added lines and tokens with the words that it counts on neither side.
- A test shows the run row (findings M4 and M8): a not-accepted run shows its `reason` text; the four token kinds appear as four separate figures; `served` of two ids, one of them twice, prints the two ids once each; `repair` true prints `yes`; a side B line with `rulings` prints both counts; and a line without `served`, `repair` and `rulings`, or with `rulings` of a text, prints `not recorded` for each and raises nothing. A run row prints `added.chars`; a line without it, and a line with `added.chars` of -1, each print `not recorded` for it (R2:M5).
- A test shows the lists: a broken run with its reason, a late line, a pair where B is accepted and A is not (in its own row, with the words that it is not a win), an entry of `cases["replaced"]` with its reason (the lines of its `by` case are accepted while a line of the replaced case makes `report` raise), and the pairs not run named by case and repeat.
- A test shows the half-run row on the stop state of 7 both-accepted pairs that are not wins plus a pair whose A line is valid and not accepted and whose B has one broken line (M3): that A run has its row in the table of runs that did not finish, with its reason, added lines and four token kinds and the words that it counts in no pass line, and the text ends with `FAIL`.
- A test shows the spread on known values: for lines added by A of 10, 20, 30, 40 and 50 over five both-accepted pairs the row holds 10, 20, 30, 40 and 50; and the token total of a side includes a broken line's tokens, counting a token kind that the broken line lacks as 0.
- A test (R2:M6): three both-accepted pairs with A tokens 1, 100, 100 and B tokens 2, 50, 300 show a median ratio of 2, not the 1/2 that dividing the two side medians gives.
- Tests show superseded lines (M2): a pair that was left out and run again lists its old lines with their reasons, and their tokens are in the superseded figure and change no pass line; a superseded line with no `case`, a `side` of `C` and `tokens` of a text raises nothing; and a side with three broken lines of 10 tokens totals 30.
- Tests show that the report is still written in the thin cases (finding M5), each ending in the verdict of `pass_rule` for the same input: an empty list of lines (24 pairs not run, `incomplete`); broken lines only; complete pairs with no both-accepted pair (every spread row reads `no both-accepted pair`, the median ratio and the range read `none`); exactly one both-accepted pair (each spread row shows its one value five times); a both-accepted pair whose A token sum is 0 (the ratio names one skipped pair and nothing raises); a side with no accepted run (`no accepted run`); and the stop state of 16 complete pairs with 1 both-accepted, which ends with `FAIL`.
- A test shows that the text holds the line on cases that changed no product file with the two numbers of the plan values, every text of `differences` under its heading, and the three claim sentences word for word.
- A test shows that the text holds the section `## In plain words` with its three labelled lines, and no line that starts with a checkbox.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t4-red.md`, of the passing run `./artifacts/t4-green.md`.

## Phase 5: Commands and the first plan file

## Task 5: Add the commands `score`, `report` and `chances` to `run.py` and write `PLAN.md`

Depends on: Task 3, Task 4

Change `.dev/eval-workspaces/exp-subtract-first/run.py` (its command parser `main` is at line 170; the commands `prepare`, `save` and `counts` stay as they are), add the commands' tests to `.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`, extend `test_help_lists_the_commands` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` (line 354) to expect the three new names, and create `.dev/eval-workspaces/exp-subtract-first/PLAN.md`.

The three commands share one reader: it loads the plan values with `score.plan_values(<folder>/PLAN.md)` and, for `score` and `report`, the result lines from `<folder>/results.jsonl` (one JSON object per non-empty line; a file with no such line gives an empty list) and the content of `<folder>/frozen/cases.json`. When a file is absent, a line is not a JSON object, or `score` raises `ValueError`, the command prints one clear message on the error stream, writes nothing and returns 2. Each command function takes the folder as an argument that defaults to the experiment folder (`HERE`, `run.py` line 22), so the tests pass a folder under `tmp_path`.

- `score`: prints the counts (planned, complete, left out, open, accepted per side, n, w), the four pass lines with their numbers and `met` or `not met`, the line `stop: PASS cannot be reached` when `score.reachable` is false, and the verdict with its sentence. It writes no file and returns 0.
- `report`: writes `<folder>/results.md` with `score.report` through `atomic_write` (already imported in `run.py` at lines 15 to 19), prints the path and the last word, and returns 0.
- `chances`: takes `--runs` (a whole number, default 200,000), prints the four figures of `score.simulate` as percentages with one decimal, the runs, the seed, the scenario values with the words "assumed, not measured", and the three limits of Task 3. It writes no file and returns 0. `chances` is an addition to the two commands the part file names: the part file asks that the figures be printed, and no other command prints them.

`PLAN.md` is the first part of the analysis plan that part 07 freezes. It says at its top that it is not frozen yet. It holds:

- a section `## In plain words` (Background, What each answer does, Risks);
- the pass rule in words with its four lines, the stop, the left-out rule (a side that broke twice leaves its pair out for good) and the three possible last words, as section 8 and section 10 of the specification state them;
- the paragraph "Change against the issue" (specification section 8: "17 of 24 pairs" becomes the same share of the both-accepted pairs with at least 10 such pairs, and the acceptance line allows B one pair fewer) with the owner's words and date from the Constraints;
- the two limits and the rule for replacements that the Constraints and Task 1 name for `PLAN.md`, and the rules for part 04 from the Constraints;
- the rerun rule (M1): part 07 reruns the function `prepare` with `frozen` set to a copy of the `frozen/` folder and compares the `scored`, `pilot` and `reserve` lists; the command `prepare` is never run over the frozen case file once `replaced` holds an entry; and when the test of the `no_product_change` numbers fails after the freeze, the failure is reported with the two computed numbers and the frozen numbers are not edited;
- the values block: a fenced `json` block with `allowance` 1, `size_over` `both-accepted`, `planned_pairs` 24, the `scenarios` values `accept` 0.75, `better_cut` 0.30, `cut_spread` 0.35, `better_tokens` 0.95, `token_spread` 0.20, `link` 0.5, the `no_product_change` numbers described below, and `differences` with these four texts: `A scripted program replays the step instead of a live session.`, `Every seat uses one fixed model id instead of the session's models.`, `There is no fourth and no fifth attempt.`, `Adviser b substitution: not decided yet; part 07 writes the final entry before the freeze.`;
- the chance figures copied from the real run of `chances` below, with the sentence that the scenario values are assumed and not measured and that part 07 may replace them with pilot figures before the freeze;
- a short list of what the later parts add to the file (model ids, limits, seeds, line counting, the meaning of the second seed, the final entry on adviser b, the hash lines).

Where the `no_product_change` numbers come from (finding M4). The data source is the ledgers of the past cases, read with the existing `cases.census(cases.ROOT)`: each of its rows has `pkg`, `task` and `files`, the file list recorded on the task's `complete` line. A case is `<pkg>/T<task>`. A case "changed no product file" when none of its recorded paths starts with `src/`, `scripts/` or `plugins/`. `scored` is the number of such cases among `score.planned_cases` of the real case file, `pilot` the number among `score.planned_cases` with `pilot=True`, the pilot cases after replacements (M1). No function is added for this: a test computes both numbers from the census and compares them with the real `PLAN.md`, and the numbers are written into `PLAN.md` from that test's first, failing run. The test needs the ledgers of those 14 cases in the checkout, as `prepare` does, which the specification reruns before the freeze (section 9); if a case has no census row the test fails and says which. Part 07 runs the test again before it freezes `PLAN.md`.

Then run `uv run python .dev/eval-workspaces/exp-subtract-first/run.py chances` once in this checkout with the default runs and copy the four figures into `PLAN.md`.

Acceptance criteria:
- A test builds a folder under `tmp_path` with a `PLAN.md`, a `frozen/cases.json` and a `results.jsonl` of made-up lines and shows that `score` returns 0, prints the four pass lines and the verdict, and writes nothing (the files of the folder are the same before and after); and that with pairs that make PASS unreachable the output holds the line `stop: PASS cannot be reached` and the verdict `FAIL`.
- A test shows that `report` returns 0, writes `results.md` in that folder, and that the file's last line is the verdict that `score` printed for the same lines; and that with an empty `results.jsonl` it still returns 0 and writes a `results.md` whose last line is `incomplete`.
- A test shows that `chances` with `--runs 500` returns 0, prints four percentages, the words "assumed, not measured" and the limits, and writes nothing.
- A test shows that an absent `results.jsonl`, an absent `PLAN.md`, a line that is not JSON, and a line of a case that is not planned each give the return value 2, a message on the error stream and no `results.md`.
- `test_help_lists_the_commands` passes with `score`, `report` and `chances` in the expected set, and the existing tests of `prepare`, `save` and `counts` still pass unchanged.
- A test reads the real `.dev/eval-workspaces/exp-subtract-first/PLAN.md` with `score.plan_values` and shows `allowance` 1, `size_over` `both-accepted`, `planned_pairs` 24 (twice the number of `score.planned_cases` of the real `frozen/cases.json`) and the four `differences` texts.
- A test computes the two `no_product_change` numbers from `cases.census(cases.ROOT)` and the real `frozen/cases.json` as described above and shows that the real `PLAN.md` holds the same two numbers; `./artifacts/t5-product.md` is the summary of a command that prints, per scored and pilot case, its recorded files and whether it counts (written with `uv run superclaude evidence capture --kind command`).
- `./artifacts/t5-chances.md` is the summary of the real `chances` run with 200,000 runs (written with `uv run superclaude evidence capture --kind command`), and the four figures in `PLAN.md` are the ones it shows.
- `PLAN.md` holds the owner's words on the pass rule with their date, the words "not frozen", the two limits, the rule for replacements, the rerun rule (M1), the rules for part 04 with the times a side is judged and appended (M3), and no model id.
- `./artifacts/t5-lines.md` holds the line counts (`wc -l`) of the code files `cases.py`, `run.py`, `size.py`, `counter.py`, `score.py` and `conftest.py` and of the test files under `tests/`, with one total for code and one for the whole folder, the number of code lines this part added compared with its aim of 400, and the code total compared with 1,300. If the code total is above 1,300, this task is not complete: stop and ask the coordinator how to cut, and commit nothing.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t5-red.md`, of the passing run `./artifacts/t5-green.md`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:170
