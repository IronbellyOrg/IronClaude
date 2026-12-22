# Reflect report: pre-execution review of TASK-WF-designSpec-20261222-021435

```yaml
contract_version: 1.9.0
status: partial          # forced: the evidence validator dropped 1 citation
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # mean of the two calibrated reviewer cards (0.84, 0.80)
citations_total: 56
citations_revalidated: 56
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this reviews the 13-task plan that applies the owner's complexity- and status-dependent approved-plan rule to /sc:recommend (issue 1101), against its design spec. Two reviewers (a Sonnet card and a Haiku card) read the plan, a blind calibrator re-graded their cards, and an adversarial debate merged them into one verdict.
What each answer does: No answer needed. The verdict is approve-with-changes; the plan repair step (surgical route) fixes the three blocking findings on a copy before anything is implemented.
Risks: if the three blocking findings are not repaired, Task 11 and Task 1 would each fail a test that already exists (two pinned-sentence tests, one pinned-line hash test and one route-floor test), and the implement run would stall on its own acceptance checks.

## Verdict

approve-with-changes (merge method adversarial, convergence 0.9444, base reviewer-1 card). Reviewer 2's `reject` was not kept: every blocker is a local text fix to one task. Full text: `.dev/reflect/pre-designSpec-20261222021955/adversarial/merged-verdict.md` (machine copy: `adversarial/merged-verdict.yaml`).

Finding counts: blocking 3, label_high 1 (R1-F1 CRITICAL), medium 2 (R1-F3, R2-F2), note 3 (R1-F4, R1-F5, R2-F3).

### Blocking

1. **R1-F1 (CRITICAL, Regression).** Task 11 rewrites the `create.md:86` sentence that `tests/skills/test_issue_protocol.py:2880-2884` pins as `PROPOSED_SENTENCE`; two tests fail and no task updates the pin. Fix: Task 11 lists that test file and updates `PROPOSED_SENTENCE` byte for byte.
2. **R1-F2 (MAJOR, Regression).** Task 11 edits `claim.md:108`, which `test_stage_text_is_unchanged` pins whole-line by sha256. Fix: leave line 108 byte-identical and add one indented line under Wave 5 step 1; FR-9 reads "line 108 is byte-unchanged".
3. **R2-F1 (MAJOR, Regression).** Task 1's guard sends a bug with an unreadable complexity to the floor, while `tests/issue_pipeline/test_route_floor.py:210-212` requires `("not-applicable", "bug")`. Fix: change plan line 30 and `source.md:75` to the wording in the merged verdict, and keep the 15 rows (INV-014).

### Not blocking

- **R1-F3 (MAJOR, Drift, Medium).** Three `SKILL.md` statements (`sc-issue-protocol/SKILL.md:39`, `:90`, `:91`) and the ledger keys at `tests/skills/test_worker_contract.py:4619`, `:4643` become false after the Wave 4 status read. Citation `refs/claim.md:58` was dropped by the evidence validator (see below).
- **R2-F2 (MAJOR, Drift, Medium).** Task 6's No-guide sentence never names the start rule that Task 12 checks.
- **R1-F4 (MINOR, Note).** Take Task 5's parity chains from the six `chains.md` default rows.
- **R1-F5 (MINOR, Note).** "extract three blocks" (`sc-recommend/SKILL.md:50`) and the `claim.md:92` sentence go stale.
- **R2-F3 (MINOR, Note).** The review's own coverage matrix has no row for spec 3.2; no plan change.

Conditions carried from the debate: each blocking fix edits the plan task and the `source.md` sentence it points at in the same pass (INV-007); consider adding `uv run pytest -q` to Task 13 (INV-016); `docs/designs/sc-issue-command.md:289` is a follow-up outside the plan's scope (INV-001).

## Inferred requirements (Pass 2)

17 inferred rows (INF-001 to INF-017) against 6 parsed requirements, so `coverage_degraded: parsed-sparse` and Tier 2 was forced. Rows and quotes: `.dev/reflect/pre-designSpec-20261222021955/artifacts/coverage-matrix.json`. The validator gate re-checked every quote against its cited `source.md` lines; all 17 match (INF-015 and INF-016 quotes end in a truncation marker, the text before it matches). No row was dropped. Unmapped in the union: INF-008 (best ratio 0.556) and INF-016 (0.304), both advisory. `coverage_pct` 1.0 (parsed only), `coverage_pct_union` 0.913, `S_dev_density` 0.087.

## Evidence validation

56 citations re-read: the 28 in the findings block and 28 extra ranges in the prose of the three blocking findings. 55 survive. One dropped:

- R1-F3, `src/superclaude/skills/sc-issue-protocol/refs/claim.md:58` ("A claim without `--prepare` skips this wave."). The line is true but describes Wave 3b, which Task 11 leaves alone, so it does not support the finding. R1-F3 stays on its other citations. This drop forces `status: partial`.

All three blocking claims were re-verified true against the files (validator reply, read from disk on 2026-12-22). Not verified: the sha256 of `claim.md:108` was not recomputed (the pin was taken as given); the "Checked and Found Sound" anchors were not re-read.

## Panel telemetry

Engine `panel` (`@wonsol`, anthropic-only): 2 reviewers resolved and complete (sonnet `t5a-1`, haiku `t5b-1`); slot `t5c` skipped (no model after exclusion). Cluster agreement 0.476, calibration coverage 8/8. Identity source `requested-pinned`; both reviewers' self-reports differ from the pins (reviewer 1 said `claude-gw-tier1b`, reviewer 2 said "OpenAI model"), so `identity_mismatch_suspected: true` and no independence is claimed. The calibrators and the judge were Claude-side agents; the judge identity is not named by the adversarial contract (`judge_identity: unknown`).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 56` = 0.00

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-021435/TASK-WF-designSpec-20261222-021435.md` and its `source.md`
- **Change:** apply the fixes of R1-F1, R1-F2 and R2-F1 above to Tasks 1 and 11 and to the `source.md` sentences they point at, in one pass.
- **Verifier:** re-review of the placed package shows no open blocking finding, and `remediate.py gate` exits 0.
- **Linked deviation(s):** R1-F1, R1-F2, R2-F1
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass
- **File:** same plan and spec snapshot
- **Change:** reword Task 11's `SKILL.md` and ledger-key edits (R1-F3), and name the start rule in Task 6's No-guide sentence (R2-F2).
- **Verifier:** the final review lists no new blocking finding.
- **Linked deviation(s):** R1-F3, R2-F2
- **Priority:** P1

### Recommendation R-003: Log the Note findings as follow-up candidates
- **File:** n/a
- **Change:** R1-F4, R1-F5, R2-F3 and the `docs/designs/sc-issue-command.md:289` sentence are not repaired by the plan route.
- **Verifier:** none needed.
- **Linked deviation(s):** R1-F4, R1-F5, R2-F3
- **Priority:** P2
