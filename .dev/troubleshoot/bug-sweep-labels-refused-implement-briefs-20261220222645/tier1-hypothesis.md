# Hypothesis: `_freeze_codes` drops only `E-RESUME-NEEDED`, and `policy_of` freezes any blocked `/sc:implement` row, so the four contract-exempt refusal codes are labelled frozen

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-12-20T22:45:00Z
**Cause class**: Logic regression (code lags a documented contract; the contract admits it at WORKER-CONTRACT.md:362)
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro` (parent-captured probe; source Read of every cited line)
**Verdict direction**: AFFIRM
**Consistency with docs**: conflicts (WORKER-CONTRACT.md:355 exempts the four codes; classify.py:190 exempts one; line 362 states the gap)
SAME-ENV is yes, so no runs-in line is required.

## Claim

Two code points make up one defect. (1) `_freeze_codes` (classify.py:189-190) removes only `_RESUME_CODE` (classify.py:104). So `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` count as freezing codes. Rule 4 (classify.py:304-311, producer P1) and the failed branch of `policy_of` (classify.py:534-535, P2) both read that filter, so a failed exempt row is labelled waiting-b "frozen plan" and `frozen`. (2) The blocked branch of `policy_of` (classify.py:536-539, P3) also freezes when the command contains `sc:implement`. That fallback would keep a panel-FAIL blocked row frozen even after (1) is fixed.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | source_citation | classify.py:189-190 | `return tuple(c for c in _stop_codes(contract) if c != _RESUME_CODE)`. No other code is exempt. |
| E2 | source_citation | classify.py:533-539 | `other_codes = bool(_freeze_codes(contract))`. Failed with `other_codes` returns `POLICY_FROZEN`. Blocked with `other_codes or implement` also returns it. P2 and P3. |
| E3 | executed_reproducer | artifacts/probe_before.txt lines 1-6, parent-captured at pre-fix HEAD acddaf156 | failed rows with each of the four codes give `policy=frozen rule=waiting_signal kind=b`. Blocked E-PLAN-NOT-REVIEWED and E-NO-SOURCE rows give `policy=frozen`. |
| E4 | executed_reproducer | artifacts/probe_before_ref.txt (REF lines for the same rows) | `freeze_codes` holds the exempt code in every failing case. It is `()` only for E-RESUME-NEEDED (control) and for the code-less row. The control row prints `policy=None`. |
| E5 | doc_static | WORKER-CONTRACT.md:355 | The four codes are exempt "whether it is `failed` or, for a panel FAIL, `blocked`". `E-NO-RULING` stays frozen, `E-NO-TASKS` is not exempt, and an exempt record never replaces an earlier freezing record. |

Producer rows cited: P1 (classify.py:308), P2 (:535), P3 (:539), all surviving=yes. P1 and P2 share the filter at :190. P3 has the second cause, the implement-command fallback at :537-538. Per the diagnosability tasklist, P3's reference row does not discriminate the fallback, and the fix must therefore handle it explicitly.

## Proposed Fix

All edits are in `src/superclaude/cli/sweep/classify.py`:

1. After line 105, add `_FREEZE_EXEMPT_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")`, with a one-line comment citing WORKER-CONTRACT.md:355.
2. At :190, change the filter to `if c != _RESUME_CODE and c not in _FREEZE_EXEMPT_CODES`. This fixes rule 4, the failed branch of `policy_of`, the frozen-worktree set (:1105-1113) and `ClassifiedRow.policy` (:1140) in one place.
3. At :537-538, make the implement fallback not fire when the record names an exempt code. Compute `exempt = any(c in _FREEZE_EXEMPT_CODES for c in _stop_codes(contract))` and use `if other_codes or (implement and not exempt)`.

Result by case: an exempt code plus a freezing code (for example `E-NO-SOURCE E-QA-FAIL`) still has `other_codes` true, so it stays frozen; a code-less blocked `/sc:implement` row has `exempt` false, so it stays frozen (control at tests/sweep/test_classify.py:455); E-RESUME-NEEDED behaviour is unchanged; E-NO-RULING, E-HALT-QA, E-NO-TASKS and every other code stay frozen.

New cases in `tests/sweep/test_classify.py`: rows in the `test_policy_of_is_independent_of_the_class` parametrize (lines 450-460) or a sibling test: `None` for `failed` with each of the four codes; `None` for `blocked` with `command="/sc:implement x"` and each of `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`; `frozen` for `failed` with `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS`; `frozen` for `blocked` with `E-NO-RULING` and `/sc:implement x`; `frozen` for `failed` with reason `"E-NO-SOURCE E-QA-FAIL"`; lines 453-455 stay as controls. A rule-4 test: a failed exempt row with `orca=orca(status="in_progress")` does not give `rule == "waiting_signal"` or `waiting_kind == "b"` (like :444-447, class UNKNOWN), plus the mirror case for E-NO-RULING. Verification: `uv run pytest tests/sweep -q`, then re-run `artifacts/probe_policy.py` and compare with `probe_before.txt`.

## Confidence

Self-reported confidence: 0.93

Per-dimension self-assessment:
- Evidence grounding: 1.0. Every cited line was Read this turn (:104-105, :184-194, :293-315, :528-540, :1105-1143; contract :355 and :362; tests :425-462).
- Runtime check: 1.0. The parent-captured probe at the production boundary, in the failing arm and the E-RESUME-NEEDED control arm (CONTROL-PROOF: yes: src/superclaude/cli/sweep/classify.py:190), covers all four codes plus the mixed, blocked and code-less cases. The analyst ran nothing itself.
- Symptom coverage: 1.0. The probe shows every acceptance row going frozen, including both blocked paths.
- Reproducibility fit: 1.0. Deterministic and pure.
- Fix directness: 0.5. The shared filter fix is one line, but the blocked fallback needs a second guard; the post-fix blocked behaviour is derived by reading, not observed.
- Domain coherence: 1.0. The fix matches the contract's narrow exemption and the existing E-RESUME-NEEDED treatment.

## Risks

- A panel-FAIL blocked row with an exempt code and `/sc:implement` becomes `policy=None`; the report prints `unknown` (report.py:652), not "not frozen". Intended; check snapshot or golden output.
- The contract says an exempt record never replaces an earlier freezing record as the latest contract. The sweep sees one `ContractRecord` per row, so this fix cannot honour that rule at row level. Whether the loader (sweep/contract.py) already picks an earlier freezing record was not checked: follow-up or open question.
- The frozen-worktree set (:1105-1113) shrinks; a worktree with a second frozen row stays frozen because the set is built per row.
- A record naming `E-RESUME-NEEDED` and an exempt code is non-frozen on the failed path, which matches the contract.
- Follow-ups out of scope: WORKER-CONTRACT.md:362 and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:924-941 go stale after the fix.

## If I'm wrong, it's probably because...

The sweep is meant to keep the label as a "report only" signal that deliberately over-freezes, and the real fix belongs in the contract loader's choice of "latest implement contract"; but E5 and the line-362 admission say the label should match.

## Falsification standard

Apply the three edits and re-run `uv run pytest <output-dir>/artifacts/probe_policy.py -q -s`. If any failed or blocked row with only one of the four codes still prints `policy=frozen`, or the `E-NO-RULING`, `E-HALT-QA`, `E-NO-SOURCE E-QA-FAIL` or code-less blocked `/sc:implement` rows stop printing `frozen`, the hypothesis or the fix is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`: depends on executed return values of `policy_of` and `classify`.
- **Evidence class**: `runtime_repro`: a parent-captured probe; the analyst did not run it.
- **Runtime check performed?**: yes (by the parent, same shell). The post-fix behaviour is not yet observed.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- Fix only `_freeze_codes`: rejected, P3's implement-command fallback would still freeze a blocked exempt-code row.
- Special-case in `_rule_waiting_signal` only: rejected, `policy_of` and the frozen-worktree set would still read the wrong filter.
- Add "latest contract" selection to the sweep: out of scope; the sweep reads one record per row.

## Grounding gaps

- The new tests were not run; post-fix blocked-fallback behaviour is derived by reading :536-539.
- sweep/contract.py and report.py:652 were not read by the analyst, so the "never replaces an earlier freezing record" gap is unverified.
- Diagnosability verdict: insufficient (static instrumentation), see diagnosability-context.md in this folder; the datum was observed directly by the probe, so it does not limit this diagnosis.
- No existing mention of the four codes in tests/sweep or src/superclaude/cli/sweep (agrees with the observation).
