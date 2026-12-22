review: 3 of 4

# Re-review 3 of 4: TASK-WF-designSpec-20261222-082806 (candidate) against baseline TASK-WF-designSpec-20261222-074708

Reviewer: reflect-reviewer (read-only), report saved verbatim in substance by the coordinator. Candidate sha256 e47fbfce83e3c595894c846a2c64a93229447f7a01a64c69805ba69ae230c9cf; baseline sha256 3acb2e4fc0b573e9f34580ce080126a46852c288ade00140b54c2bae644e6582; prior report sha256 9747b848d67fb4fccdcf61abc5b627d226b7c35a8b2b077f1dd209fb3c5d36b9.

## Step 1: Evidence block (coordinator's `diff -w`)

BEFORE (baseline):
- Line 6: `slug: TASK-WF-designSpec-20261222-074708`
- Line 74: the Task 3 chain-test paragraph, unchanged except the parenthetical `(result `run: true`),`.
- Line 95: `- The claim guidance makes the orchestrator write, for each other repository named on a `Cross-repository:` line, one split file with the stated first line, ...`

AFTER (candidate):
- Line 6: `slug: TASK-WF-designSpec-20261222-082806`
- Line 74: the parenthetical now reads `(result `run: true`; `_script` passes no `--home` or `--jq`, so import `World` from `tests/skills/test_issue_estimate_preflight.py`, call `hook()`, `jq()` and `user()` on `World(tmp_path / "fake")` for the fake home, guard hook, jq copy and agent copy, and pass its `--home` and `--jq` to `_script`; the wrong-root test passes them too, because the hook check comes first; these added test lines count in the line budget of Constraints),`.
- Line 95: `- The claim guidance makes the orchestrator write, for each `Cross-repository:` line whose `linked:` value is `none` or `pending` and whose target is eligible (not forbidden, not the origin repository, not `.` or `..`), one split file with the stated first line, a `cross-repo handoff unwritten: <reason>` warning (never a stop) for each ineligible target and no file for an already linked one, ...`

## Step 2: Prior blocker re-check

### B-02 (line 74, chain test and `run: true`): resolved

`World` exists at tests/skills/test_issue_estimate_preflight.py:34; `hook()` (line 50), `jq()` (line 55) and `user()` (line 60) are real and build the executable guard hook, the jq stub and the user agent copy; `World(tmp_path / "fake")` works on a path that does not exist yet. `_script` at tests/skills/test_issue_estimate_claim_wiring.py:327 forwards every argument, and `--home` and `--jq` are real preflight flags (`estimate_lookup.py` lines 1966 and 1967). The hook and jq check comes first in `estimate_lookup.py:1854-1855`, so the statement about the wrong-root test is accurate. The budget sentence matches Constraints line 27.

### B-01 (line 95, split file for each named repository): resolved

Line 95 now agrees with line 90 and the spec (lines 129 and 222): one file for an eligible `none` or `pending` target, a warning (never a stop) for an ineligible target, no file for an already linked target. The criterion can now pass in all three cases.

## Findings

### F1 (MINOR label, Medium in substance, non-blocking, origin=changed): line 95's eligibility list leaves out the character-check refusal

Line 95 defines eligible as "not forbidden, not the origin repository, not `.` or `..`". Constraints line 25, spec line 222 and the name rule in line 90 also refuse a name with a character outside `[A-Za-z0-9._-]`, with a warning. Read alone, line 95 would treat a bad-character target as eligible. The implementer follows line 90 and the line 92 pin ("its character check"), so the wrong behaviour is not built; no named decision rests on line 95's list. Medium.

## Follow-up candidates

- Medium, origin=changed: add "and whose name passes the character check" to the eligible list in line 95.
- Note: the mock-heavy chain test now imports `World` and passes flags; the 200-line budget has a documented drop order (Constraints line 27), so no change is needed, but Task 3 is the likeliest place to hit it.

No blocking finding is open. The slug change at line 6 is a mechanical rename. No other changed hunk exists.

## Verdict

PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

Coverage: changed hunks at lines 6, 74 and 95; Tasks 1 to 4 and Constraints as context; tests/skills/test_issue_estimate_preflight.py (`World`); tests/skills/test_issue_estimate_claim_wiring.py (`_script`, imports); tests/skills/test_issue_estimate_apply.py (`_write_env`); src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py (`preflight`, parser flags); source.md lines 77 to 86, 128 to 129, 214 to 225. The reviewer did not read the PRIOR report text; the blockers were taken from the brief.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "whose target is eligible (not forbidden, not the origin repository, not `.` or `..`)", "refs": ["Constraints line 25 (name rule)", "source.md:222"], "claim": "The eligibility list in the claim acceptance check omits the character-check refusal, so a bad-character target reads as eligible there although Task 4 and the spec refuse it with a warning."}
{"prior": "B-01", "status": "resolved"}
{"prior": "B-02", "status": "resolved"}
```
