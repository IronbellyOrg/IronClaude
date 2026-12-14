# Round 1 statement: advocate for Variant C
## Position summary
Variant C is the strongest QA foundation because it tests the whole repair sequence, including interrupted placement, resumed work, and a blocker introduced by the Medium pass—not just the route returned for one review. Adopt its explicit state transitions and failure tests, but correct its two confirmed wording regressions and close the placement-before-state-write gap before implementation.

## Steelman of the others
Variant A makes the strongest case for a small, reliable state source: read the reviewed package directly instead of trusting the coordinator to remember flags. Its required first-review input exposes outdated callers, and its existing route marker identifies a surgical predecessor without adding a review counter. Its appended wording exception and preserved O8 prefix also reduce avoidable test churn.

Variant B makes the strongest compatibility case: preserve existing calls, reuse the copy/archive/place chain, and add only the state needed for Medium single-use. Its scenario invariants—regeneration only at the beginning and Medium surgery at most once—are valuable. It also explicitly notices missing Medium ids rather than assuming every report is well formed.

## Strengths of my variant
1. C §7 tests boundaries, forced precedence, complete sequences, rollback, idempotent links, and legacy contracts. In particular, its sequence ending with a new final-review blocker at C=2 must escalate rather than replenish the budget; another begins with Medium surgery at C=0 and permits a subsequent blocker repair without a second Medium pass.
2. C's pending-review gate addresses a real gap, not hypothetical extra protection. The current package check labels a verdict-free, digest-free contract unreviewed without adding a refusal, and the outer gate returns ok when refusals are empty: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1067-1078 and :1233-1243. Missing digest alone is not the safeguard B claims.
3. C §2 makes lost history an error rather than a fresh allowance. A persisted consumed budget and Medium-used marker survive replacement; contradictory predecessor evidence stops automatic repair. C §9 also admits that an interrupted review cannot safely be replayed solely from counters.
4. C §§1,4 define negative cases that A/B leave weaker: forced surgical with no eligible finding does nothing; a later forced regeneration falls back to legal automatic routing; mixed grades, unknown ids, duplicate ids, and incomplete fix maps cannot reach archive. These are explicit acceptance checks, not inferred agent behavior.
5. C scopes the shared wording honestly: its S3 separates the blocker-review cap from the explicitly permitted Medium final review. Updating S3 is not forbidden by the implementation-severity pin, which constrains S2 and S4, not S3: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_implement_severity_static.py:504-515. All eleven copies still need identical S1–S3: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_rule.py:197-204.

## Weaknesses found in the others
1. A's §1 truth-table row 18 explicitly permits later regeneration with an owner order. Its strongest argument is preserving the existing override, but the settled seed requires later reviews never to regenerate; C preserves the first-review override without retaining that later escape hatch.
2. B's §2 says the absent digest makes gate refuse until final marking. The actual conditions cited above distinguish unreviewed from refused. Its smallest-change argument therefore depends on a false safety premise; acceptance needs an interrupted-placement gate test, not merely the happy-path final digest test.
3. B §9 itself concedes that forgotten flags can cause regeneration after surgery. Its four-signal defense helps regenerated chains, but B's surgical-only revised package can still appear first when history is absent from the supplied flags. A is stronger here than B; C adds reconstruction and explicit refusal instead of guessing.
4. B §3 says to skip Medium repair and treat the route as none when ids cannot be read. That is honest reporting, but it silently turns the required repair into optional work. Missing ids require an explicit failed prerequisite, not a success-equivalent route.
5. A/B §4 prohibit checking the repaired Medium ids in the final review. Their strongest argument is avoiding another cleanup loop, but inspection is not another repair pass: a selected fix can be rejected or ineffective. C checks the selected repairs and changed dependencies once, then reports remaining Medium findings without another edit.
6. B §1 explicitly allows four blocker-process reviews after regeneration; A/B retain an unqualified no-fourth-review shared rule while adding an outside-cap final review. C's scoped cap wording is clearer. Counting regeneration and reconstructing historical cycles still need pinned scenario expectations, not claims that the owner explicitly settled every accounting detail.

## Concessions
1. C's proposed O8 prefix is wrong. The standing-order checker requires the date/id immediately followed by a colon: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py:4632-4642. Use A/B's preserved prefix and put the superseding decision inside the bullet; do not weaken the checker.
2. C's proposed Medium bullet does not preserve the exact no-issue-without-answer sentence required by /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py:128-133. Its claim that this test remains green is false as written. Prefer A's smaller bullet edit, or retain the exact required sentence while applying C's scoped exception.
3. C adds substantially more mutation paths than A/B: per-review marking, placement state marking, PASS clearing, and new gate checks. Each adds regression risk. The pending marker must be present in the first emitted replacement contract, not written only by a later internal mark call; failure between those writes would recreate the unreviewed gap. C's existing failure-injection plan must cover that exact cut point.
4. Persisting both review ordinal and consumed cycles creates consistency obligations; monotonic values alone do not prove a valid transition. C needs tests for contradictory tuples and repeated completion calls, and must not claim its counters independently verify what a reviewer actually saw.
5. C's automatic reconstruction can unnecessarily refuse a valid legacy package. Keep legacy gate compatibility, explain the missing evidence precisely, and distinguish a resumed repair from an explicitly new plan. Its lifetime-budget interpretation is a design choice, not a quoted owner instruction.
6. A's direct package-state read is harder to misuse than C's coordinator-supplied routing flags. C should borrow that boundary where practical rather than claiming persistent fields alone prevent flag omission. None of these designs has demonstrated actual reviewer obedience.

## Shared assumptions
A-001 QUALIFY — Coordinator fidelity remains a dependency; C can check stored transitions, but omitted or misreported flags still need cross-checks against package evidence.
A-002 REJECT — Reliable extraction on both report paths is not established; fixtures must prove unique graded ids and missing/ambiguous ids must stop the pass explicitly.
A-003 QUALIFY — Final and blocker re-review counts need a defined scoped report contract; missing counts must never be interpreted as zero findings.
A-004 REJECT — Unrun tests and a wording inventory cannot establish that no other pin exists; C already misses one verified Medium-bullet assertion.
A-005 REJECT — Final-only marking cannot preserve intermediate consumed state across interruption, and a digest proves current bytes, not independently that those bytes were reviewed.
A-006 QUALIFY — Lineage is the safer resume model, but the seed leaves state reconstruction open; do not present lineage lifetime or an unlimited-new-run reset as an explicit owner ruling.

## Per-point positions
| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | C | 86 | Preserves existing inputs while making new state keyword-only; production calls still need explicit reconstructed history. |
| S-002 | C | 93 | Pending review and persisted consumed state support interruption tests that one Medium marker cannot satisfy. |
| S-003 | C | 94 | Budget refusal precedes every force; its table gives a direct precedence test. |
| S-004 | none | 88 | C's surface supports needed transitions, but first-contract pending state must be atomic with placement rather than a later write. |
| S-005 | C | 91 | Explicitly requests scope clearance and accounts for contract documentation and shipping twins. |
| S-006 | A | 82 | Smaller core changes reduce regression exposure; retain only C additions justified by demonstrated failure cases. |
| C-001 | C | 87 | Explicit ordinal plus history checks handles later surgical reviews and refuses contradictory recovery evidence. |
| C-002 | C | 90 | Historical counter is a veto, not an allowance; legacy G=3 must still permit legal surgery. |
| C-003 | A | 89 | Reading the Medium marker directly from the reviewed package avoids an omitted coordinator flag. |
| C-004 | C | 94 | Explicit pass kind and duplicate/extra/missing-id rejection make the edit boundary testable before archive. |
| C-005 | C | 88 | Scoped sentences distinguish workflow inspection from other loops without hiding contradictory global wording. |
| C-006 | A | 98 | A's localized change preserves pinned follow-up consent wording that C's rewrite drops. |
| C-007 | A | 84 | A dated superseding note prevents obsolete guidance without broadly editing a historical design. |
| C-008 | C | 87 | Retains the historical table while explaining the current exception and updating the change recipe. |
| C-009 | A | 88 | Any route escalation or refused gate is a simpler complete stop trigger than enumerating current reasons. |
| C-010 | C | 95 | Failure injection and pending-gate tests cover state transitions, not only isolated routing decisions. |
| C-011 | C | 88 | Names all six shipping twins and avoids claiming prior equality without verification. |
| C-012 | C | 90 | Refuse missing evidence explicitly; do not convert an eligible but unreadable Medium repair into none. |
| C-013 | C | 94 | A force cannot create an empty blocker brief or bypass Medium single-use. |
| X-001 | C | 83 | Charging replacement to the existing budget avoids a reset after regeneration; pin the full sequence. |
| X-002 | C | 85 | One final inspection can verify selected Medium repairs without authorizing another Medium edit. |
| X-003 | C | 94 | Drop an illegal later regeneration request and choose legal surgery or none; escalate only for a real stopping condition. |
| X-004 | A | 99 | Preserves the exact standing-order prefix that C demonstrably breaks. |
| X-005 | C | 93 | The allowed outside-cap final review needs a scoped no-fourth-blocker-review rule in every shared copy. |
| X-006 | C | 98 | Current gate accepts an unreviewed classification without refusal; a new pending contract needs explicit enforcement. |
| X-007 | C | 88 | Reconstruct a prior repair or refuse ambiguous recovery; never silently grant a fresh automatic budget. |

