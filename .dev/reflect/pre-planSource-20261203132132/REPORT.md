```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 192
citations_revalidated: 190
citations_dropped: 2
citations_inferred: 3
citation_budget_policy: sampled
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 190` of 192.
> - `citations_dropped: 2` (both only partly weak, the findings they support still hold, see below).
> - `citations_dropped_extrapolated: 2`.

# Reflect pre-execution review: issue 753 plan (TASK-WF-planSource-20261203-131231)

**Verdict: FAIL.** 5 blocking findings, 13 Medium, 14 Notes. Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-753/.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md`.

How it was reviewed: Tier 1 grounded card (C 0.80, coverage below the 0.90 floor, so Tier 2), three reviewers on three model classes (analyzer, qa, refactorer; cards calibrated blind at 0.78, 0.87, 0.85), adversarial merge in Mode A at standard depth (two rounds plus an invariant probe, convergence 1.0, base card 3), then the evidence validator over 192 citations. Input files were re-hashed at the end: all 36 match `artifacts/input-snapshot.yaml` (no drift). Merged findings: `adversarial/merged-verdict.yaml`.

## Deviations (blocking only; the full list is in merged-verdict.yaml)

### Deviation D-001 (F-01): Blocking (Decision): role-read failure kinds fall outside the closed set
- **Location:** plan:103, plan:105, plan:146; code `github.py:489-507`, `cycle.py:756-767`
- **Evidence:** `classify` returns `timeout`, `transient`, `scope_missing`; none is in the eight-word closed set (plan:25), and `audit.line` rejects it (plan:73). `_locked_body` catches only `_Stop`, so the cycle would crash.
- **Classification:** Drift. **Fix task:** 5 (one mapping table onto the closed words, a test over every Reply kind, correct plan:146).

### Deviation D-002 (F-02): Blocking (Decision): no header path, the 120 s wait cannot be read
- **Location:** plan:87, plan:88, plan:111, plan:195; code `github.py:517-535`, `github.py:743-745`
- **Evidence:** headers are read only when `--include` is in argv; `_rest_read` passes no `include_headers`; `rate_limit_wait` returns the 3600 s clamp.
- **Classification:** Drift. **Fix task:** 4 (then 5). Whether `gh api --include` combines with `--jq` is UNVERIFIED and needs one recorded reply.

### Deviation D-003 (R2-02 = R3-01): Blocking (Missing): verb output keys differ from FR-024
- **Location:** plan:140, plan:156 against `merged:405-412`
- **Classification:** Drift. **Fix task:** 7 and 8 (FR-024 key names, `verb_snapshot` note, AC-024.1 and AC-024.2 checks; `failed` becomes `cannot_list`). Two citations for this finding were partly weak: the range should be `merged:405-412` and the R-5 point rests on `spec:273` and `spec:416`, not `spec:408`.

### Deviation D-004 (R2-03): Blocking (Decision): invalid-id parity rows cannot pass through claim-status or the mover
- **Location:** plan:125, plan:268, plan:272; code `github.py:657-660`, `github.py:852-855`, `predicates.py:401`
- **Classification:** Drift. **Fix task:** 15 and 6 (test those rows through typed inputs to `approval_of` and `verdict`; never loosen the id check at the trust boundary).

### Deviation D-005 (R2-08 = F-17): Blocking (Missing): status output never shows the roster warning
- **Location:** `cycle.py:1953-1966`, `cli.py:216-219`; plan:186-197
- **Classification:** Drift. **Fix task:** 10 (add the latest roster warning to `status_report` with tests for an outage, a recovery and a cycle with no candidate).

## Medium findings (follow-up candidates, never repaired in a fix pass)
F-03 (test_no_text.py key copy), F-04 (Task 8 needs Task 7), F-07 (no clock for the 60 s budget), F-09 (stale doc lines), R1-01 (unreadable roster at retry re-check, latent while `launch.AUTO_RETRY_ALLOWED` is False), R1-04, R2-01, R2-04, R2-05, R2-06, R2-07 with F-10, R3-02, INV-005. Details and fixes are in `adversarial/merged-verdict.yaml`.

## Citations dropped by the evidence validator
- `merged:405-411` (R2-02 = R3-01): partial, AC-024.2 is at `merged:412`. Claim supported.
- `spec:408` (R2-02 = R3-01): weak, the support is `spec:416` and `spec:273`. Claim supported.

## Grounding Gaps
None.

## Inferred-claim audit
- `citations_inferred: 3` (the `gh api --include` with `--jq` behaviour; whether card 1's F-02 reading of T-FAIL is broader than the spec text; the unscored findings F-12 to F-20 taken from T1).
- Inferred-fraction: 3 / 192 = 0.02.

## Recommendations

### Recommendation R-001: Regenerate the plan with the five blockers fixed
- **File:** `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md`
- **Change:** Build a new package from the same source plus a revision section listing D-001 to D-005 and the fix task for each; keep Medium findings out of the fix scope except where the same sentence is touched.
- **Verifier:** the Wave 3 gate on the new plan, then a new `/sc:reflect --mode pre` with zero blocking findings.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005
- **Priority:** P0
