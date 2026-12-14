# Round 3 responses (final arguments), sequential: advocate 1, 2, 3, 4

Provenance: advocates returned these inline; the orchestrator saved them verbatim except that the briefing digests are omitted. Input was `round3-amendments.md` and `reuse-audit.md` in this folder. Amendments: 1 INV-001 dependency edges; 2 INV-008 authority claims in caller text; 3 INV-010 repair count; 4 INV-013 BLOCKED card does not discard others; 5 INV-016 re-entry order; 6 INV-021 owner identity; 7 model and tier policy; 8 reuse; 9 cost realism.

## Advocate 1 (sonnet-alias, scribe)
1. INV-001 | ACCEPT | Matches the Round 2 rule that an owner answer must rerun dependent cards.
2. INV-008 | ACCEPT | Extends the rule that quote existence does not prove who said it.
3. INV-010 | ACCEPT | Per-card repair count; re-extract and re-verify claims after each claim edit.
4. INV-013 | QUALIFY | Fine if BLOCKED cards stay out of any "ready" label and are listed first.
5. INV-016 | QUALIFY | Holds if regenerated cards also re-run the legend check and the dependent-edge list.
6. INV-021 | ACCEPT | Replaces the bare owner-login list; a comment id must be listed by the caller.
7. Model policy | QUALIFY | Aliases only; the run log must flag a verifier or reader served by the orchestrator's own model.
8. Reuse | QUALIFY | Import only what the audit rates stable; Decide keeps every decision-specific part.
9. Cost realism | ACCEPT | The estimate is shown with its arithmetic, a per-run cap and recorded actuals.
Reuse lines: Decide imports exactly two things: panel resolve (called with `--strict-distinct`, because defect D11 is still live) and the alias policy test, which new agent files meet automatically. Decide mirrors the shape of the run manifest (hash chain, atomic save), lifts the quote check `_check` from `verify_cmd.py` into its own hard-fail function, and copies the stoprule cap pattern as a per-card count. It does not import `STATES` or `LENSES`. Decide builds its own authority labels and legend parser, the recording writer, the pack checker, card rendering, the debate and the dependency graph (audit rows C7, C8 and C10 to C14). It reuses the grader agent file only if its rubric is replaced, otherwise creates `decide-grader.md` with the sonnet alias. Stage 1 depends on no unstable review-core piece. The `decide` lens is a later extension point, added only when a second consumer exists. The telemetry record of requested, launched and served model has no writer today, so Decide writes it itself.
Conflicts resolved: amendment 4 beats the V2 whole-pack FAIL (pack delivered as partial, every BLOCKED card named, never labelled done); amendment 7 removes the assumed independence of a weaker tier; amendment 6 is stricter than and replaces the caller-supplied owner login list.

## Advocate 2 (haiku-alias, analyzer)
1 | QUALIFY | Define edge direction; invalidate reverse-reachable dependents and handle dependency cycles.
2 | QUALIFY | Direct owner-typed sources also qualify; record rows must not be mandatory.
3 | ACCEPT | Per-card counting and claim reverification close the repair loophole.
4 | QUALIFY | Block dependent cards too; label the delivered pack partial, never ready.
5 | QUALIFY | Re-enter classification when affected; refresh legends, dependencies and pending approvals before downstream gates.
6 | QUALIFY | Owner-origin input must authorize comment identifiers; agent self-certification cannot establish human authorship.
7 | QUALIFY | Distinct requested aliases do not prove distinct served models; unknown identity proves neither.
8 | QUALIFY | Import only verified stable interfaces; defer a shared lens until another consumer exists.
9 | QUALIFY | Derive arithmetic from batching; four reasoning duties do not necessarily require four calls.
Reuse requirements: the alias-policy test is a build gate, not a runtime library import. Do not replace the shared finding-grader's review rubric; create a Decide-specific grader. Strict-distinct resolution prevents requested-slot collisions, but the run must separately report served-model collisions or unknown identity. The lifted quote checker must retain snapshot, path-boundary and cited-line checks; quotation matching cannot replace semantic verification.
Conflicts: amendment 4 replaces V2's whole-pack FAIL rule (deliver a visibly partial pack, failed cards and affected dependents BLOCKED); amendment 6 replaces the owner-identity-list sufficiency rule (matching a login cannot distinguish human text from agent-posted text); amendment 7 removes the assumed weaker-reader distinction (aliases specify requested routing, not guaranteed model diversity); amendment 9's 160-call lower bound conflicts with batching unless one call per duty per card is required; amendment 2's mandatory record-row match conflicts with amendment 6's direct chat/dashboard sources (accept verified direct sources without inventing record rows).

## Advocate 3 (sonnet-alias, architect)
1. QUALIFY: edges point from dependent to depended-on; invalidate reverse-reachable cards; cycles become an open prerequisite.
2. QUALIFY: a record row is one route, not the only one; the identity list is mandatory.
3. ACCEPT: the count is per card, and any edit that touches a claim re-verifies it.
4. QUALIFY: dependents of a BLOCKED card are also BLOCKED; the pack is labelled partial, never ready.
5. QUALIFY: affected cards re-enter at the earliest stage; legends, edges and pending approvals are refreshed.
6. QUALIFY: the caller marks the owner-typed source; the owner lists comment ids; an agent's own certificate never counts.
7. QUALIFY: aliases only; log requested, launched and served model or "unknown"; distinct aliases prove nothing about the served model.
8. QUALIFY: import only audit-stable pieces (panel resolve, alias test); pass --strict-distinct because D11 is live.
9. QUALIFY: derive the arithmetic from batching; label it an estimate; set a per-run cap; record actuals.
Architecture ("What the spec must say"):
1. Layout. The skill directory holds `refs/stages.md` (one row per stage: inputs, outputs, gate id, agent alias), `refs/rubric.md` (the frozen grader rubric), `templates/card.json` and `scripts/decide_check.py`. The script has subcommands intake, legend, evidence, deps, claims, pack, blind-score and record-plan. Each run folder adds `edges.json` and `models.jsonl` (Decide's own writer, since telemetry has none). Agent files are `decide-collector` (haiku alias), `decide-advocate` (sonnet), `decide-judge` (sonnet), `decide-grader` (sonnet, new rubric, also runs the verifier brief) and `decide-reader` (haiku alias, no tools). Classifier and sensitivity are briefs run by `decide-judge`. Nothing else is imported from `rv/`.
2. Amendment 2 vs 6. An OWNER label needs one of three routes: an owner-typed source the caller marked; a record row whose legend maps to OWNER-* plus a listed identity; or a listed comment id. An authority claim that matches no route stays UNVERIFIED, and no route needs a record row unless it is the second.
3. Amendment 9 vs batching. The run header prints two numbers: an unbatched upper bound (cards times per-card duties, 160 or more at 40 cards) and the batched plan (advocates up to five cards per call, claim checks per card). Both are unmeasured estimates, and the run stops at the per-run cap.
4. Independence. Because a sonnet-alias agent may run on the orchestrator's own model, the spec never calls the verifier or advocates independent. It reports "independence unknown" when `models.jsonl` shows a served-model collision or an unknown, and that is a warning, not a pass.
Conflict: amendment 4 delivers the other cards normally, but a BLOCKED card's dependents are also blocked (amendment 1 edges); "other cards" must mean cards not reachable from it. The manifest shape is copied, not imported.

## Advocate 4 (haiku-alias, qa)
1 | QUALIFY | Traverse reverse dependency edges; invalidate answered cards and dependent cycles, not prerequisites.
2 | QUALIFY | Direct owner-typed sources need no record row; caller authority wording alone remains unverified.
3 | ACCEPT
4 | QUALIFY | Block failed cards and reachable dependents; deliver unaffected cards, explicitly labeling the pack partial.
5 | QUALIFY | Re-enter classification first; refresh legends, edges, sensitivity, claims, rendering, gates and pending approvals.
6 | QUALIFY | Require owner-origin authorization of comment identifiers; caller assertions alone cannot establish human authorship.
7 | QUALIFY | Record requested, launched and served identities; collisions or unknowns mean independence unknown.
8 | QUALIFY | Reuse only verified stable interfaces; preserve snapshot, path-boundary and cited-line checks.
9 | QUALIFY | Derive batched counts; 160 is an unbatched baseline, not an upper bound.
Test plan:
1. Converted exemplar cards preserve alternatives, authority corrections and combined sensitivity; the unchanged counterexample fails named checks.
2. Forged owner labels, caller claims and agent-posted comments under an owner login cannot establish authority without owner-origin evidence.
3. An owner answer refreshes classification and affected edges, invalidates stale approvals, and reruns all affected gates; cycles terminate and prerequisites remain valid.
4. In a 40-card run, one exhausted card and its dependents are BLOCKED; unaffected passing cards remain usable, the pack says partial, and the call cap stops further launches.
5. A served-model collision or missing telemetry records independence unknown; requested aliases alone cannot pass diversity checks, and Decide's own writer records the reason.
Remaining conflicts and architecture: Reject ADV3's record-row route if a matching legend and listed login alone establish owner authority. The probe identifies agent-posted text under that same login as the original failure mechanism. A qualifying row must connect to owner-origin evidence, not merely repeat an OWNER label. Accept a new Decide grader rubric, but never replace the shared finding-grader rubric. Reusing an agent alias for verification and semantic grading requires fresh contexts, separate input contracts and separate results. Accept the minimal review-core coupling and a copied manifest shape. Keep strict-distinct resolution and the alias-policy test as a build gate; distinct resolver slots do not prove distinct served models. Reject "160 or more" as an upper bound: show the unbatched baseline, actual batched arithmetic, repair allowance and enforced cap separately. None is measured until the pilot runs.

## Orchestrator tally
Amendments 1 to 9: no REJECT from any advocate. Per amendment, at least 3 of 4 gave the same label (ACCEPT for 3; QUALIFY for 1, 2, 4 to 9 with matching conditions), so 9 of 9 agreed. Convergence over all debated points: (72 of 73 Round 2 + 9 of 9 amendments) / 82 = 0.99. Residual items the merge must settle, each with a named resolution to verify: (a) amendment 2 vs 6: a record-row route counts as OWNER only if it connects to owner-origin evidence (advocate 4's rejection) and no route requires a record row (advocates 2, 3); (b) "160 or more" is an unbatched baseline, not an upper bound (advocate 4); (c) "other cards" in amendment 4 means cards not reachable from the BLOCKED one (advocate 3); (d) A-010 (conditional GitHub writes): all four treat it as "disclose the race and read back"; (e) the spec must not call sonnet-alias or haiku-alias agents independent, only "independence unknown" unless the run log shows distinct served models.
