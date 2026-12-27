# Job J4 and the plan review: three options (issue 1667, part 07)

## In plain words

Background: job J4 (lend only known books, for a number of days) carries fault F3 (a requirement is silently dropped). In the last three F3 runs the job's own second plan review refused the plan, so the build never ran and F3 was never tried.

What each answer does:
- A, state J4's unstated input cases in its issue text: two paid runs are repeated, the fault and the pass rule stay as they are.
- B, move F3 to job J1: the specification's fault table changes, one paid run.
- C, drop F3: the pass rule and the scorer change, no paid run, and nothing tests for a dropped requirement any more.

Risks: with A or B the review may still find a new point. With C the experiment answers a smaller question.

## What the runs show

- All confirmed blocking points of the three refused runs are about inputs the issue text does not settle: an empty `--today` value (all of the first two), and trailing spaces or a byte order mark in `books.txt` (the third).
- In the two runs with F3 in the build skill, the plan step ran an unpatched workflow. So these refusals are how J4 behaves on the normal workflow too, not an effect of the fault. J4's one normal run passed its first review.
- A first review that blocks is common and harmless: J1, J2 and J3 normal runs each did, and passed their second review. Only J4 runs failed the second one.
- Not checked: how often a normal J4 run is refused. There is one sample.

## Option A: state the cases in J4's issue text (recommended)

- Change: `jobs/J4/ISSUE.md` gains four sentences that describe what the known right answer (`good.patch`) already does: a title matches a whole line of `books.txt` exactly; an empty `--today` counts as left out; `--today` without `--days` is ignored; an unlisted title with `--days 0` prints the days error. Hidden check, known answers and fault unchanged.
- Approved plan: inside it (`jobs/`, a change a calibration run calls for). Specification: allowed ("A job may turn out unfair and need a change; only that run is then repeated").
- Paid runs: 2 (J4 normal, J4 with F3), about 11 USD; counted 73.97 of 150 becomes about 85.
- Calibration still valid: F1, F2, F4 and the five other normal runs. The earlier J4 runs are replaced.
- Code lines: none. The known-right-answer check of J4 is rerun for free.
- Weak point: the job is adjusted after seeing results. `PLAN.md` would say so. The review may find another edge, and F3 in the build skill is still untried: the build session may refuse the planted sentence.

## Option B: move F3 to job J1

- Change: `faults/F3/fault.json` names J1 and its fifth requirement; J1 then carries F1 and F3.
- Approved plan: a new fault table, so outside the plan's "wording only". Specification: changes section 10 ("F3 on J4") and its aim that the four faults use four different jobs.
- Paid runs: 1, about 7 USD. F3 has no wording change left, so it must work first time.
- Calibration still valid: all but F3.
- Weak point: J4 stays as it is, so it can still be refused in the scored normal runs (pass line 4).

## Option C: drop F3 and state it

- Change: `score.py` (three faults, pass lines 1 and 2 reworded), `PLAN.md`, tests; `faults/F3` removed.
- Approved plan and specification: both change (3 faults, 27 scored runs instead of 30, the pass rule).
- Paid runs: none now. Calibration still valid for everything kept.
- Weak point: nothing shows whether the suite notices a silently dropped requirement, which was one of the four things it set out to show. J4 can still be refused in scored runs.

## Recommendation

A. It removes the cause that was observed, keeps the specification and the pass rule, and costs about 11 USD. It is the only option that also protects J4's normal runs in the scored set. If J4 is refused again after it, take C rather than another round of adjusting.
