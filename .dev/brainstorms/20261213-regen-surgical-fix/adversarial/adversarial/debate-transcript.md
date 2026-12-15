# Adversarial Debate Transcript

## Metadata

- Depth: deep (blind mode on: advocates saw variants only as A, B, C)
- Rounds completed: Round 1 (parallel), Round 2 (sequential rebuttals A, B, C), Round 2.5 (invariant probe, one fault-finder), Round 3 (sequential final arguments A, B, C; run because the probe left 2 HIGH items UNADDRESSED, which blocks convergence at any vote agreement)
- Convergence achieved: 100% of 36 diff points by the majority rule (32 points of `diff-analysis.md` plus 4 residual points opened in Round 3); 30 of 32 agreed after Round 2, 32 of 32 after Round 3
- Convergence threshold: 0.75
- Focus areas: All
- Advocate count: 3 (A: architect persona; B: refactorer persona; C: qa persona)
- Source statements: the full text of every statement is included below, unedited except that its headings are demoted by two levels so that this file keeps one outline. The original files are `debate/round-1-{A,B,C}.md`, `debate/round-2-{A,B,C}.md`, `debate/round-3-{A,B,C}.md`; the briefs are `debate/advocate-brief.md`, `debate/round-2-brief.md`, `debate/invariant-probe-brief.md`, `debate/round-3-brief.md`.
- Taxonomy levels of the 32 diff points: L1 surface = 5, L2 structural = 11, L3 state mechanics = 16 (the Level column of `diff-analysis.md`; the six shared-assumption points were tagged L3 for A-001, A-002, A-003, A-005, A-006 and L2 for A-004). No level had zero coverage in any round, so no forced round ran.
- Shared-assumption omissions: none (every advocate answered A-001 to A-006 in Rounds 1 and 2; Round 3 answered the probe findings instead).


## Round 1: Advocate Statements

### Variant A advocate (round 1)

#### Round 1 statement: advocate for Variant A

##### Position summary

Variant A puts the facts that decide routing (is this a first review, was the Medium pass used) in the package contract and has `route` read them itself, using the `remediation_route` key the script already writes and Wave 5 already keeps. The result: a resumed run, a `--revise` run or a coordinator that forgets something cannot reopen a regeneration or repeat the Medium pass. It adds one contract key, leaves `gate` alone, and is the only variant whose blocker process never needs a fourth review.

##### Steelman of the others

**B.** B's strongest case is cost and compatibility. Its `route` signature only appends arguments, so every existing positional call and CLI test keeps working. Each "later review" signal fails toward `surgical`, never toward `regenerate`. `mark` and `gate` stay untouched, and the script change is about 45 lines. B also checked the plugin twins with `cmp`, caught the SubagentStart helper-file correction, and is the only variant with a fallback for Medium ids it cannot read (skip the pass and record it). For a fix of this size, "reuse every existing mechanism and delete the dead cap" is a serious engineering position.

**C.** C's strongest case is durability. All state (`review_number`, `medium_pass_used`, `review_pending`) is persisted, and `gate` refuses a replacement package whose review is still pending. It also refuses to guess a fresh budget when lineage evidence is missing (`E-REMEDIATE-STATE`), and its tests inject failures and check idempotence. C is also right on two points the others miss. A forced `surgical` with zero blockers should not hand the reviser an empty blocker brief (C maps it to `medium` or `none`). And S3 literally says "never run a fourth review", so the Medium final review needs an explicit exception somewhere.

##### Strengths of my variant

1. **The first-review signal already exists and already survives.** `mark` writes `remediation_route` on a regenerate link (`remediate.py:651`). `place` writes `remediation_route: surgical` (`remediate.py:761`). Wave 5 is told to keep every line of `remediation_route` (`SKILL.md:109`). So A needs no new writer and no coordinator memory to know "not first". By contrast, `regenerations`, B's cross-run veto, is not in that Wave 5 keep-list (`SKILL.md:109`).
2. **Stale callers fail loudly.** Today `_cmd_route` passes seven positional arguments (`remediate.py:126-134`). A makes `first_review` keyword-only and required, so an un-updated caller gets a `TypeError` instead of first-review behaviour that silently allows a forbidden regeneration.
3. **The cap becomes code.** Today `route` has no fix-cycle cap at all (`remediate.py:100-112`); the cap lives only in prose. A's row R1 enforces it in `route` ahead of every forced row, including an owner order, matching "never pass open blocking findings" (`pragmatic.md:320`).
4. **The blocker process never reaches a fourth review.** A counts a regeneration as one fix cycle, so regenerate, surgical, then escalate is at most 3 blocker-process reviews (`pragmatic.md:320`). C agrees (X-001); B's longest chain is 4.
5. **One place to add future lineage keys.** `_read_lineage` generalises `_read_regenerations` (`remediate.py:587-608`), and one `LINEAGE_KEYS` loop replaces the single-key carry in `place` (`remediate.py:734-736,762`). A future lineage key is a one-line change, not a third copy-pasted reader.
6. **O8 keeps its pinned prefix.** The order check requires each bullet to start with `- {date} ({oid}):` (`tests/skills/test_worker_contract.py:4639`). A keeps `- 2026-12-03 (O8):` and only changes the limit tuple at `:4596-4600`.
7. **Code and docs cannot drift apart silently.** `test_remediation_ref_rows_match_route` checks that the R1-R11 row ids in REF section 1 equal the row ids in the `route` source (OQ-7). Neither B nor C has a mechanical check of this kind.
8. **Contradictory state is refused.** `first_review` together with `cycles > 0` or `medium_pass_used` raises `ValueError` (truth-table row 21). A mismatch between what the coordinator says and what the package says therefore stops the run instead of being silently resolved.

##### Weaknesses found in the others

1. **B lets the blocker process run a fourth review.** B's longest chain is "review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4, then `escalate`" (B section 1 Notes), and B leaves S3 unchanged. S3 says "never run a fourth review" (`pragmatic.md:320`). So B's design contradicts a rule that is copied verbatim into 11 files (`test_review_severity_rule.py:181-204`).
2. **B's safety claim about `gate` is false.** B says the placed package "has no digest, so `gate` refuses it (`:1067-1072`)". In the code, `:1067` refuses only when a verdict is present without a digest. A package with neither is classed `unreviewed` (`remediate.py:1073-1078`), and the gate result stays `"ok"` and merely lists it under `unreviewed` (`remediate.py:1236-1243`).
3. **B's first-review test rests on four coordinator-held flags.** B's own risk 1 admits that a forgotten `--fix-cycles` "is then a possible regeneration after a surgical cycle". Its OQ-3 admits that a `--revise` of a surgically placed package "may regenerate". Both regenerate after a non-first review, which REQ-1319008 forbids ("Regeneration is chosen only after the first review", `issue-summary.md:59`).
4. **B escalates on an illegal force.** A forced `regenerate` at a later review prints `escalate`, true, even when blockers are within budget (B row 17). An unattended worker then stops with `DECISION NEEDED` when a surgical repair was available.
5. **C breaks the O8 pin.** C's O8 starts "- 2026-12-03 (O8), revised by the owner's 2026-12-12 decision:". `bullet.startswith(f"- {date} ({oid}):")` fails on that (`tests/skills/test_worker_contract.py:4639`).
6. **C's state machine is wider than the issue.** C adds three contract keys, four `mark` flags including a new PASS-writing path, and `place` calling `mark` internally, at 180-260 script lines (C section 8). It also refuses `--revise` when lineage evidence is missing, which can block old packages that work today. That much new state is more surface to keep correct than the owner's four rules need.
7. **C rechecks prior Medium ids** ("Check prior Medium repairs", C step 7). It keeps the S2 substring "Medium and Note findings are not rechecked in later rounds" only by prefixing "Outside that workflow exception". The pin still passes (`test_implement_severity_static.py:510`), but the sentence's meaning has changed.

##### Concessions

1. A's breaking signature and removed CLI flags (`--regenerated-already`, `--regenerations`, `remediate.py:1322-1329`) mean more test churn than B, and any outside caller of those flags breaks.
2. `--cycles` still comes from the coordinator's memory. A reduces the trusted coordinator input to this one value but does not remove it (A-001).
3. A leaves S3 unedited. After two surgical cycles, the Medium pass's final review is the fourth review overall, which S3's literal text (`pragmatic.md:320`) forbids. A records the exception in REF and S2 only; C's scoped S3 clause covers this better.
4. A has no fallback for unreadable Medium ids (C-012); B's skip-and-record fallback should be adopted.
5. A forced `surgical` with zero blockers prints `surgical`, true (R5), which can produce an empty blocker brief. C's mapping to `medium` or `none` is safer (C-013).
6. The `review: final` header overrides the RE-REVIEW prompt's "no other header variant" rule (K4).
7. Reading "first review" from the lineage means a `--revise` of any repaired package never regenerates, even with 20 blockers (K2).
8. An interrupted run leaves an `unreviewed` placed package that `gate` lists but does not refuse (`remediate.py:1073-1078`). Today's surgical route already behaves this way, and A does not fix it.

##### Shared assumptions

- A-001: QUALIFY. A narrows the coordinator-held input to `--cycles`, bounded by validation (`cycles <= 2`). First-review status and Medium-pass use are read from the package, not from memory.
- A-002: QUALIFY. Not verified in any variant. A should adopt B's skip-and-record fallback so that a missing Medium id cannot produce an empty Medium brief.
- A-003: QUALIFY. Routing the final review needs only its blocking (B) and Medium (M) counts. The final-review brief should state that `finding_counts` is required, rather than assume it.
- A-004: QUALIFY. Grep in this run found more S3 pins: `CANONICAL_CAP_TEXT` in S3 (`test_review_severity_rule.py:251-252`), and the at-cap and fourth-review wording in the spec-panel loop (`test_review_loop_extension.py:76,93`). A's edits do not touch them, but no variant ran the tests.
- A-005: QUALIFY. One final `mark` is correct, because `gate` compares the digest of the final plan. An interrupted run is still reported as `unreviewed`, not refused (`remediate.py:1236-1243`); this predates the change.
- A-006: QUALIFY. REQ-1319008 (`issue-summary.md:59`) supports the lineage reading for "after a regeneration". Whether a `--revise` of a surgically repaired plan may regenerate is an owner question (A's K2, B's OQ-3).

##### Per-point positions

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

### Variant B advocate (round 1)

#### Round 1 statement: advocate for Variant B

##### Position summary
B is the lowest-risk way to build the owner's rules. Its `route()` signature only adds parameters at the end, so no existing call breaks. It reuses the existing `reserve`/`prepare`/`archive`/`place` chain with one new `place --route` value, adds one contract key, and deletes the dead `REGEN_CAP`. I concede three real holes: a dropped "later" signal fails toward a regeneration, B's claim that `gate` refuses an unreviewed placed package is false, and B's regenerate chain allows a fourth review. Each one can be closed with a small, targeted addition rather than by adopting A's breaking signature or C's new state machine.

##### Steelman of the others
**A.** A's strongest idea is that "first review" is a fact about the package's history, not something the coordinator has to remember. `route --package` reads `remediation_route` and `medium_pass` from the contract, so a resumed run, a `--revise` run or a coordinator that forgets a flag cannot reopen a regeneration. This targets the very failure the issue describes. A also counts a regeneration as a fix cycle, which keeps S3's "never run a fourth review" (`pragmatic.md:320`) literally true. And it makes the cap row R1 run before every forced row, which is the simplest place for it.

**C.** C's strongest idea is that a placed but unreviewed package must not look publishable. Its `review_pending` key, with a `gate` refusal, closes a gap that A and B leave open (see weakness B-1 below). C is also the only variant that handles `--forced surgical` with zero blockers correctly: it prints `medium` or `none`, never an empty blocker brief. It is also the only one that lets a stale forced `regenerate` fall back to the automatic route at a later review instead of escalating a plan that may be clean. Its failure-injection and idempotence tests are the most thorough.

##### Strengths of my variant
1. **Append-only signature.** Today's `_cmd_route` calls `route` with seven positional arguments (`remediate.py:126-134`). B adds `fix_cycles=0, medium_pass_used=False` after `owner_order`, so those calls and every existing test row still bind. A's required keyword-only `first_review` breaks every one of them on purpose.
2. **No change to the writers.** `mark` keeps `--route` with `choices=("regenerate",)` (`remediate.py:1387`). The `regenerations` counter keeps its writer, `mark`'s link call (`remediate.py:653-665`), and `place` keeps carrying it forward (`remediate.py:734-736,762`). Only the literal `remediation_route: surgical` at `remediate.py:761` becomes a parameter.
3. **Deletes dead code instead of keeping it.** Once a regeneration requires `regenerations == 0`, the `REGEN_CAP = 3` branch (`remediate.py:66-68,100-101`) can never be reached, so B deletes the constant and its test. A deletes it too. C keeps `G` as a veto, which amounts to the same thing.
4. **The smallest change.** About 45 lines in `remediate.py`, against A's +55/-30 and C's 180-260. B adds one contract key (`medium_pass: used`) against C's three, and it does not change the "mark once" rule (`refs/remediation.md:51,57`), which C has to rewrite.
5. **S2 changes by one appended clause.** The pinned substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL." (`test_implement_severity_static.py:509-511`) all survive, and "not rechecked" stays literally true because the final review lists the repaired Medium ids as context only. C has to rewrite S2 and S3, and it rechecks those ids.
6. **O8 keeps the pinned prefix.** `_check_standing_orders` asserts `bullet.startswith(f"- {date} ({oid}):")` (`test_worker_contract.py:4639`). B's O8 keeps `- 2026-12-03 (O8):` and the key phrase "no plan is pushed with any open blocker" (`:4595`).
7. **Unreadable Medium ids degrade safely.** If a review reports M >= 1 but no Medium id can be read, B skips the pass, records one `unresolved` line and routes to `none`. A clean plan is never blocked by a parsing miss. A has no fallback. C refuses the whole remediation.
8. **The scenario test pins the invariants.** `test_review_sequences_walk_route` asserts that `regenerate` appears at most once and only at step 1, and that `medium` appears at most once, across six whole sequences. These are the owner's rules stated as properties, not as single rows.

##### Weaknesses found in the others
1. **A, breaking signature.** "`first_review` is keyword-only and required: every old positional call ... fails loudly". This also removes `--regenerated-already` and `--regenerations` from the command line. Every `test_route`/`test_cli_*` row has to be rewritten, and any prose or in-flight coordinator that uses the old flags stops working, for a gain that an optional flag could deliver (see per-point S-001).
2. **A, owner order beats the first-review rule.** Row 18 (forced `regenerate` with owner order at a later review gives `regenerate`, true) lets a flag reopen the owner's settled "regeneration only after the first review". A itself parks this as Q2.
3. **A, dead carry.** A's `mark` regenerate link carries `medium_pass` forward. A regeneration can only follow the first review, and the Medium pass can only follow it, so no package that gets regenerated can carry `medium_pass: used`. The carry never fires.
4. **A, header conflict it names itself.** The final review writes `review: final`, which the RE-REVIEW prompt's "Use no other header variant" forbids (A's K4).
5. **C, O8 fails the existing order check.** C's text opens "- 2026-12-03 (O8), revised by the owner's 2026-12-12 decision:". It does not start with `- 2026-12-03 (O8):`, so `_check_standing_orders` fails (`test_worker_contract.py:4639`).
6. **C, S3 edited in 11 copies.** C changes "never run a fourth review" (`pragmatic.md:320`) to "never run a fourth blocker-process review" in every verbatim copy. The cap wording pinned at `test_review_severity_rule.py:237` survives, but this widens a change the owner limited to the workflow plan review across eleven files that serve other loops.
7. **C, too much state for a routing fix.** C adds `mark` flags `--review-number --medium-pass-used --review-pending --review-pass`, has `place` call `mark` internally, and replaces "mark once" with one `mark` per review. That rewrites the verdict flow the brief protects ("`mark` stays the one writer of verdict keys"), all to close one gap that a single `gate` condition can close.
8. **C, the budget never resets.** "Never reset the budget on a new package or a new invocation." A `--revise` run on a package left at C = 2 escalates immediately, with no repair. That is a behaviour change nobody asked for. A explicitly rejects it ("a `--revise` run must start a new loop").
9. **C, rechecking Medium ids.** The final review brief carries the "prior Medium ids" and checks them. That is why C must rewrite S2 to "Outside that workflow exception, Medium and Note findings are not rechecked". It is a wider wording change than the owner's decision needs.

##### Concessions
1. **A dropped signal fails toward `regenerate`, not toward `surgical`.** B's section 1 says that a coordinator who forgets a flag "can at worst lose a regeneration it was owed". That is backwards. When every "later" signal is absent, `route` treats the review as a first review, and a first review may regenerate. B's own risk 1 admits this. Minimal fix: add an optional `--package` to `route`. When it is given, the presence of `supersedes` or `remediation_route` in that contract counts as a fifth "later" signal. Old calls still work, and A's lineage guarantee applies wherever the coordinator passes the path.
2. **B's `gate` claim is false.** B says the placed package "has no digest, so `gate` refuses it (`:1067-1072`)". Those lines refuse only when a verdict is present without a digest. A placed package has neither, so `_gate_package` returns `unreviewed` with no refusal (`remediate.py:1073-1078`), and `gate` reports `status: ok` with the package listed under `unreviewed` (`remediate.py:1236-1243`). Minimal fix, with no new key: `gate` refuses a contract that has `supersedes` but no `reviewed_plan_sha256`. C's pending idea gets the same protection from keys `place` and `mark` already write (`remediate.py:650,761`). This needs checking against older packages that may have `supersedes` but no digest.
3. **The regenerate chain allows a fourth review.** B's longest chain is review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4. `pragmatic.md:320` says "never run a fourth review", and `refs/remediation.md:57` counts the first review in the 3. A and C count the regeneration as a cycle. I now judge that reading more faithful to S3 and to "within the existing caps".
4. **A forced `regenerate` at a later review prints `escalate`, even when the plan is clean.** B's later branch returns `escalate`, true, before it looks at `blocking`, so a `--remediate regenerate` run whose second review is clean still escalates. Today's code behaves the same way (`remediate.py:110-111`), but C's fallback to the automatic route is better.
5. **`--forced surgical` with zero blockers prints `surgical`, true** (C-013). That sends a blocker brief with no blocker ids, which is exactly the hazard B used to reject a scope flag. C is right here.
6. **B misses `refs/return-contract.md`.** B adds the `medium_pass` key without documenting it in the contract reference. A and C both list that file.
7. **B mixes two readings of "first review".** For regenerations, B uses the package's history (`regenerations`). For surgical cycles and the Medium pass, it uses the current run (OQ-3). Concession 1's `--package` signal settles this in favour of package history.

##### Shared assumptions
- A-001: QUALIFY. B depends on the coordinator's flags the most. Concession 1's optional `--package` would move the "later" signal onto contract keys and leave only `--fix-cycles` as caller memory.
- A-002: QUALIFY. Not verified in any variant. B's skip-and-record fallback (strength 7) makes a miss safe, and A and C should adopt it.
- A-003: ACCEPT. `refs/remediation.md:36` already takes later-cycle counts from the re-reviewer card's findings block, counted the same way, and a Medium count from a review limited to changed hunks is still a count.
- A-004: QUALIFY. `test_review_loop_extension.py:93` ("never start a fourth review") and `test_review_severity_rule.py:237` (the pinned cap text) also pin wording near S3. A and B leave S3 alone, but C's S3 edit has to be checked against both.
- A-005: QUALIFY. One final `mark --review-digest` hashes the final plan correctly (`remediate.py:666-671`), but only on the happy path. If a run is interrupted after `place`, `gate` returns `ok` with the package marked `unreviewed` (`remediate.py:1073-1078`). See concession 2.
- A-006: QUALIFY. No variant cites the owner on this. Reading it as package history is safer, and B should adopt it through the `--package` signal (concession 1). The owner should confirm it for the `--revise` case (B's OQ-3).

##### Per-point positions
| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | B | 75 | The append-only signature keeps `remediate.py:126-134` calls and test rows working; take A's lineage read as an optional `--package`, not as a required breaking keyword |
| S-002 | B | 65 | One key, written by `place`. A's extra carry in `mark`'s link can never fire. C's three keys exceed the need |
| S-003 | A | 60 | The cap as row 1, ahead of every forced row, is simplest to read. B gets the same result only because `fix_cycles` is 0 at a first review |
| S-004 | B | 70 | `place --route` alone; `mark` stays at `choices=("regenerate",)` (`remediate.py:1387`); C makes `place` call `mark` and adds four flags |
| S-005 | C | 60 | `return-contract.md`, the user guide and the plugin twins all need edits, and C alone lists all three and asks for scope clearance |
| S-006 | B | 75 | About 45 script lines against 180-260 for the same owner rules |
| C-001 | A | 65 | Reading history from the contract survives a dropped flag. B's derived signals fail toward regenerate (concession 1) |
| C-002 | B | 60 | Keep the counter as the cross-run veto with no writer change. A keeps a writer that nothing reads |
| C-003 | A | 55 | `route` reading `medium_pass` from the package removes one coordinator-carried flag. B's write side is otherwise the same |
| C-004 | C | 60 | An explicit `pass_kind` plus a fix-map check for extra, missing or duplicate ids is the tightest separation, and it adds no permissions |
| C-005 | A | 55 | Near tie with B: one appended clause each. A's "after no blocking finding is open" uses the grading term. C's rewrite is wider |
| C-006 | B | 60 | One clause added and the rest unchanged, which keeps the pinned substrings with the least edit |
| C-007 | B | 70 | A dated note after the table keeps the design record true. C rewrites 25-40 lines of history |
| C-008 | A | 55 | Leaves the snapshot table alone and follows the doc's own change recipe. B edits a row in that historical table |
| C-009 | C | 60 | A generic "exhausted budget or refused gate" trigger. B's forced-regenerate trigger exists only because of its X-003 choice |
| C-010 | C | 55 | Failure-injection and pending-gate tests are missing from A and B. Add B's at-most-once invariants to them |
| C-011 | B | 55 | B alone claims to have compared the pairs with `cmp`. I did not re-check that in this run |
| C-012 | B | 70 | Skip and record keeps a clean plan moving. A has no fallback. C's refusal blocks the run |
| C-013 | C | 75 | A forced surgical route with zero blockers must print `medium` or `none`, never an empty blocker brief |
| X-001 | A | 65 | Counting the regeneration as a cycle keeps `pragmatic.md:320` "never run a fourth review" true (concession 3). C agrees |
| X-002 | B | 65 | Not rechecking the Medium ids keeps `pragmatic.md:319` true as written. A agrees. C must rewrite S2 |
| X-003 | C | 70 | A stale forced `regenerate` should fall back to the automatic route. B escalates a clean plan. A lets owner order break the first-review rule |
| X-004 | B | 95 | Fact check: `test_worker_contract.py:4639` requires `- 2026-12-03 (O8):`. A and B keep it, C breaks it |
| X-005 | A | 60 | Leave S3 alone. Counting the regeneration as a cycle leaves only the owner-exempted Medium final review outside it |
| X-006 | none | 60 | B's "no change" rests on a false premise (`remediate.py:1073-1078`, `:1236-1243`). C's pending key is heavier than needed. One `gate` condition (`supersedes` present, digest absent) is missing from all three |
| X-007 | A | 60 | A `--revise` on a repaired package must not regenerate. History in the contract settles that. B's OQ-3 leaves it open, and C's refusal path is heavier |

### Variant C advocate (round 1)

#### Round 1 statement: advocate for Variant C
##### Position summary
Variant C is the strongest QA foundation because it tests the whole repair sequence, including interrupted placement, resumed work, and a blocker introduced by the Medium pass—not just the route returned for one review. Adopt its explicit state transitions and failure tests, but correct its two confirmed wording regressions and close the placement-before-state-write gap before implementation.

##### Steelman of the others
Variant A makes the strongest case for a small, reliable state source: read the reviewed package directly instead of trusting the coordinator to remember flags. Its required first-review input exposes outdated callers, and its existing route marker identifies a surgical predecessor without adding a review counter. Its appended wording exception and preserved O8 prefix also reduce avoidable test churn.

Variant B makes the strongest compatibility case: preserve existing calls, reuse the copy/archive/place chain, and add only the state needed for Medium single-use. Its scenario invariants—regeneration only at the beginning and Medium surgery at most once—are valuable. It also explicitly notices missing Medium ids rather than assuming every report is well formed.

##### Strengths of my variant
1. C §7 tests boundaries, forced precedence, complete sequences, rollback, idempotent links, and legacy contracts. In particular, its sequence ending with a new final-review blocker at C=2 must escalate rather than replenish the budget; another begins with Medium surgery at C=0 and permits a subsequent blocker repair without a second Medium pass.
2. C's pending-review gate addresses a real gap, not hypothetical extra protection. The current package check labels a verdict-free, digest-free contract unreviewed without adding a refusal, and the outer gate returns ok when refusals are empty: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1067-1078 and :1233-1243. Missing digest alone is not the safeguard B claims.
3. C §2 makes lost history an error rather than a fresh allowance. A persisted consumed budget and Medium-used marker survive replacement; contradictory predecessor evidence stops automatic repair. C §9 also admits that an interrupted review cannot safely be replayed solely from counters.
4. C §§1,4 define negative cases that A/B leave weaker: forced surgical with no eligible finding does nothing; a later forced regeneration falls back to legal automatic routing; mixed grades, unknown ids, duplicate ids, and incomplete fix maps cannot reach archive. These are explicit acceptance checks, not inferred agent behavior.
5. C scopes the shared wording honestly: its S3 separates the blocker-review cap from the explicitly permitted Medium final review. Updating S3 is not forbidden by the implementation-severity pin, which constrains S2 and S4, not S3: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_implement_severity_static.py:504-515. All eleven copies still need identical S1–S3: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_rule.py:197-204.

##### Weaknesses found in the others
1. A's §1 truth-table row 18 explicitly permits later regeneration with an owner order. Its strongest argument is preserving the existing override, but the settled seed requires later reviews never to regenerate; C preserves the first-review override without retaining that later escape hatch.
2. B's §2 says the absent digest makes gate refuse until final marking. The actual conditions cited above distinguish unreviewed from refused. Its smallest-change argument therefore depends on a false safety premise; acceptance needs an interrupted-placement gate test, not merely the happy-path final digest test.
3. B §9 itself concedes that forgotten flags can cause regeneration after surgery. Its four-signal defense helps regenerated chains, but B's surgical-only revised package can still appear first when history is absent from the supplied flags. A is stronger here than B; C adds reconstruction and explicit refusal instead of guessing.
4. B §3 says to skip Medium repair and treat the route as none when ids cannot be read. That is honest reporting, but it silently turns the required repair into optional work. Missing ids require an explicit failed prerequisite, not a success-equivalent route.
5. A/B §4 prohibit checking the repaired Medium ids in the final review. Their strongest argument is avoiding another cleanup loop, but inspection is not another repair pass: a selected fix can be rejected or ineffective. C checks the selected repairs and changed dependencies once, then reports remaining Medium findings without another edit.
6. B §1 explicitly allows four blocker-process reviews after regeneration; A/B retain an unqualified no-fourth-review shared rule while adding an outside-cap final review. C's scoped cap wording is clearer. Counting regeneration and reconstructing historical cycles still need pinned scenario expectations, not claims that the owner explicitly settled every accounting detail.

##### Concessions
1. C's proposed O8 prefix is wrong. The standing-order checker requires the date/id immediately followed by a colon: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py:4632-4642. Use A/B's preserved prefix and put the superseding decision inside the bullet; do not weaken the checker.
2. C's proposed Medium bullet does not preserve the exact no-issue-without-answer sentence required by /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py:128-133. Its claim that this test remains green is false as written. Prefer A's smaller bullet edit, or retain the exact required sentence while applying C's scoped exception.
3. C adds substantially more mutation paths than A/B: per-review marking, placement state marking, PASS clearing, and new gate checks. Each adds regression risk. The pending marker must be present in the first emitted replacement contract, not written only by a later internal mark call; failure between those writes would recreate the unreviewed gap. C's existing failure-injection plan must cover that exact cut point.
4. Persisting both review ordinal and consumed cycles creates consistency obligations; monotonic values alone do not prove a valid transition. C needs tests for contradictory tuples and repeated completion calls, and must not claim its counters independently verify what a reviewer actually saw.
5. C's automatic reconstruction can unnecessarily refuse a valid legacy package. Keep legacy gate compatibility, explain the missing evidence precisely, and distinguish a resumed repair from an explicitly new plan. Its lifetime-budget interpretation is a design choice, not a quoted owner instruction.
6. A's direct package-state read is harder to misuse than C's coordinator-supplied routing flags. C should borrow that boundary where practical rather than claiming persistent fields alone prevent flag omission. None of these designs has demonstrated actual reviewer obedience.

##### Shared assumptions
A-001 QUALIFY — Coordinator fidelity remains a dependency; C can check stored transitions, but omitted or misreported flags still need cross-checks against package evidence.
A-002 REJECT — Reliable extraction on both report paths is not established; fixtures must prove unique graded ids and missing/ambiguous ids must stop the pass explicitly.
A-003 QUALIFY — Final and blocker re-review counts need a defined scoped report contract; missing counts must never be interpreted as zero findings.
A-004 REJECT — Unrun tests and a wording inventory cannot establish that no other pin exists; C already misses one verified Medium-bullet assertion.
A-005 REJECT — Final-only marking cannot preserve intermediate consumed state across interruption, and a digest proves current bytes, not independently that those bytes were reviewed.
A-006 QUALIFY — Lineage is the safer resume model, but the seed leaves state reconstruction open; do not present lineage lifetime or an unlimited-new-run reset as an explicit owner ruling.

##### Per-point positions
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



## Round 2: Rebuttals

### Variant A advocate (round 2)

#### Round 2 statement: advocate for Variant A

##### Response to criticisms

1. **"A's required keyword breaks every call and the CLI flags" (B weakness 1).** I keep this, on evidence. The only production caller of `route` is `_cmd_route` (`remediate.py:125-134`). The coordinator reaches `route` only through the CLI, and the prose that tells it how is changed in the same commit. So the churn lands in tests inside the allowed file. An old command line meets argparse's exit 2, and REF already says "On failure ... stop and report, do not improvise" (`refs/remediation.md:5`). Failing loudly is the intended behaviour, not a side effect.
2. **"An owner order lets a later review regenerate" (row 18; B weakness 2, C weakness 1).** Conceded. The owner's rule is "regeneration only after the first review" (seed brief, Problem Statement (1)), and A's own Q2 left the point open. Fix: R4 (drop a forced `regenerate` when the review is not first, printed `forced: false`) moves ahead of R2. An owner order can still force `surgical` or `none` ahead of the more-than-six clamp, and it can never get past the cap row R1.
3. **"The carry in `mark`'s regenerate link can never fire" (B weakness 3).** Conceded, once row 18 is gone. A Medium pass needs B = 0, and a first review with B = 0 and M >= 10 regenerates instead of taking the Medium pass. After a Medium pass the plan is placed with `remediation_route: medium`, so it can never be regenerated. I drop the carry, so `mark` is now unchanged.
4. **"The `review: final` header breaks the RE-REVIEW rule" (B weakness 4).** Partly conceded. The shared core says that N is PRIOR's number plus 1 and "Use no other header variant" (`document_review_loop_prompts.md:45`). After two surgical cycles, though, that rule would print `review: 4 of 3`, which is worse. A confines the override to the REF final-review brief and leaves the shared prompt file untouched. `route` learns "Medium pass used" from the package, not from the header, so no routing depends on that header.
5. **"A forbids checking the repaired Medium ids, but a fix can be ineffective" (C weakness 5).** The shared re-review core already limits the review surface to "the hunks changed against BASELINE ... plus the prior blocking findings". It says a finding outside that surface is never blocking, and it tells the reviewer to "list Medium and minor findings under follow-up candidates" (`document_review_loop_prompts.md:46,49`). A's final review uses exactly that surface. A botched or ineffective Medium fix sits on a changed hunk, so it is graded there as a new `origin=changed` finding. Nothing goes unseen, and S2's "not rechecked in later rounds" (`pragmatic.md:319`) stays true in meaning.
6. **"Marking only at the end loses intermediate state on interruption" (C, A-005).** The state A routes on is not written by the final `mark`. `place` writes `supersedes` and `remediation_route` in the one `_write_new` of the new contract (`remediate.py:758-763`). The regenerate link writes `remediation_route` in the link call made before routing (`remediate.py:650-651`), an order already pinned by PR 1214 (`test_workflow_remediation.py:1162-1166`). A resumed run therefore loses only `--cycles`. C's own concession 3, that the pending marker must be in the first emitted contract, describes exactly what the lineage keys already are.
7. **Holes I found in A myself.** (a) A coordinator that passes the wrong `--package` (the archived original) at a later review gets "first review". The `first_review` check with `cycles > 0` catches that after any blocker cycle, but not after a Medium pass at C = 0. Fix: `_cmd_route` refuses `E-REMEDIATE-SOURCE` when the package lies under `archive/` or its contract has `superseded_by`, which `archive` writes (`refs/remediation.md:48`). (b) A's claim that "the clamp sentence keeps its pinned wording" is false. Inserting "on the first review" breaks the exact substring at `test_workflow_remediation.py:1102-1106`. And A's rewrite of REF section 5 (`:84`) drops one of the two "a worker with no user applies the stop definition" phrases that `:1152` counts. Fix: keep that clause in the rewritten section-5 escalate sentence, and update the clamp pin in the allowed test file.

##### Updated assessment

**B** has moved toward A. In Round 1 it proposed an optional `--package` lineage signal, counting the regeneration as a cycle, and one `gate` condition. What still separates us is whether `--package` is optional or required, and whether `regenerations` serves as a veto. If `--package` is optional, a coordinator that forgets to pass it falls back to the four in-memory signals, which is the failure the issue describes. And once B adds its own concessions, its ~45-line size advantage mostly disappears. B is right on `place --route`, on the skip-and-record fallback, and on its at-most-once scenario invariants.
**C** has the best negative cases (C-013, X-003) and the best failure-injection tests. It conceded both pin breaks (O8 and the Medium bullet). Its central addition, `review_pending`, protects against something that a gate condition on keys `place` already writes in one atomic contract write protects against just as well (New evidence 1-4). That is cheaper than three new keys, four new `mark` flags and a second write path.

##### New evidence

1. `_gate_package` reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`remediate.py:1019-1022`); it never reads `supersedes`. A package with neither a verdict nor a digest is `unreviewed` and gets no refusal (`:1073-1078`). `gate` then prints `status: ok` and lists the package under `unreviewed` (`:1236-1243`). So for a package with `supersedes` and no digest, `gate` today returns `ok`.
2. `gate` checks only the live states: `TOUCHED_RE = ^\.dev/tasks/(to-do|done)/` (`remediate.py:804`). The intermediate placed packages of a multi-cycle chain are archived, so they are never gated. A "`supersedes` without a review" refusal therefore cannot fail a correct chain.
3. The owner's publish-ok record can lift only `E-PLAN-REVIEW-FAIL` refusals (`remediate.py:1188-1189`). The refusal code chosen for a new gate condition decides whether a legacy package can be released.
4. `mark` writes `review_verdict` only on `--review-fail` (`remediate.py:632-639`), and it writes `fix_cycles` whenever that flag is given (`:642-643`). A cleanly re-reviewed package from before this change therefore carries `fix_cycles` but no verdict. A placed package that was never reviewed carries neither.
5. The Wave 5 keep-list names seven keys, `supersedes`, `remediation_route`, `finding_counts`, `fix_cycles`, `review_verdict`, `open_blockers` and `reviewed_plan_sha256`, but not `regenerations`. However, Wave 5 "merges into the contract ... and never replaces the file" (`SKILL.md:109`). My Round 1 suggestion that `regenerations` is at risk there was overstated.
6. The Medium bullet's pins are: it starts with "- Among minor findings, one that describes a real but non-blocking weakness"; it contains "is Medium", "never fails a review" and "never appears in a reviser brief"; it contains the ask-once sentence, "no issue is created without the user's answer" and "only records the list" (`test_review_severity_mapping.py:123-133`). A's bullet keeps all of these. It still contains "never appears in a reviser brief" after the "outside the `/sc:workflow` plan review" clause.
7. The prose pins a change must update are all in `test_workflow_remediation.py`: `:1094-1097` (the usage line and `--regenerations`), `:1102-1106` (the clamp sentence), `:1115-1123` (the cap and the escalate-at-cap stop), `:1131-1132` (the SKILL counter sentences), `:1152` (the stop-definition phrase counted twice) and `:1187` (`route(7,0,0,regenerations=3)` gives `escalate`). No test pins `refs/remediation.md:3` or `:19`: a grep of `tests/` for their wording finds nothing.

##### Proposed resolution of the split points

- **S-001:** `route(blocking, label_high, medium, *, first_review, cycles=0, medium_pass_used=False, forced=None, owner_order=False)`. The CLI requires `--package <dir>` and `--cycles <0-2>`, and `--regenerated-already` and `--regenerations` are removed. `_cmd_route` reads `first_review` (no `remediation_route` key) and `medium_pass_used` (`medium_pass: used`) from the contract. It refuses `E-REMEDIATE-SOURCE` for a package under `archive/` or one with `superseded_by`, and refuses `first_review` together with `cycles > 0`.
- **S-002:** One new key, `medium_pass: used`. `place --route medium` writes it in the same single contract write as `supersedes` and `remediation_route: medium`. `place` carries it through `LINEAGE_KEYS = ("regenerations", "medium_pass")`, and `mark` is unchanged. Document it in `refs/return-contract.md` (`:20` gains `medium`, plus a new line for the key) and add `medium_pass` to the Wave 5 keep-list. No `review_number` and no `review_pending`.
- **C-002:** `regenerations` keeps its writers (`remediate.py:653-665,734-736,762`), and `route` no longer reads it. Delete `REGEN_CAP` and its test, and change the comment at `return-contract.md:27` to "audit only; `route` does not read it". Only `remediation_route` decides "not first": one source needs no rule for resolving contradictions between two.
- **X-002:** The final review uses the RE-REVIEW core with BASELINE = the archived plan from before the Medium pass, a surface of only the hunks the Medium pass changed, and no list of prior blocking findings. The brief lists the repaired Medium ids and the fix map "as context only". The reviewer grades any defect on a changed hunk as a new finding and never marks a Medium id resolved or open.
- **X-006:** `mark` is unchanged. `_gate_package` adds `supersedes` to its key reads. A contract that has `supersedes` but none of `review_verdict`, `reviewed_plan_sha256` and `fix_cycles` refuses with `E-PLAN-REVIEW-FAIL` on key `reviewed_plan_sha256`, message "a repaired package was placed but never reviewed". The `fix_cycles` exemption spares legacy packages that were marked clean (item 4). The code keeps the refusal liftable by the owner's record (item 3), and archived intermediate packages are never gated (item 2).

##### Shared assumptions

- A-001: QUALIFY. Only `--cycles` stays in coordinator memory. The two new refusals (archived or superseded package; `first_review` with `cycles > 0`) catch a wrong `--package`.
- A-002: QUALIFY. Still unverified. Adopt B's fallback: skip the pass, record one `unresolved` line, and route as `none`; leave `medium_pass` unset.
- A-003: QUALIFY. The core requires a findings block (`document_review_loop_prompts.md:50`), and REF:36 counts it. A missing block makes the review `incomplete`, never a count of zero (C is right).
- A-004: QUALIFY. This round found three more pins inside the listed file that A's prose breaks (`test_workflow_remediation.py:1102-1106,1123,1152`). No variant ran the suite.
- A-005: QUALIFY. One final `mark` is enough for the verdict and digest, because the routing state is written by `place` and by the link `mark` (`remediate.py:650-651,758-763`). The X-006 gate condition covers an interrupted run.
- A-006: ACCEPT. All three advocates now favour lineage (REQ-1319008). Whether `--revise` of a repaired package may regenerate (K2) stays a named owner question.

##### Per-point positions

| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | A | 65 | `_cmd_route` is the only production caller (`:125-134`); with optional `--package`, a forgotten flag falls back to memory |
| S-002 | A | 70 | One key written in `place`'s single contract write; `mark` now untouched |
| S-003 | A | 65 | Cap row before every forced row; R4 now precedes R2 |
| S-004 | B | 65 | `place --route medium` matches the value it writes; A adopts it |
| S-005 | C | 55 | A and C both list `return-contract.md`; C also asks for scope clearance |
| S-006 | B | 55 | Still smallest, though its concessions narrow the gap with A |
| C-001 | A | 75 | Lineage is written atomically by `place` and by the link `mark`, which is already pinned (`:1162-1166`) |
| C-002 | A | 60 | One source of truth; B's veto duplicates `remediation_route` |
| C-003 | A | 70 | `route` reads the marker itself, so no coordinator flag can be forgotten |
| C-004 | C | 60 | `pass_kind` plus duplicate/extra/missing-id checks before `archive` |
| C-005 | A | 60 | One appended clause; add "with one final review outside the review-loop cap" (see X-005) |
| C-006 | A | 65 | Keeps every pin at `test_review_severity_mapping.py:123-133`; C conceded its break |
| C-007 | A | 60 | Dated note; B is equivalent |
| C-008 | A | 55 | Leaves the v6.0.0 snapshot row intact |
| C-009 | A | 60 | "gate refuses or `route` prints `escalate`" covers every stop |
| C-010 | C | 60 | Failure injection, plus A's ref/route row-id equality test and B's at-most-once invariants |
| C-011 | B | 60 | Only variant that checked the twins with `cmp` |
| C-012 | B | 65 | A Medium finding never blocks (S2), so refusing remediation over unreadable ids is too strong |
| C-013 | C | 75 | Forced `surgical` with B = 0 maps to `medium` or `none`; A adopts it |
| X-001 | A | 75 | All three agree; A and C state it |
| X-002 | A | 70 | The shared re-review surface is changed hunks plus prior blockers only (`prompts.md:46`) |
| X-003 | C | 70 | Conceded: an illegal later regeneration falls back to the automatic route even under an owner order |
| X-004 | A | 95 | Fact: `test_worker_contract.py:4639`; A and B keep the prefix |
| X-005 | none | 60 | Put the outside-cap final-review exception in A's S2 clause, which already has 11 copies; S3 stays untouched |
| X-006 | B | 60 | B's one-condition idea, refined with the `fix_cycles` exemption and a liftable code (New evidence 2-4) |
| X-007 | A | 65 | Lineage never reopens a regeneration; C's reconstruction is heavier |
| A-001 | A | 60 | Narrowest coordinator input, plus wrong-package refusals |
| A-002 | B | 65 | Skip and record |
| A-003 | C | 60 | A missing count means incomplete, never zero |
| A-004 | none | 70 | No variant ran the suite; three more pins found this round |
| A-005 | A | 60 | Routing state never depends on the final `mark` |
| A-006 | A | 65 | Lineage is now common ground; `--revise` remains for the owner |

### Variant B advocate (round 2)

#### Round 2 statement: advocate for Variant B

##### Response to criticisms

1. **"B lets the blocker process run a fourth review" (A R1-1, C R1-6).** Conceded in Round 1 and kept conceded. `pragmatic.md:320` says "never run a fourth review". The regeneration counts as one of the 2 fix cycles: the coordinator adds 1 to `--fix-cycles` after a regeneration, and B's cap row then stops the chain at review 3.
2. **"B's `gate` claim is false" (A R1-2, C R1-2).** Conceded. I re-read the code this round. `_gate_package` reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`remediate.py:1019-1022`). A contract with neither a verdict nor a digest is `unreviewed`, with no refusal (`:1073-1078`), and `gate` then prints `"status": "ok"` (`:1238-1243`). So a placed package with `supersedes` and no digest passes `gate` today. The fix is under X-006 below.
3. **"Four coordinator-held flags; a forgotten `--fix-cycles` can regenerate after a surgical cycle" (A R1-3, C R1-3, A R2 on optional `--package`).** Conceded, and I go further than my Round 1 fix. An optional `--package` still falls back to memory when it is forgotten, which is A's point. B's own reason for not reading the contract was wrong. B said `route` "writes nothing and takes no `--root`" (`remediate.py:1318`), but reading one contract through `--package` needs no root and writes nothing, the same way `mark` takes `--package` and no `--root` (`refs/remediation.md:92`). I now accept `--package` as **required** at the CLI (S-001 below).
4. **"B escalates on an illegal force" (A R1-4).** Conceded. A forced `regenerate` at a later review is dropped (`forced` false) and the automatic later-review row decides. This is C's X-003 behaviour, which A also adopted in its Round 2 (point 2). B's extra stop trigger for that case (C-009) disappears with it.
5. **"Skip-and-record turns a required repair into optional work" (C R1-4).** Kept, on evidence. A Medium finding "never fails a review" (`pragmatic.md:323`), and the workflow pins "findings never change the workflow `status`" (`test_workflow_remediation.py:1134`). Refusing the whole remediation because a Medium id cannot be read would let a Medium finding stop a clean plan. I take C's point that a silent skip is not enough: the skip leaves `medium_pass` unset, writes one `unresolved` line that names the review report, and says so in the run report.
6. **"Not rechecking the repaired Medium ids misses an ineffective fix" (C R1-5).** The shared re-review core limits the surface to "the hunks changed against BASELINE ... plus the prior blocking findings" (`document_review_loop_prompts.md:46`). It also tells the reviewer to "Inspect changed behavior and the dependencies it touches" (`:52`). A Medium fix that is wrong or does nothing useful lies on a changed hunk, so it is graded there as a new finding. An id the reviser `rejected` changed no text and remains a follow-up candidate, which is what S2's "not rechecked in later rounds" (`pragmatic.md:319`) already says.
7. **"B's size advantage mostly disappears once its concessions are added" (A R2).** Partly conceded. Required `--package`, the gate condition and the cap-counts-regeneration rule add lines. By my own estimate, not a measurement, the script change grows from about 45 to about 70 lines. It stays below A's +55/-30 only because `mark` stays unchanged, a point on which A has now converged too (A R2 point 3).

##### Updated assessment

**A** has moved onto B's writer model. Its Round 2 drops the `mark` carry, so `place` is the only writer of the new key and `mark` is unchanged, which is exactly B's S-002/S-004. On the "first review" signal A is right: `remediation_route` is already written before every later routing. The link `mark` writes it before the regenerated package is routed (`remediate.py:650-651`, pinned at `test_workflow_remediation.py:1162-1166`), and `place` writes it on every repair (`:761`). One key read from the package does the work of B's four in-memory signals. I move to A on C-001, C-002 and C-003. A's added refusals (an archived or `superseded_by` package; `first_review` together with cycles > 0) are cheap and catch a wrong `--package`. I adopt them.
**C** is right on C-013, X-003 and the failure-injection tests, and it has conceded both of its pin breaks (O8 and the Medium bullet). Its `review_pending` key and per-review `mark` remain the widest change. One `gate` condition on keys that `place` writes in a single write gives the same protection (X-006).

##### New evidence

1. **`gate` with `supersedes` and no digest:** the package is classed `unreviewed` with no refusal (`remediate.py:1073-1078`), and `gate` returns `ok` (`:1238-1243`). `gate` checks only live packages, `TOUCHED_RE = ^\.dev/tasks/(to-do|done)/` (`:804`), so archived intermediate packages of a chain are never gated.
2. **Callers of `route`:** the only production caller passes seven positional arguments (`remediate.py:126-134`). Every test passes the three counts by position and everything else by keyword (`test_workflow_remediation.py:23-44, 67-109, 123, 129, 1187`). B's append-only signature therefore saves test churn and nothing more. Under B, 12 of the 14 `test_route` rows (`:23-44`) still bind unchanged. Under a required keyword, all of them gain one argument. That is a small cost, not a safety argument.
3. **One key gives all the "later" signals:** the link `mark` writes `remediation_route` before routing (`refs/remediation.md:83`, `remediate.py:651`), and `place` writes it on every repair (`:761`). Whenever `regenerated_already`, `regenerations >= 1` or an in-run fix cycle would have said "later", that key is already on the package being routed.
4. **The Wave 5 keep-list today** (`SKILL.md:109`) names seven keys: `supersedes`, `remediation_route`, `finding_counts`, `fix_cycles`, `review_verdict`, `open_blockers` and `reviewed_plan_sha256`. It names neither `regenerations` nor a Medium key, and Wave 5 "merges ... and never replaces the file".
5. **Medium bullet pins** (`test_review_severity_mapping.py:123-133`): the opening "- Among minor findings, one that describes a real but non-blocking weakness"; "is Medium"; "never fails a review"; "never appears in a reviser brief"; the ask-once sentence; "no issue is created without the user's answer"; and "only records the list". B's edit inserts one exception clause after "never appears in a reviser brief" in the bullet's second sentence (`pragmatic.md:323`), so every pinned string survives.
6. **Prose pins:** all of them are in `test_workflow_remediation.py`: `:1093-1097` (usage line, `--regenerations`), `:1102-1106` (clamp sentence), `:1115-1124` (cap of 3 and escalate-at-cap), `:1131-1132` (SKILL counter sentences), `:1152` (the stop-definition phrase must appear exactly 2 times) and `:1187` (`route(7,0,0,regenerations=3)`). No test pins the wording of `refs/remediation.md:3` or `:19`. I grepped `tests/` for "Only blocking findings are ever repaired" and "the plan stands, whatever": no match.

##### Proposed resolution of the split points

- **S-001:** `route(blocking, label_high, medium, forced=None, owner_order=False, *, first_review, fix_cycles=0, medium_pass_used=False)`. The CLI requires `--package <dir>` and takes `--fix-cycles <0-2>`, the name `mark --fix-cycles` already uses (`remediate.py:642-643`). It removes `--regenerated-already` and `--regenerations` (now redundant, New evidence 3). `_cmd_route` sets `first_review` when the contract has no `remediation_route` key, and sets `medium_pass_used` from `medium_pass: used`. It refuses `E-REMEDIATE-SOURCE` for a package with `superseded_by` or one under `archive/`, and refuses `first_review` together with `fix_cycles > 0`. Delete `REGEN_CAP` and its test (`test_workflow_remediation.py:116-117`).
- **S-002:** One new key, `medium_pass: used`. `place --route surgical|medium` (default `surgical`) writes `remediation_route: <route>` and, when the route is `medium` or the archived contract carries the key, `medium_pass: used`, in its single `_write_new` (`remediate.py:758-763`). Generalise `_read_regenerations` (`:587-608`) into a reader that takes the key and its value pattern, keeping its refusals. `mark` is unchanged. Add `medium_pass` to the `SKILL.md:109` keep-list and to `refs/return-contract.md`.
- **C-002:** `route` no longer reads `regenerations`. The counter keeps its writers unchanged (`remediate.py:653-665,734-736,762`) as an audit record, documented as "audit only; `route` does not read it". The cap-chain test at `:1172-1200` keeps its counter asserts and changes its `route` assert to `surgical` on a later review.
- **X-002:** No recheck. The final review uses the RE-REVIEW core with BASELINE = the archived plan from before the Medium pass, a surface of only the hunks the Medium pass changed, and no prior blocking findings. The brief lists the repaired Medium ids and the fix map "as context only; never mark them resolved or open". Any defect on a changed hunk is graded as a new finding. The REF brief replaces "review N of 3" with "the one final review after the Medium pass, outside the 3-review count". `document_review_loop_prompts.md` stays unedited.
- **X-006:** `mark` is unchanged. `_gate_package` also reads `supersedes`. A contract that has `supersedes` and none of `review_verdict`, `reviewed_plan_sha256` and `fix_cycles` refuses with `E-PLAN-REVIEW-FAIL` on key `reviewed_plan_sha256`, message "a repaired package was placed but never reviewed". The `fix_cycles` exemption is A's refinement: it spares packages from before the digest that were marked clean. The refusal code stays liftable by the owner's record (`remediate.py:1188`). New tests: place, then gate gives refused; place, then the final `mark --review-digest`, then gate gives ok.

##### Shared assumptions

- A-001: QUALIFY. With `--package` required, only `--fix-cycles` stays in coordinator memory, and the two refusals in S-001 catch a wrong package.
- A-002: QUALIFY. Still unverified on either path. Skip, record and leave `medium_pass` unset, because findings never change `status` (`test_workflow_remediation.py:1134`).
- A-003: QUALIFY. The core requires a findings block (`document_review_loop_prompts.md:53`). A missing block makes the review `incomplete`, never a count of zero.
- A-004: QUALIFY. This round confirmed six prose pins a change must update (New evidence 6). No variant has run the suite.
- A-005: QUALIFY. One final `mark` is enough for the verdict and digest, because `place` and the link `mark` write the routing state, but only together with the X-006 gate condition for an interrupted run.
- A-006: ACCEPT. "First review" means no `remediation_route` on the package. Whether a `--revise` of a repaired package may regenerate stays an owner question.

##### Per-point positions

| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | A | 60 | Required lineage at the CLI is the safety; the Python append-only gain is test churn only (`test_workflow_remediation.py:23-44`); keep B's `--fix-cycles` name |
| S-002 | B | 60 | One key, written only by `place` in one write; A's Round 2 dropped its `mark` carry and now matches B |
| S-003 | A | 60 | Cap row first, ahead of every forced row, including an owner order |
| S-004 | B | 70 | `place --route surgical|medium`; `mark` unchanged (`remediate.py:1387`); A adopted it |
| S-005 | C | 55 | `return-contract.md`, `docs/user-guide/commands.md` and the twins all change; C lists all and asks for clearance |
| S-006 | B | 55 | Still smallest at about 70 lines (estimate) with the concessions; the gap to A has narrowed |
| C-001 | A | 70 | `remediation_route` is written before every later routing (`remediate.py:651,761`) |
| C-002 | A | 65 | The counter is redundant once `remediation_route` is read; keep it as audit |
| C-003 | A | 65 | `_cmd_route` reads `medium_pass` from the package; no flag to forget |
| C-004 | C | 60 | `pass_kind` plus missing, extra and duplicate fix-map id checks before `archive` |
| C-005 | A | 55 | One appended clause; add "followed by one final review outside the cap" (X-005) |
| C-006 | B | 55 | Only the second sentence changes; every pin at `test_review_severity_mapping.py:123-133` survives; A is equivalent |
| C-007 | B | 60 | Dated note after the table; A is equivalent |
| C-008 | A | 55 | Leaves the snapshot table intact and follows the doc's own recipe |
| C-009 | A | 60 | "gate refuses or `route` prints `escalate`"; keep the 2-count phrase pinned at `:1152` |
| C-010 | C | 60 | Failure injection, plus B's at-most-once invariants and A's row-id equality test |
| C-011 | B | 55 | Only B compared the twins with `cmp`; not re-run this round |
| C-012 | B | 70 | Skip and record; refusing over a Medium finding contradicts `:1134` and `pragmatic.md:323` |
| C-013 | C | 75 | Forced `surgical` with B = 0 maps to `medium` or `none`, never an empty blocker brief |
| X-001 | A | 70 | A regeneration is a fix cycle; keeps `pragmatic.md:320`; all three now agree |
| X-002 | A | 60 | The surface is changed hunks (`document_review_loop_prompts.md:46`); B is the same in substance |
| X-003 | C | 75 | Drop the illegal force; the automatic later row decides, even under an owner order |
| X-004 | B | 95 | Fact: `test_worker_contract.py:4639`; A and B keep the prefix, C breaks it |
| X-005 | none | 60 | Put the outside-cap final review into the S2 exception clause (already copied 11 times); S3 stays untouched |
| X-006 | none | 65 | No spec has it: one gate condition with the `fix_cycles` exemption (`remediate.py:1019-1022,1073-1078`) |
| X-007 | A | 65 | Lineage never reopens a regeneration; C's reconstruction is heavier |
| A-001 | A | 60 | Narrowest coordinator input plus refusals of a wrong package |
| A-002 | B | 70 | Skip and record, visibly; never block on a Medium finding |
| A-003 | C | 60 | A missing count means incomplete, never zero |
| A-004 | none | 70 | No variant ran the suite; the prose pins are now listed |
| A-005 | A | 60 | Routing state never depends on the final `mark`, given the X-006 gate |
| A-006 | A | 65 | Lineage is common ground; `--revise` stays for the owner |

### Variant C advocate (round 2)

#### Round 2 statement: advocate for Variant C
##### Response to criticisms
1. **A/B's strongest criticism is valid: C duplicates state and adds too many writers.** A's direct package read removes forgotten flags; B's `place --route` reuses the existing replacement operation. I withdraw C's review ordinal, per-review PASS marking, and internal `place`→`mark` call. Keep the failure tests, not the whole original state machine. The narrower replacement is specified below.
2. **O8 prefix: conceded.** Keep exactly `- 2026-12-03 (O8):`; put the superseding decision inside that bullet. The checker requires the colon immediately after the id, not just the original date and id: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py:4632-4642. Update O8's obsolete limit tuple, not the checker.
3. **Medium bullet: conceded.** C's rewrite changes the pinned consent sentence. Use A/B's local exception and retain the exact ask-once wording, `no issue is created without the user's answer`, and `only records the list`: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py:123-133. C's original claim that the unchanged test passes is wrong.
4. **S3 edits across eleven copies: concession on necessity, not on the underlying contradiction.** The unqualified rule says `never run a fourth review`: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/output-styles/pragmatic.md:320. Accept A/B's Round 2 alternative: the already-needed S2 exception explicitly permits one final review outside the cap. Leave S3 unchanged; do not pretend the exception is unnecessary.
5. **Rechecking old Medium ids: conceded in favour of a narrower acceptance check.** The shared surface is changed hunks plus prior blockers, with affected dependencies inspected: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:46-50. Use that surface without old Medium status transitions. A/B overstate that every ineffective repair necessarily lies on a changed hunk: a rejected repair need not change anything. Report such an id as remaining, not verified fixed; require an `applied` fix-map reason to name its changed hunk, as the existing rule already requires (:67).
6. **A permanent lineage-wide blocker budget: withdrawn.** C's `Never reset ... on a new invocation` is a proposed policy, not an owner instruction. Preserve the consumed count through the current blocker/Medium sequence and its resume; an explicitly new `--revise` loop may start at zero, while lineage still prohibits regeneration and another completed Medium pass. Ambiguous resume is not evidence for a reset. The current reference defines cycles and final marking, not a lifetime ban: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:57,88-90.
7. **Missing Medium ids should not fail a clean plan: conceded, with a reporting requirement.** Adopt B's visible skip, one `unresolved` entry naming the report, and no consumed Medium marker. Distinguish unreadable ids from zero Medium findings. The existing advisory boundary already records unavailable review evidence without failing workflow status: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md:95. Do not invent a blocker or claim that the required pass actually ran.
8. **“One gate condition gives the same protection as pending”: not yet established.** The strongest case is avoiding a new key by recognizing `supersedes`. But A/B's condition changes an explicitly passing legacy fixture, and their `fix_cycles` exemption treats a count as proof of review. Neither proves compatibility or review completion (New evidence 2–3). C should retain one explicit pending field, not three new state fields.
9. **Per-review PASS clearing is wider than this fix: conceded.** New replacements do not inherit verdicts or digests; the existing construction carries only regeneration history: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:734-763. A new PASS-writing API is unnecessary for that path. Existing FAIL refusal stays intact; a supplied clean report must not silently erase stale FAIL state as a side effect of this issue.

##### Updated assessment
**A:** Its strongest contribution remains required package-derived history, now strengthened by dropping the illegal later owner override. Adopt that boundary and its small wording changes. Its Round 2 gate refinement still breaks a concrete legacy acceptance row, and its claim that archived intermediates are never gated omits the committed-HEAD check (New evidence 1–2). Its coordinator-held cycle count remains a resume limitation, not something `remediation_route` solves.
**B:** Its strongest contribution is the small writer surface and full-sequence single-use assertions; its Round 2 adoption of required `--package` removes the main safety objection to its original signature. Its skip-and-record fallback is preferable to my original blanket refusal. Its gate proposal inherits A's legacy/count problems, and neither advocate has established their revised line-count estimates by implementation.
**C:** Retain the atomic pending boundary, disjoint finding sets, failure injection, and explicit incomplete-review handling. Drop redundant review ordinals, per-review verdict churn, broad historical-document rewrites, and lifetime-budget claims. This is a reduced C, not a defence of every original mechanism.

##### New evidence
1. **Exact gate behaviour:** it reads only verdict, open blockers and digest; absent verdict/digest returns `unreviewed` without refusal: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1019-1078. The outer function returns `ok` when refusals are empty (:1233-1243). Thus `supersedes` with neither verdict nor digest passes today, provided no other refusal exists. It also checks the committed HEAD (:1218-1230): an intermediate committed live package can still be checked after an uncommitted archive, so “archived intermediates are never gated” needs that qualification.
2. **A previously omitted acceptance pin decides compatibility:** case A22 explicitly supplies `supersedes`, `remediation_route: surgical`, counts, and no verdict/digest/count-of-cycles, and expects an unreviewed pass: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_plan_gate.py:220-229,250-258. A/B's Round 2 predicate refuses this fixture. It is not one of the severity/prose files in A-004's inventory. A new pending field can leave A22 unchanged while refusing new pending replacements.
3. **A count is not review evidence:** `mark` can write `fix_cycles` independently of `review_digest`: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:642-643,666-681. An existing surgical test actually places and marks with `fix_cycles=1` and no digest: /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py:276-283. Therefore the proposed count exemption cannot establish “was reviewed”; test this exact omitted-digest case for new contracts.
4. **Wave 5 today names exactly seven preserved keys:** `supersedes`, `remediation_route`, `finding_counts`, `fix_cycles`, `review_verdict`, `open_blockers`, `reviewed_plan_sha256`: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md:109. It also says merge and never replace, so omission from that list is not proof that `regenerations` gets deleted. Explicitly add both new fields to the list and contract documentation.
5. **Medium prose pins are stronger than an opening substring:** the exact consent phrases are enumerated at /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py:123-133. The current bullet at /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/output-styles/pragmatic.md:323 contains them all. Preserve its consent/reporting tail; replace only the workflow repair prohibition.
6. **Reference contradictions and test updates:** the introduction says only blockers are repaired, and row 1 says zero blockers means none regardless of Medium: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3,19. Replace both. Verified pins in /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py:1091-1172 cover old CLI usage/counter wording, the forced clamp, regeneration cap/stop, SKILL counter wording, exactly two stop-definition pointers, and immediate regeneration linking. Preserve the linking order and stop safeguards while updating obsolete routing assertions; do not merely delete those tests.
7. **Pending refusal should match the existing missing-digest boundary:** verdict without digest is `E-PLAN-CONTRACT`, not a failed-review override: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1067-1072. Only `E-PLAN-REVIEW-FAIL` can be lifted by a publish record (:1188-1189). Classifying an uncompleted review as a failed completed review changes override semantics; C's contract refusal is the more consistent choice.
Evidence method: direct Read/Grep, not codegraph, because no fresh-index envelope was supplied. No tests, live reviewer runs, or mirror comparisons were run; these are verified source facts and proposed acceptance conditions, not demonstrated implementation results.

##### Proposed resolution of the split points
- **S-001:** Require CLI `--package <dir> --fix-cycles <0-2>`; use `route(B,H,M,*,first_review,fix_cycles=0,medium_pass_used=False,forced=None,owner_order=False)`.
  Derive history and Medium use from that package; reject archived/superseded sources and inconsistent first-review/count tuples. Remove redundant old route flags; require explicit production inputs rather than defaults that silently mean first review. Do not add `--review-number`.
- **S-002:** Add only `medium_pass: used` and `review_pending: true|false`; omit `review_number`, `medium_pass_used`, and `--review-pass`. `place --route surgical|medium` writes pending=true in its first contract write; Medium also sets the used marker, which later surgery carries.
  The regeneration link `mark` writes pending=true; the final existing `mark --review-digest` writes pending=false with its digest in one atomic update. Keep `mark` sole verdict/digest writer; add both keys to the Wave 5 keep-list and contract reference. No internal second write after `place` publishes its contract.
- **C-002:** Remove `REGEN_CAP`; retain `regenerations` and its current writers. Read a valid positive counter only as a conservative “not first” veto, never as a remaining allowance or an exhausted blocker budget.
  Wording: “Historical regeneration evidence prohibits another regeneration; its numeric value never prevents legal surgery.” A legacy G=3 routes surgical with budget left; malformed/duplicate history refuses instead of masquerading as zero. This redundant veto is compatibility defence, not a second threshold policy.
- **X-002:** Adopt A/B's changed-hunk/dependency surface with pre-Medium archived BASELINE, no prior blocker list, and Medium ids/fix map explicitly “context only; do not mark these ids resolved or open.” Remaining/rejected Medium findings stay reported.
  Use a local final-review brief/header saying “one final review after the Medium pass, outside the blocker-review cap”; retain grading and incomplete-input rules, require counts, and grade changed-hunk defects normally. No old Medium regrading and no second Medium repair.
- **X-006:** Gate validates `review_pending` when present: true refuses as `E-PLAN-CONTRACT`; false requires a valid matching `reviewed_plan_sha256`. Absence retains existing legacy behaviour, including A22; there is no `fix_cycles` exemption for a new pending package.
  Test interruption immediately after first contract creation, count-only `mark`, completed final digest, changed bytes, malformed/duplicate pending fields, legacy A22, and committed-HEAD pending versus clean working tree. Final marking must not clear pending after an incomplete review; no PASS flag or per-review verdict sequence is needed.

##### Shared assumptions
- A-001: QUALIFY — Package-derived state removes forgotten history flags, not wrong package paths, wrong cycle counts, or disobedience to printed output; require source validation and sequence/resume tests.
- A-002: QUALIFY — Extraction reliability on both paths is unproved; accept visible skip-and-record for unreadable Medium ids without consuming the pass or inventing blockers.
- A-003: QUALIFY — Require an explicit scoped findings/count contract; missing evidence is incomplete, never an implicit zero. A valid empty findings block is different from an absent block.
- A-004: REJECT — The passing replacement fixture in /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_plan_gate.py:220-229 is an additional verified compatibility pin; no suite was run.
- A-005: QUALIFY — One final verdict/digest mark is sufficient only with placement/link state already recorded and pending enforcement. It does not independently prove reviewer completion or recover a lost cycle count.
- A-006: QUALIFY — Lineage-based first review is the safer accepted design here, but the seed leaves `--revise` semantics open; do not describe a permanent lifetime blocker budget as an owner ruling.

##### Per-point positions
| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | A | 87 | Required package-derived history is safer than C's default review ordinal; use B's existing `--fix-cycles` name. |
| S-002 | C | 82 | Keep reduced C's explicit pending distinction and one Medium marker; A22 defeats the claimed equivalent legacy-safe predicate. |
| S-003 | A | 89 | Cap first, before every force; C is equivalent, while no ordinal is needed. |
| S-004 | B | 84 | Reuse `place --route`; add pending in its first contract write, not an internal post-placement mark. |
| S-005 | C | 88 | Additive state documentation and shipping twins need explicit scope accounting, not silent omissions. |
| S-006 | A | 74 | Smaller implementation surface is preferable; keep only C's safety additions with concrete failure cases. |
| C-001 | A | 88 | Read durable package history directly; no review-number counter to synchronize. |
| C-002 | C | 76 | Positive legacy history is a conservative later-review veto, never an exhaustion threshold. |
| C-003 | A | 90 | The helper should read the carried Medium marker, not trust a coordinator boolean. |
| C-004 | C | 93 | Explicit pass kind plus exact unique fix-map ids and supported actions makes the grade boundary testable. |
| C-005 | A | 83 | Append a workflow-only exception, explicitly including its outside-cap final review; avoid rewriting S3. |
| C-006 | A | 94 | Preserve the consent/reporting tail verbatim; C's original rewrite fails the exact sentence pin. |
| C-007 | A | 88 | A dated superseding note is enough; C's broad historical-document changes add avoidable review surface. |
| C-008 | C | 84 | Keep the historical snapshot while identifying current workflow policy and its maintenance recipe. |
| C-009 | A | 89 | Route escalation or gate refusal covers all actual stops without enumerating obsolete cap reasons. |
| C-010 | C | 93 | Failure injection plus B's single-use invariants and A's table agreement checks is the strongest combined suite. |
| C-011 | B | 72 | B reports an actual comparison; I have not repeated it, so do not infer current twin equality. |
| C-012 | B | 83 | Visible skip preserves the non-blocking/advisory contract; it must not be reported as a completed Medium repair. |
| C-013 | C | 95 | Zero blockers cannot authorize an empty blocker brief; forced surgery maps to eligible Medium or none. |
| X-001 | A | 90 | Count regeneration as a replacement cycle; all three now agree and sequence tests must pin it. |
| X-002 | A | 82 | Changed hunks/dependencies plus honest remaining-id reporting avoids status rechecks and another repair loop. |
| X-003 | C | 95 | Drop illegal later regeneration and recompute automatically, even with an owner-order flag. |
| X-004 | A | 99 | The O8 checker explicitly requires the colon-bearing prefix; C's original prefix is wrong. |
| X-005 | none | 83 | The Round 2 S2 outside-cap exception is sufficient; neither unqualified original A/B nor a broad C S3 rewrite is needed. |
| X-006 | C | 86 | Explicit pending distinguishes new incomplete replacements from legacy A22 without treating a count as a review. |
| X-007 | A | 79 | Package history prevents reopening regeneration; retain refusal for ambiguous resume, not C's blanket lifetime budget. |
| A-001 | A | 80 | Required package input reduces coordinator memory, but cycle-count recovery remains an explicit risk. |
| A-002 | B | 82 | Missing ids get a visible recorded skip, not a fabricated empty successful repair. |
| A-003 | C | 88 | Missing review evidence is incomplete; it must never manufacture a clean route. |
| A-004 | none | 94 | A22 is a newly verified pin outside the assumed inventory; no passing-suite claim is justified. |
| A-005 | none | 84 | Accept one final mark only with the reduced pending boundary; original A/B leave interruption open and C over-writes verdicts. |
| A-006 | none | 80 | Prefer lineage history but distinguish a resumed sequence from an explicitly new loop; the owner did not specify lifetime budgets. |


## Round 3: Final Arguments (run because the invariant probe left HIGH items open)

### Variant A advocate (round 3)

#### Round 3 statement: advocate for Variant A

##### Final position
A now stands for "the package chain on disk is the only routing state". `route` reads `first_review`, the fix-cycle count and the Medium id set from the package and its archived ancestors, which already sit on disk, and not from coordinator memory or from the last scoped card. Changed since Round 2: (1) **no `gate` change in this issue**. I withdraw my X-006 condition, and the gap goes to a follow-up issue. (2) `--fix-cycles` becomes a cross-check against a count taken from the chain (INV-003). (3) The Medium count comes from every review of the current loop, not from the last card (INV-001). (4) I accept the reviser agent edit (INV-013).

##### HIGH invariants
**INV-001: CONFIRMED.** The re-review surface is "the hunks changed against BASELINE ... plus the prior blocking findings", and outside it a finding is never blocking (`rules/prompts/document_review_loop_prompts.md:46`). Later counts come from "the re-reviewer card of the cycle before" (`refs/remediation.md:36`). So a first-review Medium finding on text no repair touched drops out of M. Then B=2/M=5 followed by B=0/M=0 routes to `none`, which breaks REQ-1319003.
Resolution: add a new read-only subcommand, `REM medium-ids --package <dir> --review <latest card>`. It prints `{"medium": n, "ids": [...], "unreadable": k}`, and `route --medium` takes its `n` at every later review.
- *Source.* The reports already sit on disk. `place` copies each report it repairs from into `artifacts/prior-findings.md` of the new package (`remediate.py:748`). Walking `supersedes` back through `archive/` (the sibling lookup `mark` already uses, `:656-664`) yields every report of the loop, and `--review` adds the latest card.
- *Where the walk stops.* It stops at the first package that has no `remediation_route` (the loop's start), at a package carrying `reviewed_plan_sha256` (an earlier, finished loop), or at a `regenerate` link. Medium findings from before a regeneration describe text that no longer exists; the regenerate source already lists them as "text the new plan must not repeat" (`refs/remediation.md:80`).
- *Medium ids.* An id is Medium when it is MAJOR with `blocking` false in a findings block, or a row graded `Medium:` (`refs/remediation.md:13`). Ids get the prefix `R<k>:` so the same id in two reports cannot collide. Two lines with the same `anchor` keep the latest report's id. Anything that cannot be parsed raises `unreadable` (INV-010 path).
- *Ids whose anchor a blocker repair changed.* They stay in the brief. The reviser can Read the copy, and the fix map already has the vocabulary: `rejected` with a reason that starts `declined R1:F3: anchor text no longer in the copy (changed in fix cycle 1)` (`document_review_loop_prompts.md:67`). So every brief id gets a fix-map line, and the existing check that the fix-map ids equal the brief ids still holds. A defect that survived the blocker edit sits on a changed hunk, so the later re-review already raised it under a new id, which is in the union. If the fix map applies nothing: run `release`, do no placement and no final review, and leave `medium_pass` unset. The run report lists the declined ids.
- *Tests.* Scenario tests for B=2/M=5 followed by B=0/M=0, which must give `medium` with 5 ids; a regenerate link that cuts the union; and a duplicate anchor.

**INV-002: CONFIRMED.** Today `_cmd_route` takes no package at all (`remediate.py:125-136`). Only `mark` refuses a non-directory (`:626-628`), and `place` writes the contract last (`:758-763`). A brand-new package has no contract until Wave 5 (`SKILL.md:109`), so the check cannot require a contract. Resolution: `_cmd_route` refuses `E-REMEDIATE-SOURCE` unless all of the following hold:
- `--package` resolves to a real directory (no symlink) whose name matches `ID_RE` (`:38`);
- its parent is `.dev/tasks/to-do` (`archive` takes only a `to-do/` path, `refs/remediation.md:48`);
- it holds `<name>.md` as a regular file;
- when a contract exists, its `slug` equals `<name>`.

It also refuses `E-REMEDIATE-CONTRACT` when the contract would read as `first_review` but some `archive/*/return-contract.yaml` names this id in `superseded_by`. This closes the window between `archive` and the link `mark` (`refs/remediation.md:83`), and it catches a path to a replacement that was never linked. Residual risk, stated openly: a well-formed path to a different live package. That needs the same trust in the caller as `mark --package` has today.

##### Other findings
- INV-003: MODIFY. The same chain walk counts the `surgical` and `regenerate` links since the loop start; a Medium link does not count, because the pass sits outside the cap. `route` uses that count. The CLI keeps `--fix-cycles` and refuses `E-REMEDIATE-ARGS` when the flag differs from the count. A new `--revise` of a finished package starts at 0, because its digest ends the walk. This needs no new key and no new writer.
- INV-004: ACCEPT. Generalise `_read_regenerations` (`remediate.py:587-608`) into one strict reader: the key appears once and its value comes from a fixed set (`medium_pass: used`; `remediation_route` in `ROUTES`, which gains `medium`), otherwise refuse `E-REMEDIATE-CONTRACT`.
- INV-005: MODIFY. Keep today's rule that the HIGH trigger needs a blocker (`refs/remediation.md:19-21`). The owner added only the zero-blocker trigger at M >= 10. REQ-1319008 lists the existing triggers to limit regeneration to the first review, and adds no new trigger. Add a test row (first review, B=0, H=6, M=0 gives `none`) and name the point in the PR as an owner question.
- INV-007: ACCEPT. `return-contract.md:24` says a regeneration counts as a fix cycle, and the chain test at `test_workflow_remediation.py:1196` changes with it.
- INV-008: MODIFY. The local final-review brief fills the header with `review: final, outside the 3-review cap`. The next blocker re-review fills `{{N}}` (the placeholder at `document_review_loop_prompts.md:49`) from the chain count, N = fix cycle + 1, and not from PRIOR. The prompt file stays unedited (`refs/remediation.md:66`).
- INV-009: ACCEPT. Retry once with the same inputs; only a complete report uses up the final review. A second `incomplete` escalates with one `unresolved` line and no digest.
- INV-010: ACCEPT. `medium-ids` handles both cases: the pass runs on the ids it can read, each id it cannot read gets an `unresolved` line, and duplicates are removed by anchor before the brief is written.
- INV-012: ACCEPT. Section 6 repeats the link flags only when the final package is the regenerated package itself (`refs/remediation.md:83,90`; the overwrite happens at `remediate.py:644-652`).
- INV-013: ACCEPT. Add `pass_kind: blocking|medium` to the Role (`workflow-reviser.md:19`), Method 2 (`:30`) and Output (`:35`), plus its byte-identical plugin twin. The tool allowlist stays `Read, Edit, Grep, Glob`.
- INV-014: ACCEPT. Every listed site gets a "change" or "leave, because ..." row in the wording inventory.
- INV-015: ACCEPT. Item 8 extends to `test_workflow_remediation.py:20-185`, and a byte-equality pin is added for the `remediate.py` plugin twin.
- INV-016: ACCEPT. Ask the owner, in chat, for one scope clearance that lists every file outside the allowed list, before `/sc:implement` runs.
- INV-017 to INV-019 (the gate): **`gate` does not change in this issue.** A22 pins an unreviewed placed package as a pass (`tests/skills/test_plan_gate.py:220-229`). Both proposals key on `supersedes`, which also changes the blocker process, against REQ-1319006. No requirement asks for a gate change. The gap already exists today (`remediate.py:1073`, `:1239`). File a follow-up issue from `~/.claude/ISSUE-BACKLOG.md`. INV-018 is moot.
- INV-020: ACCEPT. Add `FORCED_ROUTES = ("none","surgical","regenerate")` for the argparse `choices` (`remediate.py:1323`) and for validation (`:98`). `ROUTES` gains `medium`. When the mapping changes a forced route, the printed `forced` is false, which matches the existing clamp rule (`refs/remediation.md:31`).
- INV-021: REJECT for this issue. "At most once" across the whole package history is the safe reading of the owner's rule. Narrowing it to one run reopens an owner decision, so it goes in the PR as an owner question.

##### Remaining disagreements
1. **C's `review_pending` key.** Its one job was the gate condition. With no gate change, it guards nothing that this issue ships. The evidence: `review_pending` would need a new key in both writers, `place` and `mark` (INV-018), which "`mark` unchanged" rules out.
2. **C-002 (C's `regenerations` veto).** A positive counter only repeats what `remediation_route` already says. The link `mark` writes both in one write (`remediate.py:650-665`). Reading two sources forces a rule for when they disagree. The new `superseded_by` cross-check already covers the window that has no contract.

##### Final concessions
1. A's Round 2 gate condition failed A22 and took the liftable code (`remediate.py:1188`). I withdraw it.
2. A's original reviser text left `workflow-reviser.md` untouched, and its Round 2 consensus left INV-001 open. Both were real gaps.
3. `medium-ids` and the chain walk add about 40 lines that no variant had. Smaller option: the coordinator builds the union by hand from the `prior-findings.md` files. That is cheaper to build but cannot be tested, and Wave 4R's rule is "Run the rule with the script, never by hand" (`refs/remediation.md:25`).
4. Whether a first-review report carries anchored Medium ids (A-002) is still unverified. Until it is shown, `unreadable` is the honest fallback.

##### Per-point positions
| point | superior variant (A, B, C or none) | confidence | one-line reason |
|---|---|---|---|
| S-002 | A | 70 | One key, `medium_pass: used`, written by `place` in a single write; with no gate change, `review_pending` has no job |
| X-006 | none | 75 | No `gate` change here: A22 pin, REQ-1319006, and a gap that predates this issue; send it to a follow-up issue |
| C-001 | A | 75 | The chain on disk also yields the cycle count and the Medium ids (INV-001, INV-003) |
| A-001 | A | 70 | Coordinator memory falls to zero inputs; `--fix-cycles` becomes a cross-check |
| A-005 | A | 60 | Routing never depends on the final `mark`; the half-finished-run gate gap goes to the follow-up issue, not this one |

### Variant B advocate (round 3)

#### Round 3 statement: advocate for Variant B

##### Final position
B now stands for the smallest change that keeps all routing state on disk and lets nothing unreviewed ship. I adopt A's chain walk and its `medium-ids` subcommand for INV-001. I add two simplifications. (1) An id whose anchor text is no longer in the plan is filtered out before the brief, by a mechanical check; the reviser does not decline it. (2) `route` works out the fix-cycle count from the chain and drops `--fix-cycles`, where A keeps the flag as a cross-check. Changed since Round 2: I **withdraw B's X-006 gate condition**, so `gate` stays unchanged in this issue. I give up the claim that B is the smallest variant (S-006). I accept the reviser agent edit (INV-013). And a final review that cannot complete now rolls back with the existing `release` and `restore` commands instead of escalating.

##### HIGH invariants
**INV-001: CONFIRMED.** The re-review surface is "the hunks changed against BASELINE ... plus the prior blocking findings", and outside it a finding is "never blocking" (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`). Later counts come from "the re-reviewer card of the cycle before" (`refs/remediation.md:36`). So with a first review of B=2/M=5 and a re-review of B=0/M=0, the 5 Medium findings on text no repair touched drop out of the count. The owner's words are "medium issues present in the task list" (`.dev/issues/1319/issue.json`, the "Decisions" quote). Resolution:
- *Source of ids:* A's `REM medium-ids --package <dir> --review <latest card>`. It reads the live package's `artifacts/prior-findings.md`, then each archived ancestor's copy, reached through `supersedes`. `place` copies the report it repaired from into that file (`remediate.py:748`), and `mark` already resolves ancestors under `archive/` (`:656`). It adds the latest card and prefixes each id `R<k>:`. When two lines share an anchor, the line from the latest report wins. It stops at the loop start, at a package that carries `reviewed_plan_sha256`, or at a `regenerate` link.
- *Ids whose anchor a blocker repair changed (my change to A):* `anchor` is "copied exactly from the candidate", 12 to 200 characters (`document_review_loop_prompts.md:61`). So `medium-ids` keeps an id only when its `anchor` (and its `anchor2`, if present) occurs verbatim in the live `<id>.md`. It prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`.
  - A stale id is no longer "present in the task list", so it never enters the brief.
  - The reviser spends no turn declining it, and the existing check that fix-map ids equal brief ids stays exact.
  - A defect that survived the edit sits on a changed hunk, so the later card already re-raised it under a new id (A's own argument).
- *Count and fix map:* `route --medium` takes `n`, the number of ids that are still present. A result of `n = 0` routes to `none`. The fix map carries only the ids in the brief. The run report names each stale id as "anchor changed by fix cycle k".
- *Tests:* B=2/M=5 then B=0/M=0 gives `medium` with 5 ids. The same case with one anchor rewritten by a blocker repair gives 4 ids and 1 stale. Also: a regenerate link cuts the walk, and a duplicate anchor keeps one id.

**INV-002: CONFIRMED.** `_cmd_route` takes no package today (`remediate.py:125-136`). The consensus's "no contract means first review" reads any wrong directory as a first review. Resolution: `_cmd_route` refuses with `E-REMEDIATE-SOURCE` unless all of these hold:
- `--package` is a real directory (`_real_dir`, `:157`) whose name matches `ID_RE` (`:38`);
- its resolved parent is `tasks/to-do`, checked the way `mark` finds `tasks_dir` (`:656`), with no `--root`;
- it holds `<name>.md` as a regular file. A brand-new package has its plan from Wave 3, before Wave 4 routes it, so this check needs no contract (`SKILL.md:109`).

A mistyped path fails one of the three. Correction to A: A's "contract `slug` equals `<name>`" must read "**when a `slug` key exists**". `place` writes a contract with no `slug` at all (`remediate.py:758-763`), so A's literal check would refuse every placed package. I keep A's `superseded_by` scan of `archive/*/return-contract.yaml` (refusal `E-REMEDIATE-CONTRACT`). It is the only evidence on disk that a link `mark` was skipped.

##### Other findings
- INV-003: MODIFY (beyond A). Use the same ancestor walk, counting `surgical` and `regenerate` links back to the loop start; `medium` links do not count. `route` uses that count and **drops `--fix-cycles`**, then prints it as `"fix_cycles": n` for the final `mark --fix-cycles`. A flag that can only disagree with the disk adds an input to forget and a refusal to test. The refusal of `first_review` together with `fix_cycles > 0` can no longer happen, so it is deleted. A's cross-check is an acceptable fallback; the difference is small.
- INV-004: ACCEPT. This was B's own Round 2 proposal: generalise `_read_regenerations` (`remediate.py:587-608`) into one strict reader. Each key may appear once, with a value from a fixed set. An empty `remediation_route:` is refused instead of being read as "later".
- INV-005: MODIFY as A. Keep `B == 0 → no HIGH trigger` (`refs/remediation.md:19`). Add the test row first review B=0/H=6/M=0 → `none`, and name it as an owner question in the PR.
- INV-007: ACCEPT. Change `return-contract.md:24` and the chain test that writes `fix_cycles=0` (`test_workflow_remediation.py:1196`).
- INV-008: ACCEPT A. The final review's local brief writes `review: final, outside the 3-review cap`. The next blocker re-review gets `{{N}}` = the chain fix-cycle count + 1. The prompt file stays unedited.
- INV-009: MODIFY. Retry once with the same inputs. If the second attempt is also `incomplete`, run `release` on the Medium package, then `restore` the reviewed package from before the pass. This works because `release` accepts a leaf that holds only `PLACE_FILES` (`remediate.py:48-56,775-790`) and `restore` undoes `archive` (`:549`). Then record one `unresolved` line and end the run. A's escalate path leaves unreviewed text in `to-do/`, and an unchanged `gate` passes it (A22, `tests/skills/test_plan_gate.py:220-229`). Rollback reuses two existing commands and adds no code.
- INV-010: ACCEPT. `medium-ids` runs on the ids it can read; each unreadable id gets an `unresolved` line; duplicates are removed by anchor.
- INV-012: ACCEPT. Section 6 repeats the link flags only when the final package is the regenerated package itself (`refs/remediation.md:83,90`).
- INV-013: ACCEPT. Add `pass_kind: blocking|medium` to the Role, Method 2 and Output of the reviser (`src/superclaude/agents/workflow-reviser.md:19,30,35`), plus its byte-identical twin. The tools stay `Read, Edit, Grep, Glob`.
- INV-014: ACCEPT. Each listed site gets a "change" or "leave, because ..." row.
- INV-015: ACCEPT. Item 8 extends to `test_workflow_remediation.py:20-185`. Add a byte-equality pin for the `remediate.py` plugin twin.
- INV-016: ACCEPT. One scope clearance from the owner in chat, listing every file outside the allowed list, before `/sc:implement` runs.
- INV-017 to INV-019 (the gate): **`gate` does not change in this issue.** A22 expects an unreviewed placed package to pass (`test_plan_gate.py:220-229`). Both proposals key on `supersedes`, so they change the blocker process too, against REQ-1319006. No REQ asks for a gate change. The gap already exists for surgical packages today. File a follow-up from `~/.claude/ISSUE-BACKLOG.md`. INV-018 is moot. INV-009's rollback keeps the Medium pass from widening the gap.
- INV-020: ACCEPT. Add `FORCED_ROUTES = ("none","surgical","regenerate")` for argparse (`remediate.py:1323`) and validation (`:98`); `medium` joins `ROUTES`. A changed forced route prints `forced` false (`refs/remediation.md:31`).
- INV-021: REJECT for this issue. "At most once" per package history is the safe reading. Narrowing it is an owner question for the PR.

##### Remaining disagreements
1. **Stale anchors (vs A).** Filter them before the brief instead of having the reviser decline them. Evidence: anchors are exact copies (`document_review_loop_prompts.md:61`), so the check is deterministic; the owner's words are "present in the task list"; and the fix-map equality check stays exact.
2. **`--fix-cycles` (vs A).** Derive the count and delete the flag instead of cross-checking it. One source, with no refusal path to test.
3. **Incomplete final review (vs A).** Roll back with `release` + `restore` instead of escalating. With `gate` unchanged, escalating ships unreviewed text that A22 passes.
4. **C's `review_pending` key.** I agree with A: with no gate change it guards nothing, and it would need `mark` to change.

##### Final concessions
1. B's Round 2 gate condition fails A22 and used the liftable `E-PLAN-REVIEW-FAIL` code (`remediate.py:1188`). Withdrawn.
2. B's Medium step changed only the brief and missed the reviser's own text (INV-013). B's skip-and-record covered only "no id readable", not partial readability (INV-010).
3. B is no longer the smallest variant. The walk and `medium-ids` add about 40 to 50 lines (my estimate) to every variant alike.
4. Whether a first-review report carries anchored Medium ids (A-002) is still unverified. `unreadable` remains the fallback.

##### Per-point positions
| point | superior variant (A, B, C or none) | confidence | one-line reason |
|---|---|---|---|
| S-002 | B | 65 | One key `medium_pass: used`, written by `place` in its single contract write and read by the strict reader; A matches it |
| X-006 | none | 80 | No `gate` change here: A22 pin, REQ-1319006, a gap that predates this issue; follow-up issue; rollback covers the Medium pass |
| S-001 | A | 65 | Required, validated `--package`; fix cycles derived from the chain, `--fix-cycles` dropped from `route` |
| S-006 | none | 55 | Once the walk is added, every variant pays the same extra lines; B is no longer clearly smaller |
| A-001 | A | 70 | `route` takes no input held in coordinator memory; counts and ids all come from disk |
| A-005 | A | 60 | Routing never depends on the final `mark`; the rollback on an incomplete final review replaces the gate condition |

### Variant C advocate (round 3)

#### Round 3 statement: advocate for Variant C

##### Final position
C now stands for testable finding selection and durable single-use state, without a new verdict or publication mechanism.
Changed since Round 2: withdraw `review_pending` and every `gate` change; keep only `medium_pass: used` as new contract state.
Adopt A's accumulated Medium selection and package validation, but reject disappearing anchors as proof of repair, anchor-only deduplication, and B's post-review rollback.
Keep C's separate pass briefs, exact fix-map checks, interrupted-operation tests, and refusal to invent a fresh blocker budget on an ambiguous resume.

##### HIGH invariants
**INV-001: CONFIRMED.** Later counts come from the preceding scoped card, while re-review includes changed hunks and prior blockers, not all prior Medium findings: /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:33-37 and /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:46. Thus B=2/M=5 followed by scoped B=0/M=0 loses the five outstanding Medium findings, contrary to REQ-1319003/004.
Resolution: add A's read-only `medium-ids` helper, with repeatable `--review <report>` inputs naming the current loop's initial report and every completed subsequent report, including the latest. Read archived `artifacts/prior-findings.md` copies to recover surgical reports; `place` already saves those bytes (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:748). Preserve the explicit report list with the run's existing review artifacts; an incomplete resume inventory takes the visible-unresolved path, never an assumed M=0.
For regeneration, retain the triggering report in that inventory too: the current regeneration link records counts, not a report snapshot (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:644-665). Do not promise that a chain walk alone recovers every report, and do not discard earlier findings merely because regeneration occurred.
Build the selected set from rows graded Medium, or panel MAJOR with `blocking: false`; namespace ids by report identity plus local id, and remove only repeated appearances of the same source row. Different claims quoting the same anchor remain different findings. Output selected records and their count; pass that count to `route --medium` and precisely those ids, claims and source reports to the Medium reviser. B and H still come from the current completed review; historical blockers are not unioned into it.
If blocker repair changed an anchor, retain the selected id for assessment on the copy. Apply only a still-present defect whose replacement text can be identified safely; otherwise return `rejected`, with `declined <id>: anchor changed; repair not established` and the relevant blocker diff when known. Do not silently classify it fixed. Require exactly one applied/rejected fix-map row per selected id, with an applied reason naming its changed hunk, following /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:67. Rejected ids remain reported; a completed placed pass consumes the marker even if every id was rejected.
Acceptance: first B=2/M=5 then scoped B=0/M=0 selects five ids; a rewritten anchor still has a fix-map disposition; two different claims sharing an anchor both survive; regeneration plus a missing triggering report is visibly incomplete, not silently empty.

**INV-002: CONFIRMED.** Absence of a contract cannot identify a valid fresh package: `place` itself writes its minimal contract last, without `slug` (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:738-763). Therefore a contract-required check rejects legitimate input, while contract absence alone admits a typo.
Resolution: before reading routing state, require `--package` to be an existing non-symlink directory with a valid package id, under this checkout's real `.dev/tasks/to-do/`, containing a non-symlink regular `<id>.md` whose top-level slug equals that id. Reject missing paths, reserved empty leaves, wrong layout, archived/superseded sources, and symlinked managed ancestors as `E-REMEDIATE-SOURCE`. Check checkout ancestry using the existing root/tree validation pattern rather than trusting a directory named `to-do` anywhere.
A contract may be absent; when present it must be a regular file and pass strict key validation. Validate a contract slug only when present: B correctly identifies A's overstrict slug check. Also adopt the archived `superseded_by` cross-check before treating an unlinked replacement as first-review state. Test missing path, wrong live package, empty reservation, contract-free fresh plan, and `place`'s slug-free contract; a different fully valid live package remains a caller-identity risk, not a typo this predicate can prove impossible.

##### Other findings
- INV-003: MODIFY. Adopt A's chain-derived cycle count with required `--fix-cycles` as a cross-check; count surgical/regenerate links, not Medium links. Resolve the current loop boundary explicitly, never reset on a resumed invocation merely because a digest exists; only an explicitly new `--revise` sequence may start a new budget. Missing ancestors, cycles or inconsistent boundaries refuse automatic routing, rather than defaulting to zero. Digest presence is not proof of a clean outcome: FAIL and digest may be written together (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:91).
- INV-004: ACCEPT. Generalise the existing strict counter reader to reject duplicate, unreadable or malformed present route/Medium keys before any writes; absent Medium state means unused, but `true`, empty and null are not `used` (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:587-608).
- INV-005: MODIFY. Preserve today's B=0/H=6/M=0 => none and B=0/H=6/M=3 => medium, with explicit tests; today's zero-blocker row ignores H (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:19). Flag the acceptance-wording ambiguity for scope approval, not as permission to add an unrequested zero-blocker HIGH trigger.
- INV-007: ACCEPT. Document that regeneration consumes one blocker-process replacement cycle, Medium consumes none, and update the regenerate-chain final count assertion rather than retaining the old zero.
- INV-008: MODIFY. Locally override both the header and N-calculation clauses: final review uses `review: final`; a subsequent blocker re-review uses N=consumed blocker cycles+1, never parses that final header. Leave the shared prompt unchanged; its existing prior-number rule is explicit (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:45,49).
- INV-009: MODIFY. Permit one repaired-input retry on the identical candidate after an explicit incomplete result; an incomplete attempt is not a completed final review. A second incomplete, or an ambiguous interrupted attempt, stops partial with unresolved evidence, no digest, no handoff and no outward publication; retain the placed used marker. Never fabricate blocker ids to mark FAIL, and never start another Medium repair.
- INV-010: MODIFY. Do not spend the one pass on an unknowably partial id set: reconcile each source report's Medium count and unique graded rows before selecting. Any missing/ambiguous/duplicate source id skips automatic Medium repair visibly, names the report and discrepancy in unresolved, and leaves the marker unset without failing the plan for a Medium finding. Deduplicate repeated report copies, not different claims sharing an anchor.
- INV-012: ACCEPT. Repeat regeneration link flags only when the final package itself is that regenerated package; never overwrite a later surgical/Medium placement's immediate predecessor or route (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:644-652).
- INV-013: ACCEPT. Update the reviser description, trigger, Role, Method and Output for `pass_kind: blocking|medium`, exact selected ids and rejection of mixed grades; refresh its plugin twin without widening tools. The shared blocker REVISE prompt stays unchanged (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:54).
- INV-014: ACCEPT. Add every listed command, skill, reference, contract and public-document site to the change-or-justified-leave inventory; preserve historical tables with a current-policy note, not rewritten history.
- INV-015: ACCEPT. Update all existing Python/CLI route callers and negative tests, not only wording pins; add a script-twin byte-equality assertion and run command tests as well as skill/agent tests. Keep failure-injection, idempotence, all-rejected-pass and incomplete-final-review sequence tests.
- INV-016: ACCEPT. Obtain one explicit owner scope clearance in chat before implementation, listing added paths, helper behavior and changed wording pins; debate agreement is not that clearance.
- INV-017: MODIFY. Withdraw the A/B legacy-field gate predicate entirely; A22 expressly permits surgical lineage without review evidence (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_plan_gate.py:220-229,250-258). A count alone must never be described as proof of review.
- INV-018: MODIFY. Withdraw C's pending field and its mark-clearing behavior together; adding an unenforced pending field would buy no protection. `mark` retains its existing API and verdict ownership.
- INV-019: ACCEPT follow-up, not a Medium-only gate patch. **`gate` does not change in this issue at all**: no condition or error code changes, and the existing gate tests remain unchanged. REQ-1319006 protects the blocker process (/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/issue-summary.md:57); the A22 gap predates this change and must remain explicitly recorded as unresolved publication risk.
- INV-020: ACCEPT. Separate `FORCED_ROUTES = (none,surgical,regenerate)` from printed routes; validate both CLI and Python forcing against it. If forced surgery maps to medium or none, print forced=false because the requested route changed; test both mappings and rejection of forced medium.
- INV-021: QUALIFY. Keep the used marker through lineage and never reset it implicitly; that is the conservative implementation, not a claim that the owner explicitly settled lifetime versus per-run scope. Record that interpretation alongside the already-open revision semantics; no automatic reset in this issue.

##### Remaining disagreements
1. **B's strongest stale-anchor argument is valid about mechanics, not resolution:** exact-quote presence can be checked cheaply. But the finding schema also contains claim, category and requirement refs; changed quote text does not prove those obligations disappeared (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:61). Prefer A's explicit rejected disposition over B's silent removal from the brief; neither disappearance nor a presumed perfect re-review proves repair.
2. **A/B's strongest deduplication argument is avoiding duplicate edits.** Agree for repeated source rows, not for equal anchors: two claims can quote the same text and rest on different refs under that same schema. Keep both ids and permit an explicit rejected-as-already-addressed disposition naming the other fix, rather than deleting an obligation before assessment.
3. **B's strongest rollback argument is reusing existing undo operations to avoid leaving unreviewed text.** Those operations are destructive here: release deletes the replacement's contract/files, and restore restores the predecessor's old contract (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:549-584,767-799). After a completed Medium placement this erases the sole used marker and permits another pass on resume. Existing rollback remains correct for failed placement; extending it after an incomplete final review needs durable single-use/evidence preservation, not a claim of zero new behavior.
4. **A's strongest disk-chain argument is reliable recovery without new writers.** Accept its cycle cross-check, but not “zero coordinator trust”: `place` saves one report, whereas the regeneration link saves only counts. Report-inventory completeness and the resume/new-loop distinction still need explicit validation and tests, as INV-001/003 specify.

##### Final concessions
1. C's pending gate was a real safety improvement but exceeded the agreed blocker-process scope. I withdraw it, not the observation that unreviewed publication remains possible; do not claim an unchanged gate enforces completed final review.
2. C also missed accumulated Medium selection. Keep its strict id separation and failure tests, not its original redundant ordinal, per-review verdict writers, PASS flag or broad historical-document edits.
3. The smaller alternative is coordinator-only accumulation with no helper; I reject it here because selection/count equality and malformed inputs deserve deterministic tests. No measured line-count advantage or passing-suite claim is justified yet.
4. Evidence came from direct Read/Glob, not codegraph: no fresh-index envelope was supplied. No tests, live reviews or mirror comparisons were run; source checks do not establish reviewer obedience or safe publication after a crash.

##### Per-point positions
| point | superior variant (A, B, C or none) | confidence | one-line reason |
|---|---|---|---|
| S-002 | B | 90 | One used marker in place's first contract write; pending and all its writers are withdrawn. |
| X-006 | none | 94 | No gate change here; retain A22 and record the pre-existing gap for a separate scope decision. |
| S-006 | none | 85 | Accumulated selection and recovery checks invalidate the original unmeasured size comparison. |
| C-002 | A | 86 | Audit-only regeneration count; strict lineage validation replaces C's redundant historical veto. |
| C-010 | C | 95 | Keep failure tests, adding report accumulation, partial evidence, anchor collisions and post-review single-use recovery. |
| C-012 | none | 90 | Visible skip must also cover partial/ambiguous extraction; no variant originally specified the complete boundary. |
| C-013 | C | 94 | Keep eligibility mapping; make forced=false explicit whenever the requested route changes. |
| A-001 | none | 90 | Disk history reduces memory dependence but does not establish a complete report inventory or correct invocation identity. |
| A-005 | A | 84 | One final verdict/digest mark is sufficient for successful completion; interrupted publication is explicitly deferred, not solved. |


## Round 2.5: invariant probe

The fault-finder's full table is `invariant-probe.md` (24 findings: 2 HIGH, 13 MEDIUM, 9 LOW; 5 ADDRESSED, 19 UNADDRESSED). Its disposition after Round 3 is appended there under "Round 3 disposition". Both HIGH findings were confirmed by all three advocates against the real files and closed by an agreed resolution (INV-001: accumulate the Medium ids of the whole loop with a read-only helper; INV-002: validate `--package`).

## Scoring Matrix

Winner = the variant named superior by the majority of the three advocates in their last table (Round 3 where it changed, else Round 2); "none" = no variant's approach is acceptable as written and the debate named what is missing. Confidence = mean of the three last stated confidences, rounded.

| Diff point | Level | Winner | Confidence | Evidence summary |
|---|---|---|---|---|
| S-001 | L2 | A | 72 | Required, validated `--package`; `first_review` read from the package; `_cmd_route` is the only production caller (`remediate.py:125-134`) |
| S-002 | L3 | B (A equivalent) | 75 | One key `medium_pass: used`, written by `place` in its single contract write; `review_pending` withdrawn by its own advocate once `gate` stays unchanged |
| S-003 | L2 | A | 71 | Cap row ahead of every forced row; `route` has no cap today (`remediate.py:100-112`) |
| S-004 | L2 | B | 73 | `place --route surgical|medium`; `mark` unchanged (`remediate.py:1387`) |
| S-005 | L2 | C | 66 | `refs/return-contract.md`, `docs/user-guide/commands.md`, plugin twins and a scope clearance request |
| S-006 | L1 | none | 65 | The accumulation helper adds about 40 lines to every variant; no variant is clearly smallest |
| C-001 | L3 | A | 78 | History read from the package; every later routing already has `remediation_route` on it (`remediate.py:651,761`) |
| C-002 | L3 | A | 67 | `regenerations` stays written, audit only; `route` stops reading it |
| C-003 | L3 | A | 75 | `route` reads `medium_pass` from the package; no flag to forget |
| C-004 | L2 | C | 71 | `pass_kind`; exact, unique, complete fix-map ids checked before `archive` |
| C-005 | L1 | A | 66 | One appended exception clause keeps the three `/sc:implement` pins (`test_implement_severity_static.py:509-511`) |
| C-006 | L1 | A | 71 | Medium bullet: only the repair-prohibition clause changes; consent tail kept (`test_review_severity_mapping.py:123-133`) |
| C-007 | L1 | A | 69 | Dated note in the design record; no rewrite of history |
| C-008 | L1 | A | 65 | Snapshot table left intact; recipe followed |
| C-009 | L2 | A | 70 | One stop trigger: gate refuses or `route` prints `escalate` |
| C-010 | L2 | C | 72 | Failure-injection and idempotence tests, plus A's row-id agreement test and B's at-most-once invariants |
| C-011 | L2 | B | 62 | Only B compared the plugin twins with `cmp`; the probe re-ran it (six twins equal today) |
| C-012 | L3 | B | 75 | Skip and record, visibly; never fail a plan for a Medium finding; extended in Round 3 to partial readability |
| C-013 | L3 | C | 82 | Forced `surgical` with zero blockers maps to `medium` or `none`, printed forced false |
| X-001 | L3 | A | 78 | A regeneration counts as one of the 2 fix cycles (keeps `pragmatic.md:320`, "never run a fourth review") |
| X-002 | L3 | A | 71 | Final review surface is the changed hunks (`document_review_loop_prompts.md:46`); repaired Medium ids are context only |
| X-003 | L3 | C | 80 | A forced `regenerate` at a later review is dropped and the automatic rows decide |
| X-004 | L3 | A | 96 | Fact check: `tests/skills/test_worker_contract.py:4639` requires `- 2026-12-03 (O8):` |
| X-005 | L2 | none | 68 | S3 stays untouched; the outside-cap final review goes into the S2 exception clause |
| X-006 | L2 | none | 83 | `gate` does not change in this issue: case A22 (`test_plan_gate.py:220-229`) pins the current pass, REQ-1319006, and the gap predates this issue |
| X-007 | L3 | A | 70 | Lineage never reopens a regeneration; `--revise` of a repaired package stays an owner question |
| A-001 to A-006 | L3/L2 | QUALIFY (A-006 ACCEPT) | - | See "Shared assumptions" below |

Residual points opened in Round 3 (not in `diff-analysis.md`; each closed by a 2 of 3 vote):

| Point | A | B | C | Result |
|---|---|---|---|---|
| R-1 Medium id whose anchor a blocker repair changed | keep in brief, reviser rejects with `declined <id>` | filter out before the brief | keep, rejected disposition | keep in the brief, fix map rejects (A, C) |
| R-2 `--fix-cycles` | derive from the chain, flag is a cross-check | derive and drop the flag | cross-check, required | derive from the chain and require the flag as a cross-check (A, C) |
| R-3 incomplete final review | retry once, then escalate with `unresolved`, no digest | roll back with `release` and `restore` | retry once, then stop `partial`, keep the used marker | retry once, then stop `partial`/escalate with no digest and the marker kept (A, C); B's rollback rejected because `release` and `restore` erase the marker (C, verified at `remediate.py:549-584,767-799`) |
| R-4 Medium id de-duplication | same anchor: keep the latest | same | only repeated source rows | same anchor (A, B); refined in `refactor-plan.md` to anchor and category, because C showed one anchor can carry two claims |

### Shared assumptions (final responses)

| Id | Response | Qualifier carried into the plan |
|---|---|---|
| A-001 | QUALIFY (3 of 3) | Package-derived state removes forgotten history flags, not a wrong package path or a wrong cycle count: validate `--package`, cross-check `--fix-cycles` |
| A-002 | QUALIFY (3 of 3) | Medium id extraction is unproven on both report paths; skip and record, never invent |
| A-003 | QUALIFY (3 of 3) | A missing findings block is `incomplete`, never zero; an empty block is zero |
| A-004 | QUALIFY (2) / REJECT (1) | More pins exist than the variants listed: `tests/skills/test_plan_gate.py:220-229`, `test_workflow_remediation.py:1091-1187`, `test_review_loop_extension.py:76,93`; no variant ran the suite |
| A-005 | QUALIFY (3 of 3) | One final `mark` suffices for the happy path; an interrupted run is a pre-existing `gate` gap, recorded as a follow-up |
| A-006 | ACCEPT (2) / QUALIFY (1) | "First review" = first review of a package lineage; `--revise` of a repaired package and a lifetime versus per-run Medium pass stay owner questions |

## Convergence Assessment

- Points resolved: 36 of 36 (32 diff points plus 4 residual points), by the majority rule (2 of 3, or unanimous); about half were unanimous by Round 3
- Alignment: 100%
- Threshold: 75%
- Status: CONVERGED (taxonomy levels all covered; the invariant gate passed after Round 3: INV-001 and INV-002 resolved, no HIGH UNADDRESSED item remains)
- Unresolved diff points: none. Questions the debate could not settle because they are the owner's, not the advocates' (carried into the merged output as open questions): whether a first review with zero blockers and six or more HIGH labels regenerates (INV-005); whether the Medium pass is once per package history or once per run (INV-021); what `--revise` of an already repaired package may do (X-007); scope clearance for the files outside the issue's allowed list (INV-016); whether to file a follow-up issue for the unreviewed-placement `gate` gap (INV-017 to INV-019).
