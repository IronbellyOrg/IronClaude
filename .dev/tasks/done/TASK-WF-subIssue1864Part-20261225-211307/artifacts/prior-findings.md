review: 2 of 4

## Step 1: evidence block

This comes from the coordinator's `diff -w` output (hunks `6c6`, `97,98c97,98`, `102c102`, `104c104,105`), checked against both files. Long lines are shortened.

BEFORE (baseline)
```
< slug: TASK-WF-subIssue1864Part-20261225-190900
< - `index_hits(finding, issues)`: the numbers of the issues whose `index_line` shares at least 2 words (by `words`) with `finding["text"]`. ...
< - `known_match(pairs, issues)`: ... A pair is found when the number is in `shortlist(finding, issues)` or in `index_hits(finding, issues)`. ...
< - When one of the five expected issues is removed from the issue list, `passed` is false and `missing` holds that finding's `id`.
< - A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words with the finding is found through `index_hits`, and the test asserts that ...
```

AFTER (candidate)
```
> slug: TASK-WF-subIssue1864Part-20261225-210849
> - `index_hits(finding, issues)`: the numbers of the issues whose title shares at least 2 words of 5 or more characters (by `words`) with `finding["text"]`; the number and the state of the index line do not count. ...
> - `known_match(pairs, issues)`: ... A pair is found when the number equals the `number` of an entry of `shortlist(finding, issues)` or is in `index_hits(finding, issues)`. ...
> - When the finding of one of the five pairs is replaced by a finding whose issue stays in the list but lies outside its shortlist of 5, and the issue's title shares with that finding exactly one word of 5 or more characters and at least 2 words of 3 or 4 characters (...)
> - A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words of 5 or more characters with the finding is not in `missing` of `known_match` for that pair, and the test asserts that no shortlist entry has that number.
> - A pair whose issue shares words with the finding only in its body, so that `index_hits` does not return it, is not in `missing` of `known_match` for that pair: the test also asserts that a shortlist entry has that number and that `index_hits` does not hold it.
```

## Prior blocking findings

**M1 (the index search matched almost anything): resolved.** Only title words of 5 or more characters now count. The new failing case (candidate line 102) catches each of these wrong builds:
- one that reads the whole index line, because `closed` and the 5-digit number would count;
- one that counts title words of 3 or more characters;
- one that says "found" whenever the issue number is in the list.

**M2 (a number was compared with a list of dictionaries): resolved.** Line 98 now compares with each entry's `number`. The new criterion on line 105 fails the old comparison: the shortlist half would be false, the index does not return the issue, so the finding would land in `missing`.

**Can the changed criteria all be met at once?** Yes. One correct build and one made-up issue set of at least 12 issues can satisfy lines 101 to 105. The issue used for the failing case needs a 5-digit number and state `CLOSED`. Five other issues sharing more words push it out of the shortlist. The changed lines contradict nothing else in the plan.

## Findings

No blocking finding.

## Follow-up candidates

**F1 (Medium, origin=changed): the 5-character limit is not fully pinned by a test.** Line 102 lets the test writer pick 3-character words for the two short shared words. A build that counts words of 4 or more characters would then pass every criterion, although line 97 says 5. Lines 104 and 105 do not catch it either. This stays non-blocking because it goes wrong only if the implementer both builds the wrong limit and picks 3-character test words. Fix: in line 102, change "words of 3 or 4 characters" to "words of exactly 4 characters".

## Coverage

I covered the four changed hunks, the two prior blocking findings, and the lines they depend on (55, 76 to 78, 101, 103). I also read the source, the work order, the prior report, the baseline and the candidate. As instructed, I did not recheck the prior Medium findings or the note. I ran no commands or tests, and did not open the revision log or `plan.diff`.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "exactly one word of 5 or more characters and at least 2 words of 3 or 4 characters", "anchor2": "whose title shares at least 2 words of 5 or more characters", "refs": ["candidate:97", "candidate:102"], "claim": "A build that counts title words of 4 or more characters passes every criterion if the test uses 3-character short words, although the plan requires 5."}
```
