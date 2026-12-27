# Part 03 of issue 1668: draw the cases, then write the verdict script

**Delivers**
- A repeatable draw of 40 commits that never looks at severity: at least 10 with a review arriving after today's ready moment, at most 2 per pull request. Pull requests 1596, 1601 and 1607 are extra rows that count toward no pass line.
- A separate list of every review that started and did not answer within 24 hours, including commits today's flow never released.
- Before the script is written, a printed check: does the draw hold at least 5 mistakes of today's behaviour and 10 late reviews? If not, the coordinator is told the pass rule cannot be met as written.
- The script: saved facts about one commit in, one of "passed", "checking" or "action required" out, naming each open item. A new push or a restarted check returns to "checking". It is written against made-up examples only.

**Acceptance checks**
- The draw gives the same list when run again.
- The script reads no event dated after the moment it judges, makes no network call and writes nothing to GitHub.
- No live command uses it.

**Failing-first tests**
- Changing a severity does not change the draw.
- An unanswered review gives "checking"; after 20 minutes it gives "passed" with the review named.
- An answer exactly at the limit counts first.
- A new push turns "passed" back to "checking".
- A known unanswered Medium finding gives "action required".
- The script never passes before today's ready moment on made-up histories.

**Needs first:** part 02 passed the early stop.
**Parallel:** yes, with parts 04 and 05.
**Estimate:** 8 hours (not measured).
