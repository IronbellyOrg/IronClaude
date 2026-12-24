review: 3 of 4

## Evidence (candidate line numbers)

**M1: checks that could not be met**
- BEFORE (baseline line 53): quiet tests after a plain name had to cover "the five empty literals; each reference form, also inside a code span", and "The `is` rule and each exemption has a test that fails when it is removed."
- AFTER (line 55): both sets of cases are gone from Task 1. Removal tests remain for the "is" rule, the list rule and the grouped-number rule.
- AFTER (line 80): Task 2 tests "each of the five empty literals" and each reference form (values that point somewhere else, such as a variable), also inside a code span, with quoted or underscore-joined names.
- AFTER (line 82): the empty-literal and reference-form exemptions each need a test that fails when the exemption is removed.

**M2: ordinary prose after a closing mark was read as a value**
- BEFORE (baseline): there was no rule for a quote or backtick that closes a span opened before the name.
- AFTER (line 39): no value is read there when the same mark is already open before the name and the mark is followed by a space or punctuation.
- AFTER (line 55): Task 1 needs a quiet test for this shape.

## Decisions

- **M1 (unmeetable checks): resolved.** The existing pattern (`comment_scan.py` lines 26-29) does not match a name followed by a quote, or a name joined by an underscore. The moved cases can therefore stay quiet, and removing an exemption makes their tests fail. The three removal tests left in Task 1 can also be met.
- **M2 (newly refused prose): resolved.** In "`token=` then prose", the second backtick is followed by a space, so no value is read. If the mark ends the line instead, there is no closing mark and only a one-character run, which is too short to report.

## New findings on the changed lines

| Id | Grade | What is wrong | Where |
|---|---|---|---|
| M9 | Medium | The new rule does not say how to tell that a mark is "already open". If an apostrophe counts, as in "Bob's password:" followed by a single-quoted value starting with punctuation, the added check reads no value. A password with an early comma then gets through, as it does today, and Task 4's list of misses does not mention it. A fix is to ignore apostrophes inside words and add one catching test. | line 39, lines 110 |
| N5 | Note | The "(M1)" and "(M2)" tags in the plan mean this review round's findings. `source.md` uses the same codes for the first plan's faults. | lines 39, 55, 80, 82 |

I reviewed only the changed lines and the two earlier blocking findings, relied on the supplied diff for what changed, and ran nothing.

**Verdict: PASS (with notes).** No blocking finding is open.

## Findings block

```findings-v1
{"prior":"M1","status":"resolved"}
{"prior":"M2","status":"resolved"}
{"id":"M9","severity":"Medium","blocking":false,"category":"wrong-outcome","anchor":"TASK-WF-issueSummary-20261224-202441.md:39","refs":["TASK-WF-issueSummary-20261224-202441.md:110","comment_scan.py:26-29"],"claim":"The rule does not define an already-open mark; if a word apostrophe counts, a single-quoted password starting with punctuation is not read, and Task 4 does not list that miss."}
{"id":"N5","severity":"Note","blocking":false,"category":"form","anchor":"TASK-WF-issueSummary-20261224-202441.md:55","refs":["source.md:61-62"],"claim":"The plan's M1 and M2 tags refer to different faults than M1 and M2 in source.md."}
```
