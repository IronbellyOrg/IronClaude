# Diff Analysis: spec Comparison (blind: variants are labelled A, B, C)

## Metadata

- Generated: 2026-12-13T04:58:00+00:00
- Variants compared: 3 (A = `blind/variant-A.md`, B = `blind/variant-B.md`, C = `blind/variant-C.md`; 253, 248 and 257 lines)
- Total differences found: structural (6), content (13), contradictions (7), unique contributions (10), shared assumptions (6 promoted of 8)
- Debate diff points (denominator for convergence): 6 + 13 + 7 + 6 = 32 (S-001..S-006, C-001..C-013, X-001..X-007, A-001..A-006)
- Taxonomy level per point is given in the last column of each table (L1 surface, L2 structural, L3 state mechanics).
- Method note: the three specs share the same ten-section layout and the same owner decisions. All three agree on: a new printed route value `medium` that `--forced` does not accept; one reviser agent with an unchanged `Read, Edit, Grep, Glob` allowlist and a pass-specific Medium brief; `REGEN_CAP` removed; zero blockers with M >= 10 regenerates only on a first review; a later review with blockers is always `surgical`; the Medium pass is outside the 2-cycle cap and runs once; S2 keeps "never starts a fix pass" through an exception clause so the `/sc:implement` pin holds; the plan for `docs/designs/surgical-remediation.md` is a dated note or update, never a rewrite of history.

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|---|---|---|---|---|---|
| S-001 | `route()` signature and CLI | keyword-only, required `first_review`; `--package <dir>` and `--cycles <n>` required; `--regenerated-already` and `--regenerations` removed (breaking) | append-only: `fix_cycles=0`, `medium_pass_used=False` added after `owner_order`; every old call still works; "first review" derived inside | old seven inputs kept; keyword-only `review_number`, `fix_cycles`, `medium_pass_used` added; old flags kept | High | L2 |
| S-002 | New persisted contract keys | one: `medium_pass: used` (lineage key carried by `place` and the regenerate link of `mark`) | one: `medium_pass: used`, written and carried by `place` only | three: `review_number`, `medium_pass_used`, `review_pending`; `mark` writes them; `gate` refuses `review_pending` | High | L3 |
| S-003 | Where the 2-cycle cap is enforced | `route` row R1, before every forced row including an owner order | `route`, in the "later review" branch only (a first review has `fix_cycles` 0) | `route` budget row, first; budget defined as C >= 2 | Low | L2 |
| S-004 | `place` / `mark` surface | `place --pass blocker|medium`; `mark` unchanged except carrying `medium_pass` in its regenerate link | `place --route surgical|medium`; `mark` and `gate` unchanged; helper `_read_contract_value` extracted | `place --route surgical|medium` calls `mark` internally; `mark --review-number --medium-pass-used --review-pending --review-pass` added | High | L2 |
| S-005 | Files outside the issue's allowed list | `refs/return-contract.md` and its plugin twin | `docs/user-guide/commands.md` (plugin `workflow.md` twin noted) | `refs/return-contract.md`, `docs/user-guide/commands.md`, plugin twins; asks for scope clearance | Medium | L2 |
| S-006 | Size of the change to `remediate.py` | about +55 / -30 | about 45 | 180 to 260 (the tests 250 to 350) | Medium | L1 |

## Content Differences

| # | Topic | Variant A | Variant B | Variant C | Severity | Level |
|---|---|---|---|---|---|---|
| C-001 | How "first review" is known | lineage read from the package contract: first if no `remediation_route` key (`--package`) | derived from four signals: a regeneration in this run, `regenerations >= 1`, a blocker cycle in this run, a used Medium pass; any one means "later" | `review_number == 1` plus history vetoes (`C == 0`, no regeneration flag, `G == 0`, not `U`), persisted in the contract; refuses with `E-REMEDIATE-STATE` when lineage evidence is missing | High | L3 |
| C-002 | Fate of the `regenerations` counter | stays written (audit only); `route` no longer reads it | stays written and carried; coordinator passes it as `--regenerations`; it is the cross-run veto | stays as historical metadata and a veto; no numeric cap | High | L3 |
| C-003 | Where "Medium pass used" lives | contract key, carried by `place` and by `mark`'s link; `route` reads it from `--package` | contract key written by `place`, passed to `route` by the coordinator as `--medium-pass-used` | contract key written by `mark` inside `place`; `route` takes `--medium-pass-used` | Medium | L3 |
| C-004 | Medium-pass brief and id separation | new brief text; reviser rejects a mixed brief ("mixed brief"); coordinator checks fix-map ids equal brief ids | new brief text; reviser rejects a brief naming both grades; coordinator checks fix-map ids | `pass_kind` field in the brief; disjoint id sets; extra, missing or duplicate fix-map ids rejected before `archive` | Medium | L2 |
| C-005 | S2 rewording | one appended exception clause on the second sentence ("except that the `/sc:workflow` plan review repairs Medium findings in one separate Medium pass after no blocking finding is open") | one appended exception clause ("... after the blockers are gone") | S2 rewritten inline with workflow rules ("Outside that workflow exception, Medium and Note findings are not rechecked ..."), plus S3 changed | Medium | L1 |
| C-006 | Medium bullet rewording | middle clause replaced; exception names the final review reporting but not repairing | second sentence gets an exception clause; rest unchanged | whole bullet rewritten; adds "counts toward first-review regeneration" and "The `/sc:implement` severity model is unchanged" | Low | L1 |
| C-007 | `docs/designs/surgical-remediation.md` | one dated note under the table | one dated note after the table | update the active route table, sequence, diagram labels and acceptance statements (25 to 40 lines) | Low | L1 |
| C-008 | `docs/developer-guide/review-severity-rule.md` | table row unchanged; one sentence plus one paragraph added | S2 row's last clause changed; stale line numbers left | table kept as history; paragraph added and the change recipe extended | Low | L1 |
| C-009 | Stop definition trigger (`refs/remediation.md:93`) | "plan gate refuses, or `route` prints `escalate`" | also names a forced `regenerate` after the first review | "any exhausted blocker budget or refused plan gate" | Low | L2 |
| C-010 | Test inventory | 12 rows; scenario driver with 5 sequences; ref/route row-id equality test | 14 rows; scenario test with 6 sequences asserting `regenerate` at most once and `medium` at most once | 12 rows; 5 scenarios; failure injection, idempotent links, pending-gate tests | Medium | L2 |
| C-011 | Plugin twins | byte copies; owner of `plugins/` UNVERIFIED (Q5) | byte copies; `cmp` shows the pairs equal today; owner UNVERIFIED (OQ-4) | six twins refreshed byte for byte; prior equality UNVERIFIED | Low | L2 |
| C-012 | Unreadable Medium ids at a Medium route | not handled | skip the pass, add one `unresolved` line, treat the route as `none` | refuses automatic remediation when evidence is missing (`E-REMEDIATE-STATE`) | Medium | L3 |
| C-013 | `--forced surgical` when blockers are zero | forced rows come after R3; `forced` surgical returns surgical, true even with B = 0 | forced surgical with B = 0 returns surgical, true | forced surgical with B = 0 and M > 0 returns `medium`, true; with M = 0 returns `none`, false | Low | L3 |

## Contradictions

| # | Point of conflict | Variant A | Variant B | Variant C | Impact | Level |
|---|---|---|---|---|---|---|
| X-001 | Does a regeneration consume one of the 2 fix cycles? | yes (needed so there is never a fourth review under pragmatic.md S3); asks the owner (Q1) | no; longest chain is 4 reviews, then `escalate`; counting it "would cut one surgical cycle nobody asked for" | yes ("a first-review regeneration consumes one replacement cycle") | High | L3 |
| X-002 | Does the one final review recheck the repaired Medium ids? | no: scope is the changed hunks; old Medium ids are not re-graded, so "Medium and Note findings are not rechecked in later rounds" stays true | no: repaired ids "listed as context only, never rechecked" | yes: "Check prior Medium repairs" and the brief carries "prior Medium ids" | Medium | L3 |
| X-003 | Output when a forced `regenerate` reaches a later review | `surgical`, forced false (dropped); with an owner order `regenerate`, true | `escalate`, forced true, even with an owner order | "automatic; false" (not legal, so the automatic row decides); owner order cannot defeat the prohibition | Medium | L3 |
| X-004 | Does the new O8 text keep the pinned prefix `- 2026-12-03 (O8):`? | yes (date, id and key phrase kept; cites `tests/skills/test_worker_contract.py:4632-4642`) | yes | no: "2026-12-03 (O8), revised by the owner's 2026-12-12 decision: ..." changes the prefix the order check requires | High | L3 |
| X-005 | May S3 (the cap bullet) be edited? | no; counting the regeneration as a cycle satisfies S3 | no | yes: S3 gains "never run a fourth blocker-process review ... Only `/sc:workflow` plan review adds one separate Medium-only pass ... outside that cap" and is copied into 11 files | High | L2 |
| X-006 | Must `mark` and `gate` change? | `mark` link carries `medium_pass`; `gate` unchanged | `mark` and `gate` unchanged (the placed package has no digest, so `gate` refuses it until the final `mark --review-digest`) | `mark` gains four flags and a PASS verdict; `gate` refuses `review_pending` | High | L2 |
| X-007 | A `--revise` run on an already repaired package | never regenerates (lineage), even with 20 blockers (K2) | counts as a first review and may regenerate when the contract has no `regenerations` key (OQ-3) | reconstructs from predecessor contracts, or refuses with `E-REMEDIATE-STATE` | Medium | L3 |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | A | `first_review` is required and keyword-only, so an old positional call fails loudly instead of getting first-review behaviour; lineage is read from the package, so resume cannot reopen a regeneration | High |
| U-002 | A | `LINEAGE_KEYS = ("regenerations", "medium_pass")` carry loop and `_read_lineage`, so a future lineage key is added in one place; `refs/return-contract.md` documents the new key | Medium |
| U-003 | A | Final-review header override (`review: final`) and a named risk K4 about the RE-REVIEW prompt's "no other header variant" rule | Low |
| U-004 | A | Truth table of 22 rows including inconsistent-state refusal (`first_review` with cycles > 0) and the old `regenerations: 3` package | Medium |
| U-005 | B | Append-only signature: every existing positional and keyword call keeps working; each missing signal fails toward `surgical`, never toward `regenerate` | High |
| U-006 | B | No change to `mark` or `gate`: an unreviewed placed package has no digest, so `gate` already refuses it until the final review's `mark --review-digest` | High |
| U-007 | B | Catches an enrichment error (the SubagentStart hook injects the helper style file) and reports H >= 6 with zero blockers and the at-cap rollback as open owner questions | Medium |
| U-008 | C | `review_pending` and a PASS verdict path so an interrupted placement cannot publish and a stale FAIL can be cleared | Medium |
| U-009 | C | Refuses automatic remediation when lineage evidence is missing instead of guessing a fresh budget | Medium |
| U-010 | C | Failure-injection, idempotence and crash-recovery tests; states that text pins prove wording, not obedience | Medium |

## Shared Assumptions

| # | Assumption | Source agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | The coordinator (a model following prose) passes the flags and state the script cannot verify (`--cycles`, `--fix-cycles`, `--regenerated-already`, `--package`) and reads the printed route faithfully | all three route from printed output plus coordinator-held counters | UNSTATED | yes |
| A-002 | Medium finding ids can be read reliably from the reflect findings block on both the reflect and the panel path, so the Medium brief can name them | all three build a Medium `{{IDS}}` set; only B flags the miss | UNSTATED | yes |
| A-003 | The re-review and the single final review return `finding_counts` with a Medium count, even when scoped to changed hunks | all three route the final review from its counts | UNSTATED | yes |
| A-004 | No other test or protocol text pins the old rule beyond those found (`test_review_severity_rule.py`, `test_implement_severity_static.py`, `test_review_severity_mapping.py`, the sweep fixture, `test_workflow_remediation.py`, `test_worker_contract.py`) | all three claim the severity tests need no edits; none ran them | UNSTATED | yes |
| A-005 | One `mark` call at the end of the run still records the right `fix_cycles` and digest when a Medium pass and a final review sit between the last blocker cycle and the end | A and B keep one final `mark`; C replaces it with one `mark` per review | UNSTATED | yes |
| A-006 | "First review" in the owner's decision means the first review of a package lineage, not of a run | A, B and C each pick a reading without citing the owner | UNSTATED | yes |
| - | Plugin twins are refreshed by byte copy and no `make` target does it | stated by all three as UNVERIFIED | STATED | no |
| - | The `/sc:implement` pin holds if S2 keeps the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL." | stated in all three | STATED | no |

## Summary

- Total structural differences: 6
- Total content differences: 13
- Total contradictions: 7
- Total unique contributions: 10
- Total shared assumptions surfaced: 8 (UNSTATED: 6, STATED: 2, CONTRADICTED: 0); 6 promoted
- Highest-severity items: S-001, S-002, S-004, C-001, C-002, X-001, X-004, X-005, X-006
- Similarity check: differences are well above 10% of comparable items, so the debate runs.
