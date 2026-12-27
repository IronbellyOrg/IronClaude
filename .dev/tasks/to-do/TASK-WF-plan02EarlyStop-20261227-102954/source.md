# Part 02 of issue 1668: replay today's behaviour and apply the early stop

**Delivers**
- The history of each commit as one time-ordered list of events (pushes, checks, reviews, comments, replies).
- For each commit, the moment today's flow would have marked it ready, using the real release function (`final_release_decision`), imported and unchanged.
- A size estimate from 10 pull requests first, then the count over every usable commit of the last eight weeks: commits where today's behaviour said ready while an Augment or Codex review was unanswered, and that review later reported a finding of Medium severity or higher. Greptile never counts.
- **Early stop:** fewer than 5 such commits means the experiment ends here. The result file says FAIL, and no new script is built.

**Acceptance checks**
- The count is written down before any script of the experiment's two answers is built.
- Every counted commit links its evidence; every commit left out has a counted reason.
- Every counted commit became ready at least 24 hours before collection.
- Printed for information only: the count using only explicit severity labels, how many findings arrived early enough for the new script to catch, how many today's later re-draft check would have caught, and how many merged first.
- On an early stop, the result file also gives tokens, wall time, every failed or left-out run, and every pass-rule line marked not measured.

**Failing-first tests**
- A review that answers long after the wait does not move the ready moment.
- A Greptile finding is ignored.
- An event after the moment being judged is invisible.
- A force push uses the push time, not the commit date.
- A count of 4 gives FAIL; 5 continues.

**Needs first:** part 01.
**Parallel:** no. It decides whether parts 03 to 06 happen.
**Estimate:** 8 hours (not measured).
