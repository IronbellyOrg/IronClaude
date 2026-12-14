# Round 2 statement: advocate for Variant A

## Response to criticisms

1. **"A's required keyword breaks every call and the CLI flags" (B weakness 1).** I keep this, on evidence. The only production caller of `route` is `_cmd_route` (`remediate.py:125-134`). The coordinator reaches `route` only through the CLI, and the prose that tells it how is changed in the same commit. So the churn lands in tests inside the allowed file. An old command line meets argparse's exit 2, and REF already says "On failure ... stop and report, do not improvise" (`refs/remediation.md:5`). Failing loudly is the intended behaviour, not a side effect.
2. **"An owner order lets a later review regenerate" (row 18; B weakness 2, C weakness 1).** Conceded. The owner's rule is "regeneration only after the first review" (seed brief, Problem Statement (1)), and A's own Q2 left the point open. Fix: R4 (drop a forced `regenerate` when the review is not first, printed `forced: false`) moves ahead of R2. An owner order can still force `surgical` or `none` ahead of the more-than-six clamp, and it can never get past the cap row R1.
3. **"The carry in `mark`'s regenerate link can never fire" (B weakness 3).** Conceded, once row 18 is gone. A Medium pass needs B = 0, and a first review with B = 0 and M >= 10 regenerates instead of taking the Medium pass. After a Medium pass the plan is placed with `remediation_route: medium`, so it can never be regenerated. I drop the carry, so `mark` is now unchanged.
4. **"The `review: final` header breaks the RE-REVIEW rule" (B weakness 4).** Partly conceded. The shared core says that N is PRIOR's number plus 1 and "Use no other header variant" (`document_review_loop_prompts.md:45`). After two surgical cycles, though, that rule would print `review: 4 of 3`, which is worse. A confines the override to the REF final-review brief and leaves the shared prompt file untouched. `route` learns "Medium pass used" from the package, not from the header, so no routing depends on that header.
5. **"A forbids checking the repaired Medium ids, but a fix can be ineffective" (C weakness 5).** The shared re-review core already limits the review surface to "the hunks changed against BASELINE ... plus the prior blocking findings". It says a finding outside that surface is never blocking, and it tells the reviewer to "list Medium and minor findings under follow-up candidates" (`document_review_loop_prompts.md:46,49`). A's final review uses exactly that surface. A botched or ineffective Medium fix sits on a changed hunk, so it is graded there as a new `origin=changed` finding. Nothing goes unseen, and S2's "not rechecked in later rounds" (`pragmatic.md:319`) stays true in meaning.
6. **"Marking only at the end loses intermediate state on interruption" (C, A-005).** The state A routes on is not written by the final `mark`. `place` writes `supersedes` and `remediation_route` in the one `_write_new` of the new contract (`remediate.py:758-763`). The regenerate link writes `remediation_route` in the link call made before routing (`remediate.py:650-651`), an order already pinned by PR 1214 (`test_workflow_remediation.py:1162-1166`). A resumed run therefore loses only `--cycles`. C's own concession 3, that the pending marker must be in the first emitted contract, describes exactly what the lineage keys already are.
7. **Holes I found in A myself.** (a) A coordinator that passes the wrong `--package` (the archived original) at a later review gets "first review". The `first_review` check with `cycles > 0` catches that after any blocker cycle, but not after a Medium pass at C = 0. Fix: `_cmd_route` refuses `E-REMEDIATE-SOURCE` when the package lies under `archive/` or its contract has `superseded_by`, which `archive` writes (`refs/remediation.md:48`). (b) A's claim that "the clamp sentence keeps its pinned wording" is false. Inserting "on the first review" breaks the exact substring at `test_workflow_remediation.py:1102-1106`. And A's rewrite of REF section 5 (`:84`) drops one of the two "a worker with no user applies the stop definition" phrases that `:1152` counts. Fix: keep that clause in the rewritten section-5 escalate sentence, and update the clamp pin in the allowed test file.

## Updated assessment

**B** has moved toward A. In Round 1 it proposed an optional `--package` lineage signal, counting the regeneration as a cycle, and one `gate` condition. What still separates us is whether `--package` is optional or required, and whether `regenerations` serves as a veto. If `--package` is optional, a coordinator that forgets to pass it falls back to the four in-memory signals, which is the failure the issue describes. And once B adds its own concessions, its ~45-line size advantage mostly disappears. B is right on `place --route`, on the skip-and-record fallback, and on its at-most-once scenario invariants.
**C** has the best negative cases (C-013, X-003) and the best failure-injection tests. It conceded both pin breaks (O8 and the Medium bullet). Its central addition, `review_pending`, protects against something that a gate condition on keys `place` already writes in one atomic contract write protects against just as well (New evidence 1-4). That is cheaper than three new keys, four new `mark` flags and a second write path.

## New evidence

1. `_gate_package` reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`remediate.py:1019-1022`); it never reads `supersedes`. A package with neither a verdict nor a digest is `unreviewed` and gets no refusal (`:1073-1078`). `gate` then prints `status: ok` and lists the package under `unreviewed` (`:1236-1243`). So for a package with `supersedes` and no digest, `gate` today returns `ok`.
2. `gate` checks only the live states: `TOUCHED_RE = ^\.dev/tasks/(to-do|done)/` (`remediate.py:804`). The intermediate placed packages of a multi-cycle chain are archived, so they are never gated. A "`supersedes` without a review" refusal therefore cannot fail a correct chain.
3. The owner's publish-ok record can lift only `E-PLAN-REVIEW-FAIL` refusals (`remediate.py:1188-1189`). The refusal code chosen for a new gate condition decides whether a legacy package can be released.
4. `mark` writes `review_verdict` only on `--review-fail` (`remediate.py:632-639`), and it writes `fix_cycles` whenever that flag is given (`:642-643`). A cleanly re-reviewed package from before this change therefore carries `fix_cycles` but no verdict. A placed package that was never reviewed carries neither.
5. The Wave 5 keep-list names seven keys, `supersedes`, `remediation_route`, `finding_counts`, `fix_cycles`, `review_verdict`, `open_blockers` and `reviewed_plan_sha256`, but not `regenerations`. However, Wave 5 "merges into the contract ... and never replaces the file" (`SKILL.md:109`). My Round 1 suggestion that `regenerations` is at risk there was overstated.
6. The Medium bullet's pins are: it starts with "- Among minor findings, one that describes a real but non-blocking weakness"; it contains "is Medium", "never fails a review" and "never appears in a reviser brief"; it contains the ask-once sentence, "no issue is created without the user's answer" and "only records the list" (`test_review_severity_mapping.py:123-133`). A's bullet keeps all of these. It still contains "never appears in a reviser brief" after the "outside the `/sc:workflow` plan review" clause.
7. The prose pins a change must update are all in `test_workflow_remediation.py`: `:1094-1097` (the usage line and `--regenerations`), `:1102-1106` (the clamp sentence), `:1115-1123` (the cap and the escalate-at-cap stop), `:1131-1132` (the SKILL counter sentences), `:1152` (the stop-definition phrase counted twice) and `:1187` (`route(7,0,0,regenerations=3)` gives `escalate`). No test pins `refs/remediation.md:3` or `:19`: a grep of `tests/` for their wording finds nothing.

## Proposed resolution of the split points

- **S-001:** `route(blocking, label_high, medium, *, first_review, cycles=0, medium_pass_used=False, forced=None, owner_order=False)`. The CLI requires `--package <dir>` and `--cycles <0-2>`, and `--regenerated-already` and `--regenerations` are removed. `_cmd_route` reads `first_review` (no `remediation_route` key) and `medium_pass_used` (`medium_pass: used`) from the contract. It refuses `E-REMEDIATE-SOURCE` for a package under `archive/` or one with `superseded_by`, and refuses `first_review` together with `cycles > 0`.
- **S-002:** One new key, `medium_pass: used`. `place --route medium` writes it in the same single contract write as `supersedes` and `remediation_route: medium`. `place` carries it through `LINEAGE_KEYS = ("regenerations", "medium_pass")`, and `mark` is unchanged. Document it in `refs/return-contract.md` (`:20` gains `medium`, plus a new line for the key) and add `medium_pass` to the Wave 5 keep-list. No `review_number` and no `review_pending`.
- **C-002:** `regenerations` keeps its writers (`remediate.py:653-665,734-736,762`), and `route` no longer reads it. Delete `REGEN_CAP` and its test, and change the comment at `return-contract.md:27` to "audit only; `route` does not read it". Only `remediation_route` decides "not first": one source needs no rule for resolving contradictions between two.
- **X-002:** The final review uses the RE-REVIEW core with BASELINE = the archived plan from before the Medium pass, a surface of only the hunks the Medium pass changed, and no list of prior blocking findings. The brief lists the repaired Medium ids and the fix map "as context only". The reviewer grades any defect on a changed hunk as a new finding and never marks a Medium id resolved or open.
- **X-006:** `mark` is unchanged. `_gate_package` adds `supersedes` to its key reads. A contract that has `supersedes` but none of `review_verdict`, `reviewed_plan_sha256` and `fix_cycles` refuses with `E-PLAN-REVIEW-FAIL` on key `reviewed_plan_sha256`, message "a repaired package was placed but never reviewed". The `fix_cycles` exemption spares legacy packages that were marked clean (item 4). The code keeps the refusal liftable by the owner's record (item 3), and archived intermediate packages are never gated (item 2).

## Shared assumptions

- A-001: QUALIFY. Only `--cycles` stays in coordinator memory. The two new refusals (archived or superseded package; `first_review` with `cycles > 0`) catch a wrong `--package`.
- A-002: QUALIFY. Still unverified. Adopt B's fallback: skip the pass, record one `unresolved` line, and route as `none`; leave `medium_pass` unset.
- A-003: QUALIFY. The core requires a findings block (`document_review_loop_prompts.md:50`), and REF:36 counts it. A missing block makes the review `incomplete`, never a count of zero (C is right).
- A-004: QUALIFY. This round found three more pins inside the listed file that A's prose breaks (`test_workflow_remediation.py:1102-1106,1123,1152`). No variant ran the suite.
- A-005: QUALIFY. One final `mark` is enough for the verdict and digest, because the routing state is written by `place` and by the link `mark` (`remediate.py:650-651,758-763`). The X-006 gate condition covers an interrupted run.
- A-006: ACCEPT. All three advocates now favour lineage (REQ-1319008). Whether `--revise` of a repaired package may regenerate (K2) stays a named owner question.

## Per-point positions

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
