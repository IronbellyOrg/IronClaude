```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 85
citations_revalidated: 85
citations_dropped: 2
citations_inferred: 2
citation_budget_policy: full_reread   # 85 > 20 would allow sampling; the validator re-Read every citation
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): issue 771 follow-up plan

Plan: .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/TASK-WF-issue771FollowUp-20261203-121409.md
Spec: .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/source.md
Full merged verdict with evidence and fixes: adversarial/merged-output.md (the findings below are its index).

**Verdict: FAIL.** Seven Blocking findings, nine Medium, two Notes. `status: partial` because the evidence validator dropped 2 of 85 citations (both in M11, now corrected in merged-output.md) and because the invariant gate was accepted with two HIGH items open (R1, R2).

## How this verdict was reached

- Tier 2 (rule 4: three domains, code, tests and docs; also the table-wide pre-filter `coverage_degraded: parsed-sparse`: 10 inferred rows, 0 labeled IDs).
- Reviewers: reviewer 1 (analyzer, opus class, calibrated 0.88) and reviewer 2 (qa, haiku class, calibrated 0.80). The executor class (sonnet) was excluded from the pool, so the ensemble has 2 reviewers (the N=2 floor). Reviewer 2's self-report named a different model family than its pinned alias: `identity_mismatch_suspected: true`.
- Adversarial merge: 2 rounds plus invariant probe; convergence 0.94 (threshold 0.80); base variant: reviewer 1 (0.915 against 0.704).
- Calibrator class (sonnet) differs from both reviewer classes: `calibrator_diversity: full`. `t2_vendor_diversity: single` (all Anthropic aliases).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "at level full-submit the guard allows a push only to the branch that was recorded for the launch" | source.md:5 | mapped (Tasks 1, 3) |
| INF-002 | "denies forced staging of ignored files" | source.md:5 | mapped, bypassable (M3, M4) |
| INF-003 | "no change to levels worktree and full" | source.md:5 | mapped |
| INF-004 | "a full-submit record without a branch must fail closed to denying the push" | source.md:12 | mapped (M6 fixes the acceptance wording) |
| INF-005 | "keep the one-word record readable by older guard copies where possible" | source.md:12 | mapped (M9, M10) |
| INF-006 | "the guard stays a bash hook with no new dependency" | source.md:12 | mapped |
| INF-007 | "edit src/ and tests/ and docs only, never stage .claude/ paths; no upstream; UV only" | source.md:12 | mapped (M2: plugins mirror needs an explicit allowance) |
| INF-008 | "Out of scope: an allowlist of staged paths beyond denying git add -f/--force, any change to SUBMIT_AUTHORIZED, R38 wording" | source.md:12 | mapped (R1, R2 rest on it) |
| INF-009 | "coordinator duty H7/H8 ... starts the agent with `pending --level <level>`" | source.md:9 | mapped (Task 4) |
| INF-010 | "designs docs/designs/sc-issue-launch-level-hook.md and sc-issue-claim-pipeline-flag.md name the one-word record" | source.md:10 | partial (M11, M12) |

Two requirement-bearing spans were missing from the matrix (source.md:7, source.md:14): M18. `coverage_pct_union` = 10 of 10 mapped, 3 with gaps (INF-002, INF-007, INF-010).

## Findings index

| Id | Grade | Task | Headline |
|---|---|---|---|
| M1 | Blocking (Missing) | 3 | Task 3's `tests/hooks` run needs the two new message rows in the design table, which Task 4 adds later |
| M2 | Blocking (Missing) | 2, 3 | Tracked plugin copies of both hooks must stay identical and executable; the scope rule forbids touching them; `tests/cli` not in any acceptance command |
| M3 | Blocking (Safety) | 3(c) | `git add --f` and `--forc` stage ignored files; the check must match any prefix of `--force` |
| M4 | Blocking (Safety) | 3(c) | `find -exec git add -f` and `git rebase -x "git add -f"` bypass a table-only check |
| M5 | Blocking (Missing) | 3 | Existing worker test runs branchless `pending --level full-submit` and expects a one-word record |
| M6 | Blocking (Decision) | 3 | "Every push by LL-PUSH-BRANCH" is false; non-canonical and protected pushes keep their own message; class order |
| M7 | Blocking (Decision), by ruling, 55% | 1-3 | Branch rule accepts `issue..9` while Task 1 acceptance refuses it |
| M8 | Medium | 3(d) | Grid-oracle FS binding and allowed-push rows need a branch-bound record |
| M9 | Medium | 2, 3 | No older-hook compatibility test (guard and identity hook) |
| M10 | Medium | 2 | Older identity hook rejects the two-line record; no version check |
| M11 | Medium | 4 | Named limits to state: script push, L2 gives no backstop, destination-only binding |
| M12 | Medium | 1, 4 | More places say the record is one word |
| M13 | Medium | 2 | The shared read LIMIT must not be lowered |
| M14 | Medium | 3(a) | Read bound must be 221 (record is at most 220) |
| M15 | Medium | 2, 3 | One exact record format and shared fixture set for both hooks |
| M16 | Medium | 1-3 | Branch rule must forbid a leading `refs/` or `heads/` |
| M17 | Note | 1 | 200-character cap versus the handoff's 255 |
| M18 | Note | matrix | Two source spans missing from the matrix |

## Accepted residual limits (owner decision)

- R1 (HIGH, unaddressed): editing `.gitignore` or `.git/info/exclude` and then running plain `git add .env` is not blocked.
- R2 (HIGH, unaddressed): `git apply --index`, `git checkout <commit> -- path`, `git read-tree`, `git restore --staged --source` stay allowed.
Source.md:12 puts a staged-path allowlist out of scope, so these are accepted limits to name in the design doc, not plan defects. They stay in `unaddressed_invariants`.

## Unresolved conflict

M7 (`..` in the branch rule): reviewer 1 held Medium, reviewer 2 held Blocking (Decision); ruled Blocking by the rubric text at 55 percent confidence. If it is regraded Medium the verdict stays FAIL.

## Grounding gaps and evidence notes

- citations_dropped = 2: `launch-level-pre-push.sh:37-39` and `:164-171` did not support "never reads the session record". Replaced by `:19`, `:29-44` and an [INFERRED] tag on that absence claim in merged-output.md.
- Doubtful, kept: tests/hooks/test_launch_level_guard.py:891-903 (the claim rests on :36 and :89-99); M16's plan lines 46 and 61 show where cases go, not the rule (plan line 22).
- Not run: git and tests (neither reviewer ran them; M3 relies on the first-pass scratch run).

## Inferred-claim audit

citations_inferred 2 of 85: below the WARN threshold.

## Recommendations

### Recommendation R-001: Repair the plan for M1-M7 (Blocking) before `/sc:implement`
Task 3 absorbs M1, M3, M4, M5, M6; Tasks 2 and 3 absorb M2; Constraints and Task 1-3 absorb M7. Verify by re-running `/sc:reflect --mode pre` on the repaired plan and reading zero Blocking findings.

### Recommendation R-002: Add M8-M16 only through the surgical repair when they touch a task already being edited
They never fail the review; they are listed under follow-up candidates.

### Recommendation R-003: Owner decision on R1 and R2
Accept them as named limits in the design doc (recommended), or widen the scope to a staged-path allowlist in a separate issue.
