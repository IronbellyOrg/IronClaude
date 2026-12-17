# Adversarial Debate Transcript

Assembled by the top-level session from the two advocates' returned Round 1 statements (the first debate-orchestrator agent ended its turn after launching advocates and left stubs; this session took over the coordination, see the return contract). Advocate statements are condensed where marked; every claim, vote and citation below is theirs.

## Metadata
- Written: 2026-12-03T15:14:31Z
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 invariant probe skipped: depth=quick; Round 3 skipped: depth=quick)
- Convergence achieved: 52% (11 of 21 points)
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 2 (general-purpose agents, V1 and V2)
- Convergence denominator: S 3 + C 9 + X 4 + A 5 = 21 (U-001..U-006 tracked separately, as in diff-analysis.md)

## Round 1: Advocate Statements

### Variant 1 Advocate (fix-1.md, "FAIL means stop")

Position: V1 closes all three incidents with the smallest change; the failure was a missing instruction, not a missing parser; every V2 call site is itself text an agent executes, so the gate adds parsing precision but no enforcement V1 lacks. V1 needs three concessions: no loop bound, an unspecified contract read, an under-specified owner exception.

Steelman of V2: nothing reads the contract at the publish step (`launch-prompt.md:46-53`); workers saw the verdict and went on (881 L1454-1455 then commit L1516; 706 PR title L5444); a stated rule can be skipped under context pressure; nested reflect contracts and stale `finding_counts` make "carries FAIL" ambiguous; V2's cross-run cap is real because the once-per-run flag resets (881 L2707, L3138).

Strengths claimed: (1) the failure was a missing instruction: 706 stopped on "If the re-review fails, stop and report" (L6695, L7116); `remediation.md:84, 91` say "report to the user" with no meaning for a worker with no user, and V1's `result.md` outcome `partial` plus `DECISION NEEDED:` fills exactly that (U-001). (2) The V2 gate is not more mechanical where it matters: its call sites are the submit step, Wave 0, the grant text and order wording; V2's own risks concede Wave 0 is agent-executed and comes after the push; the hook is excluded; a worker that skips V1's text step also skips V2's gate step. (3) V1 matches the repo's shape: steps 1 and 2 of the submit block already use "stop and report" and "do not commit or push" (`launch-prompt.md:48-49`); `WORKER-CONTRACT.md:301` makes the go a conditioned grant. (4) Smaller blast radius: no parser, no new codes, no matrix, no fail-closed refusal on odd shapes. (5) Keeps the owner's "publish a FAIL plan for review" flow (U-006; 881 L1828).

Weaknesses in V2: the gate is agent-run, not mechanical; it does not stop the 1129 push (Wave 0 runs after the push: 881 push L1543-1544, `sc:pr-submit` L1570); complexity buys little for the three incidents; the owner exception has no working path (X-003); the loop bound rests on an open owner decision.

Concessions: V1 has no loop bound (C-003, A-005; the flag resets across runs); the contract read is unspecified (C-002, U-002); a text rule can be skipped and a relayed order without the line is unprotected; X-001 is fair; V2's matrix (U-005) is far more thorough; V2's counter (U-004) is the better cross-run bound.

Assumptions: A-001 QUALIFY (`mark` is the one writer, so the contract is true for a compliant worker; name the live package's top-level contract); A-002 QUALIFY (absence passing is right for never-reviewed packages; a freshly placed package has no verdict yet; the hole is real); A-003 ACCEPT (order wording is the only layer reaching relayed orders; template location unobserved); A-004 ACCEPT (both depend on the worker reading text); A-005 REJECT (an unbounded clamp can loop across runs; V1 needs a bound).

Sub-question (a), route rule: clamp first in `route()`, ahead of both the `forced` override (`remediate.py:73`) and the `regenerated_already` downgrade (`:81-82`); this contradicts `remediation.md:31` and `:84`, which must be amended, not kept; keep the within-run conversion to `escalate`; the cross-run bound comes from the stop rule (a counter would be sturdier, conceded). Sub-question (b): layers; per incident: 1129 needs the submit-block step plus the `remediation.md` stop definition; 1132 and 1137 need the `WORKER-CONTRACT.md:301` grant condition plus order wording (706 stopped when the wording was present); the gate is an optional hardening layer that still needs a text step to invoke it; the route clamp is independent and belongs in a separate change.

Per-point votes (winner, confidence): S-001 V1 65; S-002 draw 55; S-003 draw 90; C-001 V1 60; C-002 V2 80; C-003 V2 75; C-004 V1 55; C-005 draw 55; C-006 V1 70; C-007 V2 80; C-008 draw 70; C-009 draw 60; X-001 V2 60; X-002 draw 75; X-003 V1 55; X-004 V1 70.

Files the advocate read: `remediate.py` 55-94, `remediation.md` 22-97, `launch-prompt.md` 40-57, `WORKER-CONTRACT.md` 296-304, both variants, diff-analysis.md, tier1-observation.md. It did not read the three tier 2 cards, doc-context.md or candidate-fixes.md, and did not re-verify `WORKER-CONTRACT.md:23, 42`, `managed-workspace.md:10` or the pre-push hook.

### Variant 2 Advocate (fix-2.md, shared read-only gate)

Position: both kinds of incident show text alone is not enough: 1129 came from the submit block; 1132 and 1137 came from relayed orders that never run that block. The minimum set is one fail-closed gate script, the text layers V1 proposes (adopting V1's `result.md` and `DECISION NEEDED:` wording), and a bounded route clamp. V1's text rule is a necessary layer but not sufficient alone.

Steelman of V1: both workers knew the FAIL (881 L1454; 706 L5316); stop lines work (706 L6695, L7116); `remediation.md:84, 91` read "report to the user" and a launched worker has no user, so defining that stop is the missing definition for about three edits; the owner-requested "publish a FAIL plan for review" flow (881 L1828) would break under an always-refusing gate; less machinery.

Strengths claimed: (1) coverage of the common endpoint: relayed orders skip the submit block (1132 L1828 order, 1137 L2896 order); only Wave 0 plus the grant text reach them (architect E5, E6). (2) One parser, no judgment: nested `artifacts/reflect-pre-*/return-contract.yaml` files carry FAIL with `open_blockers: [F1]`; archived 881 `...121217/return-contract.yaml:20-22` stores `finding_counts` blocking 4 beside six open ids; an indented `  review_verdict: FAIL` appears in a nested map; V1 leaves the agent to guess. (3) Mechanical and testable: 22-case matrix, `plan_gate_ok` fails closed; V1 admits a behaviour test "needs a live run". (4) A bounded clamp: `remediate.py:683` shows `place` writes only four keys, so a counter would reset on a surgical step; the flag already resets across runs (881 L2707, L3138). (5) The exception is tied to `WORKER-CONTRACT.md:301`.

Weaknesses in V1: a text rule has no reader on the relayed-order paths (2 of 3 incidents; the template location is unobserved); the parser is unspecified; the clamp is unbounded and conflicts with `remediation.md:84` and `:31` (the 881 L1422 input `(10, ..., regenerated_already)` was `escalate` and a clamp ahead of "already" turns it into another regeneration); "no new script" contradicts its re-frame (X-001); the exception wording is vague and the same order channel produced the incidents.

Concessions: the contract is worker-written, so the gate stops inadvertent publication only (A-001); Wave 0 comes after the push, and if `fsm.py` is only prose it is agent-executed and skippable (not verified: the advocate did not read `fsm.py`); no clean owner-exception path (X-003); absence passes (case A22); a fail-closed parser blocks on odd shapes; more surface; V1 is better on the stop report (X-004), adopted; the pre-push hook is out, leaving bare pushes by Monitor or `setsid` uncovered (architect E4).

Assumptions: A-001 QUALIFY (true; guards inadvertent publication, which all three incidents were); A-002 QUALIFY (absence passing is the right trade for a fail-closed parser; a freshly placed no-verdict plan is a hole no variant closes); A-003 QUALIFY (template location unknown; V2 does not depend on it because Wave 0 and the grant text cover relayed orders); A-004 REJECT as a sole reliance (706 obeyed an explicit stop line, but 881 went from `escalate` to PR in 84 seconds, L1422 to L1570, with the FAIL known; text in far documents gets skipped); A-005 QUALIFY (true only with a counter that survives `place`).

Sub-question (a), route rule: the issue text requires the clamp first, ahead of `remediate.py:73-74` and `:81-82`; the quality-engineer card's choice to keep "already" ahead contradicts the issue text; follow the issue text but add a bound: a counter in the contract carried by `mark` and `place`, the run ends `blocked` at the cap and nothing is published; the cap value is the owner's decision; `remediation.md:84` and `:31` become false for blocking above 6 and must be amended in the same change (for example "once per run, except above 6 blockers, up to the cap", and a note on the `:31` forced exception). Sub-question (b): layers; per incident: 1129 needs the gate step before the commit in `launch-prompt.md:46-53` plus Wave 0; 1132 and 1137 need Wave 0 plus the grant text at `WORKER-CONTRACT.md:23, 301` (order wording is a bonus layer). Minimum set: gate script, submit-block step, Wave 0 `plan_gate_ok`, grant text at `:23` and `:301`, route clamp with counter, plus V1's `remediation.md` stop definition adopted as a layer. Not required: the pre-push hook. Owner exception: line 301 allows only the person's own typed run line; Wave 0 refuses unconditionally, so the person has no gate-honouring path; the clean fix is the architect's head-bound approval record, which needs a coordinator verb and an amendment to line 301; an owner decision, not settled; in the first release the owner's flow (publish a FAIL plan for review) goes through the person's own session.

Per-point votes: S-001 V1 60; S-002 V2 70; S-003 draw 50; C-001 V2 72; C-002 V2 85; C-003 V2 65; C-004 V2 58; C-005 V2 75; C-006 V1 70; C-007 V2 80; C-008 V2 55; C-009 V2 60; X-001 V2 65; X-002 V2 58; X-003 draw 55; X-004 V1 70.

Files the advocate read: the two variants, diff-analysis.md, tier1-observation.md and the source lines it cites. It did not read `fsm.py` or the coordinator order template, and ran nothing.

## Omission check (A-NNN)

Both advocates answered A-001 to A-005. No omission.

## Scoring Matrix

| Point | Level | V1 advocate | V2 advocate | Agreed | Winner | Confidence | Evidence summary |
|---|---|---|---|---|---|---|---|
| S-001 | L2 | V1 65 | V1 60 | yes | V1 | 78 | both: smaller scope, same call sites |
| S-002 | L2 | draw 55 | V2 70 | no | unresolved | 50 | V2 says Wave 0 is the convergence point; V1 says it runs after the push |
| S-003 | L1 | draw 90 | draw 50 | yes | draw | 90 | same headings |
| C-001 | L2 | V1 60 | V2 72 | no | unresolved | 50 | agent-run gate vs unchecked path; both agree a text layer is needed |
| C-002 | L3 | V2 80 | V2 85 | yes | V2 | 90 | real contract shapes (nested, stale counts); V1 conceded |
| C-003 | L3 | V2 75 | V2 65 | yes | V2 | 85 | counter beats an unbounded clamp; V1 conceded |
| C-004 | L3 | V1 55 | V2 58 | no | unresolved | 50 | exception wording; both say it needs the owner |
| C-005 | L2 | draw 55 | V2 75 | no | unresolved | 50 | Wave 0 as convergence point vs after-push timing |
| C-006 | L2 | V1 70 | V1 70 | yes | V1 | 95 | V1 defines the stop channel; V2 adopts it |
| C-007 | L2 | V2 80 | V2 80 | yes | V2 | 95 | 22-case matrix; V1 conceded |
| C-008 | L1 | draw 70 | V2 55 | no | unresolved | 50 | presentation only |
| C-009 | L2 | draw 60 | V2 60 | no | unresolved | 50 | both disclose risks |
| X-001 | L2 | V2 60 | V2 65 | yes | V2 | 85 | V1's "no script" vs its own "rule plus a gate" |
| X-002 | L3 | draw 75 | V2 58 | no | unresolved | 50 | both clash with `remediation.md:84, :31`; only V2 bounds it; both say amend the docs |
| X-003 | L3 | V1 55 | draw 55 | no | unresolved | 50 | no gate-honouring owner path in either; owner decision |
| X-004 | L2 | V1 70 | V1 70 | yes | V1 | 95 | V1 defines the worker's stop channel |
| A-001 | L3 | QUALIFY | QUALIFY | yes | qualify | 90 | contract worker-written; guards inadvertent publication |
| A-002 | L3 | QUALIFY | QUALIFY | yes | qualify | 90 | freshly placed plan with no verdict is a hole |
| A-003 | L2 | ACCEPT | QUALIFY | no | unresolved | 50 | order wording template location unobserved |
| A-004 | L2 | ACCEPT | REJECT | no | unresolved | 50 | text layers get skipped (881: 84 seconds) vs 706 obeyed a stop line |
| A-005 | L3 | REJECT | QUALIFY | yes (substance) | qualify | 85 | both: the clamp needs a bound that survives `place` |

## Convergence Assessment
- Points resolved: 11 of 21 (S-001, S-003, C-002, C-003, C-006, C-007, X-001, X-004, A-001, A-002, A-005)
- Alignment: 52%; threshold 80%; status NOT_CONVERGED at depth quick (one round).
- Taxonomy coverage: L1 = 2 points (S-003, C-008), L2 = 11, L3 = 8; every level covered; no forced round.
- Invariant probe gate: not applied (Round 2.5 skipped at depth quick).
- Unresolved points: S-002, C-001, C-004, C-005, C-008, C-009, X-002, X-003, A-003, A-004.
- Substance on which both advocates agree, despite the per-point split: (1) the two fixes are layers, not alternatives; (2) V1's stop definition (`result.md` outcome `partial`, blocker ids, `DECISION NEEDED:`) is adopted; (3) the gate needs the strict parser rules and the 22-case matrix; (4) the more-than-six clamp goes first and needs a bound that survives `place` plus amended `remediation.md:84` and `:31`; (5) neither variant gives the owner's exception a working path, which is an owner decision (WORKER-CONTRACT.md:301). The disagreement that remains is how much enforcement the mechanical gate adds over text (C-001, S-002, A-004), and V1's point that the gate is agent-run is not answered by V2: only the pre-push hook is outside the agent's control, and it was deferred.
- Non-convergence is documented per the skill (force-select by score, `status: partial`, unresolved points flagged for review).
