# Round 2 statement: advocate for Variant B

## Response to criticisms

1. **"B lets the blocker process run a fourth review" (A R1-1, C R1-6).** Conceded in Round 1 and kept conceded. `pragmatic.md:320` says "never run a fourth review". The regeneration counts as one of the 2 fix cycles: the coordinator adds 1 to `--fix-cycles` after a regeneration, and B's cap row then stops the chain at review 3.
2. **"B's `gate` claim is false" (A R1-2, C R1-2).** Conceded. I re-read the code this round. `_gate_package` reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`remediate.py:1019-1022`). A contract with neither a verdict nor a digest is `unreviewed`, with no refusal (`:1073-1078`), and `gate` then prints `"status": "ok"` (`:1238-1243`). So a placed package with `supersedes` and no digest passes `gate` today. The fix is under X-006 below.
3. **"Four coordinator-held flags; a forgotten `--fix-cycles` can regenerate after a surgical cycle" (A R1-3, C R1-3, A R2 on optional `--package`).** Conceded, and I go further than my Round 1 fix. An optional `--package` still falls back to memory when it is forgotten, which is A's point. B's own reason for not reading the contract was wrong. B said `route` "writes nothing and takes no `--root`" (`remediate.py:1318`), but reading one contract through `--package` needs no root and writes nothing, the same way `mark` takes `--package` and no `--root` (`refs/remediation.md:92`). I now accept `--package` as **required** at the CLI (S-001 below).
4. **"B escalates on an illegal force" (A R1-4).** Conceded. A forced `regenerate` at a later review is dropped (`forced` false) and the automatic later-review row decides. This is C's X-003 behaviour, which A also adopted in its Round 2 (point 2). B's extra stop trigger for that case (C-009) disappears with it.
5. **"Skip-and-record turns a required repair into optional work" (C R1-4).** Kept, on evidence. A Medium finding "never fails a review" (`pragmatic.md:323`), and the workflow pins "findings never change the workflow `status`" (`test_workflow_remediation.py:1134`). Refusing the whole remediation because a Medium id cannot be read would let a Medium finding stop a clean plan. I take C's point that a silent skip is not enough: the skip leaves `medium_pass` unset, writes one `unresolved` line that names the review report, and says so in the run report.
6. **"Not rechecking the repaired Medium ids misses an ineffective fix" (C R1-5).** The shared re-review core limits the surface to "the hunks changed against BASELINE ... plus the prior blocking findings" (`document_review_loop_prompts.md:46`). It also tells the reviewer to "Inspect changed behavior and the dependencies it touches" (`:52`). A Medium fix that is wrong or does nothing useful lies on a changed hunk, so it is graded there as a new finding. An id the reviser `rejected` changed no text and remains a follow-up candidate, which is what S2's "not rechecked in later rounds" (`pragmatic.md:319`) already says.
7. **"B's size advantage mostly disappears once its concessions are added" (A R2).** Partly conceded. Required `--package`, the gate condition and the cap-counts-regeneration rule add lines. By my own estimate, not a measurement, the script change grows from about 45 to about 70 lines. It stays below A's +55/-30 only because `mark` stays unchanged, a point on which A has now converged too (A R2 point 3).

## Updated assessment

**A** has moved onto B's writer model. Its Round 2 drops the `mark` carry, so `place` is the only writer of the new key and `mark` is unchanged, which is exactly B's S-002/S-004. On the "first review" signal A is right: `remediation_route` is already written before every later routing. The link `mark` writes it before the regenerated package is routed (`remediate.py:650-651`, pinned at `test_workflow_remediation.py:1162-1166`), and `place` writes it on every repair (`:761`). One key read from the package does the work of B's four in-memory signals. I move to A on C-001, C-002 and C-003. A's added refusals (an archived or `superseded_by` package; `first_review` together with cycles > 0) are cheap and catch a wrong `--package`. I adopt them.
**C** is right on C-013, X-003 and the failure-injection tests, and it has conceded both of its pin breaks (O8 and the Medium bullet). Its `review_pending` key and per-review `mark` remain the widest change. One `gate` condition on keys that `place` writes in a single write gives the same protection (X-006).

## New evidence

1. **`gate` with `supersedes` and no digest:** the package is classed `unreviewed` with no refusal (`remediate.py:1073-1078`), and `gate` returns `ok` (`:1238-1243`). `gate` checks only live packages, `TOUCHED_RE = ^\.dev/tasks/(to-do|done)/` (`:804`), so archived intermediate packages of a chain are never gated.
2. **Callers of `route`:** the only production caller passes seven positional arguments (`remediate.py:126-134`). Every test passes the three counts by position and everything else by keyword (`test_workflow_remediation.py:23-44, 67-109, 123, 129, 1187`). B's append-only signature therefore saves test churn and nothing more. Under B, 12 of the 14 `test_route` rows (`:23-44`) still bind unchanged. Under a required keyword, all of them gain one argument. That is a small cost, not a safety argument.
3. **One key gives all the "later" signals:** the link `mark` writes `remediation_route` before routing (`refs/remediation.md:83`, `remediate.py:651`), and `place` writes it on every repair (`:761`). Whenever `regenerated_already`, `regenerations >= 1` or an in-run fix cycle would have said "later", that key is already on the package being routed.
4. **The Wave 5 keep-list today** (`SKILL.md:109`) names seven keys: `supersedes`, `remediation_route`, `finding_counts`, `fix_cycles`, `review_verdict`, `open_blockers` and `reviewed_plan_sha256`. It names neither `regenerations` nor a Medium key, and Wave 5 "merges ... and never replaces the file".
5. **Medium bullet pins** (`test_review_severity_mapping.py:123-133`): the opening "- Among minor findings, one that describes a real but non-blocking weakness"; "is Medium"; "never fails a review"; "never appears in a reviser brief"; the ask-once sentence; "no issue is created without the user's answer"; and "only records the list". B's edit inserts one exception clause after "never appears in a reviser brief" in the bullet's second sentence (`pragmatic.md:323`), so every pinned string survives.
6. **Prose pins:** all of them are in `test_workflow_remediation.py`: `:1093-1097` (usage line, `--regenerations`), `:1102-1106` (clamp sentence), `:1115-1124` (cap of 3 and escalate-at-cap), `:1131-1132` (SKILL counter sentences), `:1152` (the stop-definition phrase must appear exactly 2 times) and `:1187` (`route(7,0,0,regenerations=3)`). No test pins the wording of `refs/remediation.md:3` or `:19`. I grepped `tests/` for "Only blocking findings are ever repaired" and "the plan stands, whatever": no match.

## Proposed resolution of the split points

- **S-001:** `route(blocking, label_high, medium, forced=None, owner_order=False, *, first_review, fix_cycles=0, medium_pass_used=False)`. The CLI requires `--package <dir>` and takes `--fix-cycles <0-2>`, the name `mark --fix-cycles` already uses (`remediate.py:642-643`). It removes `--regenerated-already` and `--regenerations` (now redundant, New evidence 3). `_cmd_route` sets `first_review` when the contract has no `remediation_route` key, and sets `medium_pass_used` from `medium_pass: used`. It refuses `E-REMEDIATE-SOURCE` for a package with `superseded_by` or one under `archive/`, and refuses `first_review` together with `fix_cycles > 0`. Delete `REGEN_CAP` and its test (`test_workflow_remediation.py:116-117`).
- **S-002:** One new key, `medium_pass: used`. `place --route surgical|medium` (default `surgical`) writes `remediation_route: <route>` and, when the route is `medium` or the archived contract carries the key, `medium_pass: used`, in its single `_write_new` (`remediate.py:758-763`). Generalise `_read_regenerations` (`:587-608`) into a reader that takes the key and its value pattern, keeping its refusals. `mark` is unchanged. Add `medium_pass` to the `SKILL.md:109` keep-list and to `refs/return-contract.md`.
- **C-002:** `route` no longer reads `regenerations`. The counter keeps its writers unchanged (`remediate.py:653-665,734-736,762`) as an audit record, documented as "audit only; `route` does not read it". The cap-chain test at `:1172-1200` keeps its counter asserts and changes its `route` assert to `surgical` on a later review.
- **X-002:** No recheck. The final review uses the RE-REVIEW core with BASELINE = the archived plan from before the Medium pass, a surface of only the hunks the Medium pass changed, and no prior blocking findings. The brief lists the repaired Medium ids and the fix map "as context only; never mark them resolved or open". Any defect on a changed hunk is graded as a new finding. The REF brief replaces "review N of 3" with "the one final review after the Medium pass, outside the 3-review count". `document_review_loop_prompts.md` stays unedited.
- **X-006:** `mark` is unchanged. `_gate_package` also reads `supersedes`. A contract that has `supersedes` and none of `review_verdict`, `reviewed_plan_sha256` and `fix_cycles` refuses with `E-PLAN-REVIEW-FAIL` on key `reviewed_plan_sha256`, message "a repaired package was placed but never reviewed". The `fix_cycles` exemption is A's refinement: it spares packages from before the digest that were marked clean. The refusal code stays liftable by the owner's record (`remediate.py:1188`). New tests: place, then gate gives refused; place, then the final `mark --review-digest`, then gate gives ok.

## Shared assumptions

- A-001: QUALIFY. With `--package` required, only `--fix-cycles` stays in coordinator memory, and the two refusals in S-001 catch a wrong package.
- A-002: QUALIFY. Still unverified on either path. Skip, record and leave `medium_pass` unset, because findings never change `status` (`test_workflow_remediation.py:1134`).
- A-003: QUALIFY. The core requires a findings block (`document_review_loop_prompts.md:53`). A missing block makes the review `incomplete`, never a count of zero.
- A-004: QUALIFY. This round confirmed six prose pins a change must update (New evidence 6). No variant has run the suite.
- A-005: QUALIFY. One final `mark` is enough for the verdict and digest, because `place` and the link `mark` write the routing state, but only together with the X-006 gate condition for an interrupted run.
- A-006: ACCEPT. "First review" means no `remediation_route` on the package. Whether a `--revise` of a repaired package may regenerate stays an owner question.

## Per-point positions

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
