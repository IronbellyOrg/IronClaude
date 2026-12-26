review: 3 of 4

## In plain words

Background: this is the third review of the plan for part 03 of the issue 1670 experiment (the scorer: the program that reads the recorded runs, says PASS or FAIL and writes the report). The plan was revised to fix three blocking faults from the second review, and all three are fixed, with no new blocking fault and two Medium points.
What each answer does: No answer needed.
Risks: the scorer does not exist yet, so nothing was run. The part of the program that runs and records the two sides (part 04) is built later, and it has to follow the recording rules this plan states for it.

## Evidence block

The changes come from the saved output of `diff -w BASELINE CANDIDATE` in `/tmp/r5-diff.txt`. A search confirmed each quoted AFTER excerpt in the candidate and each quoted BEFORE excerpt in the baseline.

### BEFORE (baseline)

- `6c6`: "slug: TASK-WF-buildPart03OfThe-20261226-034050"
- `27c27`: the line ended at "Part 04 calls them with these arguments."
- `29c29`: the line ended at "a side that has a valid line is never run again."
- `53c53`: "An entry whose `case` is in the `pilot` list changes nothing in the planned list."
- `76a77`, `185a187`, `204a207`, `205a209`, `230a235`: added lines only.
- `188c190`: "every broken run with its reason; every late line; every entry of the case file's `replaced` list"
- `190c192`: "the token totals per side over every line that carries tokens"
- `235c240`: "`pilot` the number among its `pilot` list"
- `248c253`: "the rule for replacements, the rules for part 04, and no model id."

### AFTER (candidate)

- `6c6`: "slug: TASK-WF-buildPart03OfThe-20261226-043628"
- `27c27`: "Departure from the design's step order (M3)"
- `29c29`: "A side is judged and its valid line appended as soon as its pair is final (M3)"
- `53c53`: "With `pilot=True` it returns the pilot list instead (M1)"; "or was the `by` of an earlier entry for either list (M1)"; "A reserve found invalid before it stood in is still recorded as a link"
- `76a77`: "one reserve named for a pilot case and then for a scored case raises"
- `185a187`: "Runs of pairs that did not finish"
- `188c190`: "every superseded line of `lines`, in input order"
- `190c192`: "the token totals per side as two figures (M2)"; "divided by its accepted runs in complete pairs"
- `204a207`: "that A run has its row in the table of runs that did not finish"
- `205a209`: "a side with three broken lines of 10 tokens totals 30"
- `230a235`: "the command `prepare` is never run over the frozen case file once `replaced` holds an entry"
- `235c240`: "`pilot` the number among `score.planned_cases` with `pilot=True`"
- `248c253`: "the rerun rule (M1), the rules for part 04 with the times a side is judged and appended (M3)"

## Prior blocking findings

Words used here: a "pilot case" is one of the two trial cases that are never scored. A "reserve" is a spare case that replaces an invalid one. A "superseded" line is a recorded run marked as replaced. A "half" pair has one finished side and one side that has not finished.

### M1 (replaced pilot cases were not followed): resolved

- Replacements now apply to both lists. The text says "With `pilot=True` it returns the pilot list instead".
- A reserve cannot be used twice across the two lists: "or was the `by` of an earlier entry for either list".
- A reserve found invalid before it stood in "is still recorded as a link".
- The tests cover a chain of two links on a pilot case, and one reserve named for both a pilot and a scored case.
- The pilot count is now taken "with `pilot=True`", which means after replacements.
- The rerun rule says "the command `prepare` is never run over the frozen case file once `replaced` holds an entry". It also says what happens if the count test fails after the freeze. The plan file for the experiment (`PLAN.md`) must hold this rule.
- The rule can be carried out: `prepare` takes the target folder as an argument and writes only there (`.dev/eval-workspaces/exp-subtract-first/run.py:37` and `:65-73`).

### M2 (broken runs vanished from the report after a pair was run again): resolved

- The report now lists "every superseded line of `lines`, in input order", with case, side, repeat, state and reason. Unreadable values print as `not recorded`. The unchanged end of that line supplies `none` for an empty list.
- Token totals are "two figures", counted lines and superseded lines. Each line is counted once. A malformed superseded value adds nothing.
- Tokens per accepted result uses only lines that are not superseded. Superseded lines still stay out of the pass rule.
- The three tests the fix asked for are there, including "a side with three broken lines of 10 tokens totals 30".

### M3 (a finished run outside a complete pair could be lost): resolved

- The finished side of a half pair gets a full row in a table headed "Runs of pairs that did not finish", marked as counting in no pass line.
- The new test uses the stop state the finding named. I checked its sum: 16 possible wins gives 384 against 391, so the word is FAIL, as the test says.
- The rules for part 04 now say when a side is judged and recorded, and where a finished run waits (outside `results.jsonl`, the file of recorded runs).
- The change in step order against the design is named. "Accepted runs" now means those in complete pairs.

## New findings

### Medium: judging a side at the end of a run can come before both sides are final

- origin=changed, line 29 of the candidate.
- The candidate says: "When the run ends for any reason, every finished side still held is judged and its line appended before `report` runs."
- The specification (`merged-requirements.md:298`) and the design (`design-spec.md:127`) say the table linking the random codes to sides is read only "after both runs of a pair are final". The plan names one departure from the design's step order, but not this one.
- Consequence: if a run is stopped between the two sides and later resumed, one side is linked to its result before the other side has run.
- Why it is not blocking: the judge still sees only the random code and no pass line changes. It matters only if a stopped pair is not treated as final, or the run is resumed. The second review also asked for this exact rule, so that no paid run is lost.
- Fix: name this departure next to the other one in line 27.

### Medium: the test-evidence command still names the old plan package

- origin=unchanged, line 31. It depends on changed line 6, "slug: TASK-WF-buildPart03OfThe-20261226-043628".
- Line 31 still passes `--owner TASK-WF-buildPart03OfThe-20261226-034050`, which is the archived package.
- Consequence: the full raw test output is filed under the old package's name in `.dev/evidence/` (`src/superclaude/cli/evidence/spool.py:132`). The tests and their summaries still work.
- Fix: replace the id with `TASK-WF-buildPart03OfThe-20261226-043628`.

## Follow-up candidates

- Medium: judging at the end of a run can come before both sides are final (line 29).
- Medium: stale owner id in the evidence command (line 31).

## What I covered

- I read the saved diff, the whole candidate and the second review report.
- I checked the changed hunks against the request, the part files 03, 06, 07 and 08, the relevant sections of the specification and design, `run.py`, `cases.py`, `frozen/cases.json`, and the evidence command's owner handling.
- I did not run any code or `diff`, did not check the sha256 values, and did not read the whole baseline (only the excerpts searched above).
- As instructed, I did not report or re-grade M4 to M9 of the second review.

verdict: PASS

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

(The 2 are the Medium findings above.)

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "When the run ends for any reason, every finished side still held is judged and its line appended before `report` runs.", "refs": ["FR-14"], "claim": "Medium: a run stopped between the two sides can link one side to its result before both runs of the pair are final, and the plan does not name this departure."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-buildPart03OfThe-20261226-034050 -- <the command>", "refs": [], "claim": "Medium: the raw test output is filed under the archived package's name because the evidence command still carries the old package id."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
```