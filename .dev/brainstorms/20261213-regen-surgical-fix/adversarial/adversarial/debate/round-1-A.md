# Round 1 statement: advocate for Variant A

## Position summary

Variant A puts the facts that decide routing (is this a first review, was the Medium pass used) in the package contract and has `route` read them itself, using the `remediation_route` key the script already writes and Wave 5 already keeps. The result: a resumed run, a `--revise` run or a coordinator that forgets something cannot reopen a regeneration or repeat the Medium pass. It adds one contract key, leaves `gate` alone, and is the only variant whose blocker process never needs a fourth review.

## Steelman of the others

**B.** B's strongest case is cost and compatibility. Its `route` signature only appends arguments, so every existing positional call and CLI test keeps working. Each "later review" signal fails toward `surgical`, never toward `regenerate`. `mark` and `gate` stay untouched, and the script change is about 45 lines. B also checked the plugin twins with `cmp`, caught the SubagentStart helper-file correction, and is the only variant with a fallback for Medium ids it cannot read (skip the pass and record it). For a fix of this size, "reuse every existing mechanism and delete the dead cap" is a serious engineering position.

**C.** C's strongest case is durability. All state (`review_number`, `medium_pass_used`, `review_pending`) is persisted, and `gate` refuses a replacement package whose review is still pending. It also refuses to guess a fresh budget when lineage evidence is missing (`E-REMEDIATE-STATE`), and its tests inject failures and check idempotence. C is also right on two points the others miss. A forced `surgical` with zero blockers should not hand the reviser an empty blocker brief (C maps it to `medium` or `none`). And S3 literally says "never run a fourth review", so the Medium final review needs an explicit exception somewhere.

## Strengths of my variant

1. **The first-review signal already exists and already survives.** `mark` writes `remediation_route` on a regenerate link (`remediate.py:651`). `place` writes `remediation_route: surgical` (`remediate.py:761`). Wave 5 is told to keep every line of `remediation_route` (`SKILL.md:109`). So A needs no new writer and no coordinator memory to know "not first". By contrast, `regenerations`, B's cross-run veto, is not in that Wave 5 keep-list (`SKILL.md:109`).
2. **Stale callers fail loudly.** Today `_cmd_route` passes seven positional arguments (`remediate.py:126-134`). A makes `first_review` keyword-only and required, so an un-updated caller gets a `TypeError` instead of first-review behaviour that silently allows a forbidden regeneration.
3. **The cap becomes code.** Today `route` has no fix-cycle cap at all (`remediate.py:100-112`); the cap lives only in prose. A's row R1 enforces it in `route` ahead of every forced row, including an owner order, matching "never pass open blocking findings" (`pragmatic.md:320`).
4. **The blocker process never reaches a fourth review.** A counts a regeneration as one fix cycle, so regenerate, surgical, then escalate is at most 3 blocker-process reviews (`pragmatic.md:320`). C agrees (X-001); B's longest chain is 4.
5. **One place to add future lineage keys.** `_read_lineage` generalises `_read_regenerations` (`remediate.py:587-608`), and one `LINEAGE_KEYS` loop replaces the single-key carry in `place` (`remediate.py:734-736,762`). A future lineage key is a one-line change, not a third copy-pasted reader.
6. **O8 keeps its pinned prefix.** The order check requires each bullet to start with `- {date} ({oid}):` (`tests/skills/test_worker_contract.py:4639`). A keeps `- 2026-12-03 (O8):` and only changes the limit tuple at `:4596-4600`.
7. **Code and docs cannot drift apart silently.** `test_remediation_ref_rows_match_route` checks that the R1-R11 row ids in REF section 1 equal the row ids in the `route` source (OQ-7). Neither B nor C has a mechanical check of this kind.
8. **Contradictory state is refused.** `first_review` together with `cycles > 0` or `medium_pass_used` raises `ValueError` (truth-table row 21). A mismatch between what the coordinator says and what the package says therefore stops the run instead of being silently resolved.

## Weaknesses found in the others

1. **B lets the blocker process run a fourth review.** B's longest chain is "review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4, then `escalate`" (B section 1 Notes), and B leaves S3 unchanged. S3 says "never run a fourth review" (`pragmatic.md:320`). So B's design contradicts a rule that is copied verbatim into 11 files (`test_review_severity_rule.py:181-204`).
2. **B's safety claim about `gate` is false.** B says the placed package "has no digest, so `gate` refuses it (`:1067-1072`)". In the code, `:1067` refuses only when a verdict is present without a digest. A package with neither is classed `unreviewed` (`remediate.py:1073-1078`), and the gate result stays `"ok"` and merely lists it under `unreviewed` (`remediate.py:1236-1243`).
3. **B's first-review test rests on four coordinator-held flags.** B's own risk 1 admits that a forgotten `--fix-cycles` "is then a possible regeneration after a surgical cycle". Its OQ-3 admits that a `--revise` of a surgically placed package "may regenerate". Both regenerate after a non-first review, which REQ-1319008 forbids ("Regeneration is chosen only after the first review", `issue-summary.md:59`).
4. **B escalates on an illegal force.** A forced `regenerate` at a later review prints `escalate`, true, even when blockers are within budget (B row 17). An unattended worker then stops with `DECISION NEEDED` when a surgical repair was available.
5. **C breaks the O8 pin.** C's O8 starts "- 2026-12-03 (O8), revised by the owner's 2026-12-12 decision:". `bullet.startswith(f"- {date} ({oid}):")` fails on that (`tests/skills/test_worker_contract.py:4639`).
6. **C's state machine is wider than the issue.** C adds three contract keys, four `mark` flags including a new PASS-writing path, and `place` calling `mark` internally, at 180-260 script lines (C section 8). It also refuses `--revise` when lineage evidence is missing, which can block old packages that work today. That much new state is more surface to keep correct than the owner's four rules need.
7. **C rechecks prior Medium ids** ("Check prior Medium repairs", C step 7). It keeps the S2 substring "Medium and Note findings are not rechecked in later rounds" only by prefixing "Outside that workflow exception". The pin still passes (`test_implement_severity_static.py:510`), but the sentence's meaning has changed.

## Concessions

1. A's breaking signature and removed CLI flags (`--regenerated-already`, `--regenerations`, `remediate.py:1322-1329`) mean more test churn than B, and any outside caller of those flags breaks.
2. `--cycles` still comes from the coordinator's memory. A reduces the trusted coordinator input to this one value but does not remove it (A-001).
3. A leaves S3 unedited. After two surgical cycles, the Medium pass's final review is the fourth review overall, which S3's literal text (`pragmatic.md:320`) forbids. A records the exception in REF and S2 only; C's scoped S3 clause covers this better.
4. A has no fallback for unreadable Medium ids (C-012); B's skip-and-record fallback should be adopted.
5. A forced `surgical` with zero blockers prints `surgical`, true (R5), which can produce an empty blocker brief. C's mapping to `medium` or `none` is safer (C-013).
6. The `review: final` header overrides the RE-REVIEW prompt's "no other header variant" rule (K4).
7. Reading "first review" from the lineage means a `--revise` of any repaired package never regenerates, even with 20 blockers (K2).
8. An interrupted run leaves an `unreviewed` placed package that `gate` lists but does not refuse (`remediate.py:1073-1078`). Today's surgical route already behaves this way, and A does not fix it.

## Shared assumptions

- A-001: QUALIFY. A narrows the coordinator-held input to `--cycles`, bounded by validation (`cycles <= 2`). First-review status and Medium-pass use are read from the package, not from memory.
- A-002: QUALIFY. Not verified in any variant. A should adopt B's skip-and-record fallback so that a missing Medium id cannot produce an empty Medium brief.
- A-003: QUALIFY. Routing the final review needs only its blocking (B) and Medium (M) counts. The final-review brief should state that `finding_counts` is required, rather than assume it.
- A-004: QUALIFY. Grep in this run found more S3 pins: `CANONICAL_CAP_TEXT` in S3 (`test_review_severity_rule.py:251-252`), and the at-cap and fourth-review wording in the spec-panel loop (`test_review_loop_extension.py:76,93`). A's edits do not touch them, but no variant ran the tests.
- A-005: QUALIFY. One final `mark` is correct, because `gate` compares the digest of the final plan. An interrupted run is still reported as `unreviewed`, not refused (`remediate.py:1236-1243`); this predates the change.
- A-006: QUALIFY. REQ-1319008 (`issue-summary.md:59`) supports the lineage reading for "after a regeneration". Whether a `--revise` of a surgically repaired plan may regenerate is an owner question (A's K2, B's OQ-3).

## Per-point positions

| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | A | 60 | A required lineage input fails loudly for stale callers; B's append-only signature is cheaper but silently defaults to "first" |
| S-002 | A | 70 | One additive key that piggybacks on the existing `remediation_route`; C's three keys plus a gate change exceed the four rules |
| S-003 | A | 70 | Cap row ahead of every forced row, including an owner order; today `route` has no cap (`remediate.py:100-112`) |
| S-004 | B | 55 | `place --route medium` matches the `remediation_route` value it writes; A's `--pass` is equivalent; C's internal `mark` call is too wide |
| S-005 | A | 60 | `refs/return-contract.md` must document any new key; B adds `medium_pass` without updating it |
| S-006 | B | 60 | Smallest script change; A is close (+55/-30); C's 180-260 lines is out of proportion |
| C-001 | A | 70 | Read from a key that `mark`, `place` and the Wave 5 keep-list already maintain (`SKILL.md:109`) |
| C-002 | A | 65 | Audit-only counter: B's veto depends on `regenerations`, which the Wave 5 keep-list does not name |
| C-003 | A | 65 | `route` reads the key itself, so the coordinator cannot forget to pass it |
| C-004 | C | 60 | An explicit `pass_kind` plus duplicate and extra-id rejection is the most testable separation; A is close |
| C-005 | A | 55 | Minimal appended clause keeps all three pinned substrings with their meaning; B is equivalent; C changes the meaning |
| C-006 | A | 55 | Also says the final review reports Medium findings without repairing them |
| C-007 | A | 65 | A dated note preserves a design record dated 2026-11-17; C's 25-40 line rewrite blurs history |
| C-008 | A | 55 | Follows the doc's own recipe; leaves the v6.0.0 snapshot table intact |
| C-009 | A | 60 | One trigger, "`route` prints `escalate` or the gate refuses", covers every stop |
| C-010 | C | 55 | Failure injection and idempotence tests; A's ref-row equality test should be added on top |
| C-011 | B | 70 | The only variant that checked twin equality with `cmp` |
| C-012 | B | 65 | Skip-and-record is the right fallback; A has none; C's refusal is too blunt |
| C-013 | C | 55 | Forced surgical with zero blockers should never produce an empty blocker brief |
| X-001 | A | 70 | Counting a regeneration as a cycle keeps the blocker process within `pragmatic.md:320`; B allows 4 reviews |
| X-002 | A | 65 | Grading only the changed hunks keeps "not rechecked in later rounds" true in meaning, not just as a substring |
| X-003 | C | 55 | An illegal force should fall back to the automatic route; B's escalate stops a worker needlessly; A's owner path is an open question |
| X-004 | A | 95 | Fact check: C's prefix fails `test_worker_contract.py:4639`; A and B both pass |
| X-005 | C | 55 | The Medium final review can be the fourth review overall, so S3 needs a scoped exception; A and B leave the literal contradiction |
| X-006 | A | 60 | Minimal change to the writers; B's claim that `gate` refuses the package is false (`remediate.py:1073-1078`); C's pending key is real but wide |
| X-007 | A | 55 | Lineage never reopens a regeneration; B may regenerate after a repair; C refuses old packages |
