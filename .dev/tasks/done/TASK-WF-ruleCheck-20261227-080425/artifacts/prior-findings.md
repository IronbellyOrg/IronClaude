review: 2 of 4

**Verdict: PASS (with notes).** Both earlier blocking findings are fixed. Nothing new is blocking.

## Evidence

The roles are as you assigned them. I could not run `diff` or `grep`, so I checked these lines by reading both files.

**BEFORE (baseline)**
```
< slug: TASK-WF-ruleCheck-20261227-074400
< Only when Task 1 and Task 2 are complete and a fresh run of the tests passes, write `./artifacts/freeze.md`: the time, the sha256 of `./artifacts/pass-rule.md`, `savedsum.py`, `recorderrule.py`, `record.py`, `sessions.py`, their two new test files, and of this plan; and the freeze order as proposed and confirmed by the coordinator: the plan and all pass rules are frozen, each saving's own cases and scorer are frozen before that saving's first scored call. It says what this freeze does not cover: the other five pass rules and the 12 packages' session files, which the part freezes after the eligibility walk.
```

**AFTER (candidate)**
```
> slug: TASK-WF-ruleCheck-20261227-074647
> - (F2) One test where one token kind is more than 3% short while all kinds together are under 3%, and one where one model is more than 3% short while all models together are under 3%; the session fails in both.
> Only when Task 1 and Task 2 are complete and a fresh run of the tests passes, write `./artifacts/freeze.md`: the time, the sha256 of `./artifacts/pass-rule.md`, `savedsum.py`, `recorderrule.py`, `record.py`, `sessions.py`, their two new test files, and of this plan; and the freeze order as proposed and confirmed by the coordinator: the plan and all pass rules are frozen, each saving's own cases and scorer are frozen before that saving's first scored call. It says what this freeze does not cover: the other five pass rules and the 12 packages' session files, which the part freezes after the eligibility walk. (F1) Do not freeze, and report to the coordinator instead, if a session unchanged since the exploration is not `pass`, or if on any of the three F differs from R or a file is refused.
```

## Earlier blocking findings

- **F1 (the plan could freeze faulty code): resolved.** The last sentence of Task 4 now stops the freeze on each case the earlier review named.
- **F2 (no test showed the 3% limit applies to each token kind and model separately): resolved.** The new Task 2 line requires both tests. The existing test helpers accept a model name per reply and several models in the running total.

## The new stop condition

- **Unchanged session that does not pass:** this can be applied. `rule-run.md` holds each result and file hash, and the exploration record lists the original hashes (`exploration.md` lines 16-20).
- **Saved-reply sum differs from the recorder sum, or a file is refused:** this can be applied, but not reliably from the fields Task 3's acceptance criteria require (see N1).
- **Consistency with Task 4's acceptance criteria:** they do not contradict the condition, but none of them checks it (see N2).

## Notes (none blocks)

**N1, Medium.** Task 3 requires only the result, largest shortfall and file hash per session.
- The changed session A could show `fail` without saying whether the two sums differ or a file was refused.
- Task 3's body says "write their results", and Task 2's command output includes both sums and the reasons. An implementer who writes that output in full, or reruns the command, can apply the condition.
- Fix: add "both sums, the reasons and any refused file" to Task 3's second acceptance criterion.

**N2, Medium.** Task 4's acceptance criteria would accept a `freeze.md` written despite the stop condition.
- They also do not say what to record when the freeze is held back.
- Fix: add one criterion saying the condition was checked for each of the three sessions, with the result.

**N3, Note.** A session that has been deleted gives neither sum, so it never stops the freeze. If all three were gone, the freeze would go ahead with no check on real data.

**N4, Note.** In the new test line, "all models together" should say "for the same token kind". Otherwise a test could let through code that adds up across models before applying the limit.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

**Covered:** the changed lines, the two earlier blocking findings, the running-total function in `record.py`, the test helpers and the exploration record. I changed nothing and ran no tests. I did not compute file hashes or recheck the earlier non-blocking findings.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "gives, for each of the three sessions, the result, the largest shortfall per token kind and the file hash", "anchor2": "or if on any of the three F differs from R or a file is refused", "refs": ["Task 3", "Task 4"], "claim": "The fields required in rule-run.md do not show whether the two sums differ or a file was refused, so the stop condition may need a rerun to apply."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "`./artifacts/freeze.md` lists each named file with a sha256 that matches the file on disk.", "refs": ["Task 4"], "claim": "No acceptance criterion checks the stop condition, so a freeze written despite it would be accepted."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "if a session unchanged since the exploration is not `pass`", "refs": ["Task 4"], "claim": "Deleted sessions never stop the freeze, so it could proceed with no check on real data."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "one where one model is more than 3% short while all models together are under 3%", "refs": ["Task 2"], "claim": "The wording does not say the combined figure is per token kind, so a weak test could miss code that adds up across models."}
```
