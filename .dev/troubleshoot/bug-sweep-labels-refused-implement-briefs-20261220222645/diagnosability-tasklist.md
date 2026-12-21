# Diagnosability Tasklist
**Issue**: Sweep labels refused /sc:implement briefs as frozen plans although the worker contract exempts those input and review refusals from a freeze
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: src/superclaude/cli/sweep/classify.py  **Round**: 1 of 3  **re-run permitted**: yes (the launch prompt directs test runs; no flag or artifact refuses one)  **discriminator-required**: yes  **capability-verdict**: n/a
**branch**: ironbelly/issue-1363  **repro-venue-id**: uv run pytest probe_policy.py

## Emitter search
emitters-found: 0 (no print, log, echo or write call in `policy_of`, `_freeze_codes` or their one-level callers `classify` and `_rule_waiting_signal`)
already-read-files: 0
usable-capture-routes: 2
- Route 1: invocation-site probe `artifacts/probe_policy.py`, run with `uv run pytest <file> -q -s`; reads `classify.policy_of` and `classify.classify` at the production boundary; permitted site (output dir, not production source). Used.
- Route 2: the sweep report JSON field rows[].policy (report.py:1028), existing artifact sink. Not needed.
Candidate excluded: editing classify.py to log (production-source edit, never an authorized site).
Predicate line proposed: `policy=<value>`; the probe prints `unobserved`-free values because the function cannot fail to return.

## Discriminator rows
core-rows=7, pack-rows=0, total-rows=7. Primitive kind of every producer expression: call/return of a local pure function (no external primitive). Exact form = the production call with real args; reference form = the documented minimal call on the same callee. Control = the passing arm (E-RESUME-NEEDED). All rows executed in the failing arm (pre-fix HEAD acddaf156) and the passing arm in this run, same shell. Outputs: artifacts/probe_before.txt and artifacts/probe_before_ref.txt.

| ID | Role | Claim | Observable | Probe | value-if-claim-true / value-if-false | Mapping | Provenance | State |
|---|---|---|---|---|---|---|---|---|
| P1-exact | core | P1 (classify.py:308) produces the "frozen plan" evidence for a failed exempt-code row | rule and waiting_kind from `classify(row)` for status=failed reason=E-NO-SOURCE | PROBE line, pytest -s | true: rule=waiting_signal kind=b / false: rule is another rule | true: consistent; false: refuted | probe_before.txt line 1, failing arm | executed: rule=waiting_signal kind=b, consistent |
| P1-ref | core | same claim, reference form | `_freeze_codes(contract)` for the same row | REF line | true: non-empty tuple / false: () | true: consistent; false: refuted | probe_before_ref.txt line 1 | executed: ('E-NO-SOURCE',), consistent |
| P2-exact | core | P2 (classify.py:535) labels a failed exempt-code row frozen | `policy_of(row)` for status=failed reason=E-LEGACY | PROBE line | true: frozen / false: None | true: consistent; false: refuted | probe_before.txt line 3 | executed: frozen, consistent |
| P2-ref | core | same claim, reference form | `_freeze_codes` for the row | REF line | true: non-empty / false: () | same mapping | probe_before_ref.txt line 3 | executed: ('E-LEGACY',), consistent |
| P3-exact | core | P3 (classify.py:539) labels a blocked row frozen, including a panel FAIL carrying only an exempt code, via the implement-command fallback | `policy_of(row)` for status=blocked reason=E-PLAN-NOT-REVIEWED command=/sc:implement | PROBE line | true: frozen / false: None | true: consistent; false: refuted | probe_before.txt line 5 | executed: frozen, consistent |
| P3-ref | core | same claim, reference form: the shared filter alone would already freeze it | `_freeze_codes` for the row | REF line | true: non-empty / false: () | non-empty means the filter alone causes the label; this row does NOT discriminate P3's fallback (see C1) | probe_before_ref.txt line 5 | executed: ('E-PLAN-NOT-REVIEWED',); once the filter exempts the code the fallback still freezes (to be confirmed after the fix by the new test) |
| C1 | control | passing arm: E-RESUME-NEEDED is the one code `_freeze_codes` drops today | `policy_of` and `_freeze_codes` for status=failed reason=E-RESUME-NEEDED; and `policy_of` for status=blocked with no code and command=/sc:implement x | PROBE and REF lines | true: policy None and freeze_codes () for the failed row / false: otherwise | consistent with the filter being the mechanism for P1 and P2 | probe_before.txt lines 11 and 12 | executed: policy=None freeze_codes=(); and the code-less blocked implement row stays frozen (the existing line-455 control) |

Result: P1 and P2 share one cause, the `_freeze_codes` filter (equal exact and reference). P3 has a second cause, the `"sc:implement" in command` fallback in `policy_of`: it keeps a blocked exempt-code row frozen even after the filter is fixed. No two surviving producers are indistinguishable. Both causes are static and fully observed; no probe is pending.

## Bracket
Not triggered (no numeric limit in the symptom).

## Fix candidate
Proposal only, applied through the `--fix` route (a plan run by `/sc:implement`): in classify.py add one tuple of the four exempt codes, drop them in `_freeze_codes`, and in `policy_of` skip the implement-command fallback when the contract carries one of them. Paired verification: new cases in tests/sweep/test_classify.py and `uv run pytest tests/sweep -q`.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
None required: the datum is observable without instrumentation.

## Verification
The 7 rows above were executed in the failing arm and the passing arm; re-run `uv run pytest <output-dir>/artifacts/probe_policy.py -q -s` after the fix to compare.

## Rollback
Nothing was added outside `<output-dir>/artifacts/`; delete the folder.

## Patch-round counter
Round 1 of 3 for ironbelly/issue-1363 / "uv run pytest probe_policy.py", stored in /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/diagnosability-rounds.json.
