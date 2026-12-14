# Round 1 statement: advocate for Variant B

## Position summary
B is the lowest-risk way to build the owner's rules. Its `route()` signature only adds parameters at the end, so no existing call breaks. It reuses the existing `reserve`/`prepare`/`archive`/`place` chain with one new `place --route` value, adds one contract key, and deletes the dead `REGEN_CAP`. I concede three real holes: a dropped "later" signal fails toward a regeneration, B's claim that `gate` refuses an unreviewed placed package is false, and B's regenerate chain allows a fourth review. Each one can be closed with a small, targeted addition rather than by adopting A's breaking signature or C's new state machine.

## Steelman of the others
**A.** A's strongest idea is that "first review" is a fact about the package's history, not something the coordinator has to remember. `route --package` reads `remediation_route` and `medium_pass` from the contract, so a resumed run, a `--revise` run or a coordinator that forgets a flag cannot reopen a regeneration. This targets the very failure the issue describes. A also counts a regeneration as a fix cycle, which keeps S3's "never run a fourth review" (`pragmatic.md:320`) literally true. And it makes the cap row R1 run before every forced row, which is the simplest place for it.

**C.** C's strongest idea is that a placed but unreviewed package must not look publishable. Its `review_pending` key, with a `gate` refusal, closes a gap that A and B leave open (see weakness B-1 below). C is also the only variant that handles `--forced surgical` with zero blockers correctly: it prints `medium` or `none`, never an empty blocker brief. It is also the only one that lets a stale forced `regenerate` fall back to the automatic route at a later review instead of escalating a plan that may be clean. Its failure-injection and idempotence tests are the most thorough.

## Strengths of my variant
1. **Append-only signature.** Today's `_cmd_route` calls `route` with seven positional arguments (`remediate.py:126-134`). B adds `fix_cycles=0, medium_pass_used=False` after `owner_order`, so those calls and every existing test row still bind. A's required keyword-only `first_review` breaks every one of them on purpose.
2. **No change to the writers.** `mark` keeps `--route` with `choices=("regenerate",)` (`remediate.py:1387`). The `regenerations` counter keeps its writer, `mark`'s link call (`remediate.py:653-665`), and `place` keeps carrying it forward (`remediate.py:734-736,762`). Only the literal `remediation_route: surgical` at `remediate.py:761` becomes a parameter.
3. **Deletes dead code instead of keeping it.** Once a regeneration requires `regenerations == 0`, the `REGEN_CAP = 3` branch (`remediate.py:66-68,100-101`) can never be reached, so B deletes the constant and its test. A deletes it too. C keeps `G` as a veto, which amounts to the same thing.
4. **The smallest change.** About 45 lines in `remediate.py`, against A's +55/-30 and C's 180-260. B adds one contract key (`medium_pass: used`) against C's three, and it does not change the "mark once" rule (`refs/remediation.md:51,57`), which C has to rewrite.
5. **S2 changes by one appended clause.** The pinned substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL." (`test_implement_severity_static.py:509-511`) all survive, and "not rechecked" stays literally true because the final review lists the repaired Medium ids as context only. C has to rewrite S2 and S3, and it rechecks those ids.
6. **O8 keeps the pinned prefix.** `_check_standing_orders` asserts `bullet.startswith(f"- {date} ({oid}):")` (`test_worker_contract.py:4639`). B's O8 keeps `- 2026-12-03 (O8):` and the key phrase "no plan is pushed with any open blocker" (`:4595`).
7. **Unreadable Medium ids degrade safely.** If a review reports M >= 1 but no Medium id can be read, B skips the pass, records one `unresolved` line and routes to `none`. A clean plan is never blocked by a parsing miss. A has no fallback. C refuses the whole remediation.
8. **The scenario test pins the invariants.** `test_review_sequences_walk_route` asserts that `regenerate` appears at most once and only at step 1, and that `medium` appears at most once, across six whole sequences. These are the owner's rules stated as properties, not as single rows.

## Weaknesses found in the others
1. **A, breaking signature.** "`first_review` is keyword-only and required: every old positional call ... fails loudly". This also removes `--regenerated-already` and `--regenerations` from the command line. Every `test_route`/`test_cli_*` row has to be rewritten, and any prose or in-flight coordinator that uses the old flags stops working, for a gain that an optional flag could deliver (see per-point S-001).
2. **A, owner order beats the first-review rule.** Row 18 (forced `regenerate` with owner order at a later review gives `regenerate`, true) lets a flag reopen the owner's settled "regeneration only after the first review". A itself parks this as Q2.
3. **A, dead carry.** A's `mark` regenerate link carries `medium_pass` forward. A regeneration can only follow the first review, and the Medium pass can only follow it, so no package that gets regenerated can carry `medium_pass: used`. The carry never fires.
4. **A, header conflict it names itself.** The final review writes `review: final`, which the RE-REVIEW prompt's "Use no other header variant" forbids (A's K4).
5. **C, O8 fails the existing order check.** C's text opens "- 2026-12-03 (O8), revised by the owner's 2026-12-12 decision:". It does not start with `- 2026-12-03 (O8):`, so `_check_standing_orders` fails (`test_worker_contract.py:4639`).
6. **C, S3 edited in 11 copies.** C changes "never run a fourth review" (`pragmatic.md:320`) to "never run a fourth blocker-process review" in every verbatim copy. The cap wording pinned at `test_review_severity_rule.py:237` survives, but this widens a change the owner limited to the workflow plan review across eleven files that serve other loops.
7. **C, too much state for a routing fix.** C adds `mark` flags `--review-number --medium-pass-used --review-pending --review-pass`, has `place` call `mark` internally, and replaces "mark once" with one `mark` per review. That rewrites the verdict flow the brief protects ("`mark` stays the one writer of verdict keys"), all to close one gap that a single `gate` condition can close.
8. **C, the budget never resets.** "Never reset the budget on a new package or a new invocation." A `--revise` run on a package left at C = 2 escalates immediately, with no repair. That is a behaviour change nobody asked for. A explicitly rejects it ("a `--revise` run must start a new loop").
9. **C, rechecking Medium ids.** The final review brief carries the "prior Medium ids" and checks them. That is why C must rewrite S2 to "Outside that workflow exception, Medium and Note findings are not rechecked". It is a wider wording change than the owner's decision needs.

## Concessions
1. **A dropped signal fails toward `regenerate`, not toward `surgical`.** B's section 1 says that a coordinator who forgets a flag "can at worst lose a regeneration it was owed". That is backwards. When every "later" signal is absent, `route` treats the review as a first review, and a first review may regenerate. B's own risk 1 admits this. Minimal fix: add an optional `--package` to `route`. When it is given, the presence of `supersedes` or `remediation_route` in that contract counts as a fifth "later" signal. Old calls still work, and A's lineage guarantee applies wherever the coordinator passes the path.
2. **B's `gate` claim is false.** B says the placed package "has no digest, so `gate` refuses it (`:1067-1072`)". Those lines refuse only when a verdict is present without a digest. A placed package has neither, so `_gate_package` returns `unreviewed` with no refusal (`remediate.py:1073-1078`), and `gate` reports `status: ok` with the package listed under `unreviewed` (`remediate.py:1236-1243`). Minimal fix, with no new key: `gate` refuses a contract that has `supersedes` but no `reviewed_plan_sha256`. C's pending idea gets the same protection from keys `place` and `mark` already write (`remediate.py:650,761`). This needs checking against older packages that may have `supersedes` but no digest.
3. **The regenerate chain allows a fourth review.** B's longest chain is review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4. `pragmatic.md:320` says "never run a fourth review", and `refs/remediation.md:57` counts the first review in the 3. A and C count the regeneration as a cycle. I now judge that reading more faithful to S3 and to "within the existing caps".
4. **A forced `regenerate` at a later review prints `escalate`, even when the plan is clean.** B's later branch returns `escalate`, true, before it looks at `blocking`, so a `--remediate regenerate` run whose second review is clean still escalates. Today's code behaves the same way (`remediate.py:110-111`), but C's fallback to the automatic route is better.
5. **`--forced surgical` with zero blockers prints `surgical`, true** (C-013). That sends a blocker brief with no blocker ids, which is exactly the hazard B used to reject a scope flag. C is right here.
6. **B misses `refs/return-contract.md`.** B adds the `medium_pass` key without documenting it in the contract reference. A and C both list that file.
7. **B mixes two readings of "first review".** For regenerations, B uses the package's history (`regenerations`). For surgical cycles and the Medium pass, it uses the current run (OQ-3). Concession 1's `--package` signal settles this in favour of package history.

## Shared assumptions
- A-001: QUALIFY. B depends on the coordinator's flags the most. Concession 1's optional `--package` would move the "later" signal onto contract keys and leave only `--fix-cycles` as caller memory.
- A-002: QUALIFY. Not verified in any variant. B's skip-and-record fallback (strength 7) makes a miss safe, and A and C should adopt it.
- A-003: ACCEPT. `refs/remediation.md:36` already takes later-cycle counts from the re-reviewer card's findings block, counted the same way, and a Medium count from a review limited to changed hunks is still a count.
- A-004: QUALIFY. `test_review_loop_extension.py:93` ("never start a fourth review") and `test_review_severity_rule.py:237` (the pinned cap text) also pin wording near S3. A and B leave S3 alone, but C's S3 edit has to be checked against both.
- A-005: QUALIFY. One final `mark --review-digest` hashes the final plan correctly (`remediate.py:666-671`), but only on the happy path. If a run is interrupted after `place`, `gate` returns `ok` with the package marked `unreviewed` (`remediate.py:1073-1078`). See concession 2.
- A-006: QUALIFY. No variant cites the owner on this. Reading it as package history is safer, and B should adopt it through the `--package` signal (concession 1). The owner should confirm it for the `--revise` case (B's OQ-3).

## Per-point positions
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
