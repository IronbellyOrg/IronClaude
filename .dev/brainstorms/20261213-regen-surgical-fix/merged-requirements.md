---
topic: "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration"
source: seed-brief.md
adversarial_status: pass
convergence_score: 1.0
base_variant: A (architect persona; blind label)
merged_from: adversarial/merged-output.md
created: 2026-12-13
---

<!-- Provenance: base A (blind/variant-A.md); merge date 2026-12-13; executor: merge-executor; plan refactor-plan.md, 22 planned changes; contributions from B, C, the Round 2.5 probe and the Round 3 resolutions are tagged per section and block below -->

# Design spec for issue 1319: regeneration only after the first review; one Medium-only pass and one final review

<!-- Source: Base (original, modified) - citation statement kept; abbreviations SKILL and RC added for the merged sections -->
Every `file:line` below was read from the working tree for this merge or re-verified in the debate; anything not read is marked UNVERIFIED. Paths are relative to the repository root. `REM` = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; `REF` = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; `SKILL` = `src/superclaude/skills/sc-workflow-protocol/SKILL.md`; `RC` = `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`.

<!-- Source: Base (original, modified) - principle widened per Changes #2 and #9: the chain on disk also yields the cycle count and the Medium ids -->
Design principle: **the package chain on disk is the routing state.** `route` reads whether a review is the first, whether the Medium pass was used, and how many blocker fix cycles the current loop has used, from the package under review and its archived ancestors (keys that `place` and `mark` already write). The read-only `medium-ids` helper takes the Medium findings of the current loop from the review reports on disk. A resumed run, a `--revise` run or a forgetful coordinator therefore cannot reopen a regeneration, repeat the Medium pass or lose Medium findings. The coordinator still passes `--fix-cycles`, but only as a cross-check against the chain.

## Requirements traceability

<!-- Source: Base (original, modified) - front section added per the merge brief; maps REQ-1319001 to REQ-1319010 of .dev/issues/1319/issue-summary.md to the sections and tests below -->
| Requirement | Delivered by (section) | Proved by (section 7 test) |
|---|---|---|
| REQ-1319001 a failed second review after a regeneration is surgical | 1.1 rows R2, R9; 1.2 rows 10, 17; 3 step 3 | `test_route_issue_cases` (B 7 after a regeneration gives `surgical`); `test_route_rows` rows 10, 17 |
| REQ-1319002 current routing, the more-than-six rule and the cap reconciled | 1.1 (`REGEN_CAP` removed, R5 first review only); 6 (REF rows, clamp sentence) | `test_route_rows` rows 7-9, 22; updated `test_route_more_than_six_blockers_are_bounded` and `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` |
| REQ-1319003 B 0 and M 1+ routes to the Medium pass | 1.1 R7; 1.5 `medium-ids`; 3 step 6 | `test_route_issue_cases` (B 0 M 3 gives `medium`); `test_medium_ids_*` |
| REQ-1319004 the pass runs only after the blocker process ended with a clean re-review | R1 and R7 need B 0; 1.5 loop-wide Medium set; 3 steps 4-6 | `test_route_scenarios`; `test_medium_ids_*` (B 2/M 5 then B 0/M 0 gives 5 ids) |
| REQ-1319005 exactly one final review | 3 step 7 (retry rule); 4.3 final-review brief | `test_route_scenarios` (U on gives `none`); `test_remediation_ref_final_review_retry_then_partial` |
| REQ-1319006 the blocker process is unchanged | 3 steps 4-5; `place --route surgical` is the default and writes today's bytes; `gate` unchanged (2.3) | `test_place_*` (surgical output byte-equal); `tests/skills/test_plan_gate.py` not edited |
| REQ-1319007 B 0 and M 0 still route to `none` | 1.1 R7 | `test_route_rows` rows 1, 12; `test_route_issue_cases` |
| REQ-1319008 regeneration only after the first review, then surgical whatever the counts | 1.1 R2, R5, R7, R8 (all gated on `first_review`); 1.3; 1.4 | `test_route_rows` rows 3, 6, 7, 10, 17; scenario invariant "`regenerate` only at step 1 of a loop" |
| REQ-1319009 `pragmatic.md:319,323` wording | 5.1, 5.2 | `test_workflow_wording_states_the_medium_pass`; the three severity test files pass unedited |
| REQ-1319010 other copies changed or left with a reason | 5.3, 6 | `test_c_s1_s3_copied_verbatim` (unedited) over the 11 copies |

## 1. Route model

### 1.1 Signature (Python) and CLI

<!-- Source: Base (original, modified) - rows replaced per Change #3; names per Change #1; route sets per Change #4 -->
```python
FORCED_ROUTES = ("none", "surgical", "regenerate")   # argparse choices of --forced and its validation
ROUTES = FORCED_ROUTES + ("medium",)                 # every route a package can take
PRINTED_ROUTES = ROUTES + ("escalate",)              # every value route can print
MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP

def route(blocking, label_high, medium, *, first_review, fix_cycles=0,
          medium_pass_used=False, forced=None, owner_order=False):
    """Return (route, forced). Rows R1-R9, first match wins; REF section 1 holds the same table."""
    # validation: counts and fix_cycles non-negative ints (bool refused); first_review,
    # medium_pass_used, owner_order bools; fix_cycles <= MAX_FIX_CYCLES; forced in FORCED_ROUTES
    # or None; first_review with fix_cycles > 0 or medium_pass_used -> ValueError
    if blocking and fix_cycles >= MAX_FIX_CYCLES: return "escalate", False          # R1
    if forced == "regenerate" and not first_review: forced = None                   # R2
    if forced is not None and owner_order and not (forced == "surgical" and blocking == 0):
        return forced, True                                                         # R3
    if forced == "surgical" and blocking == 0:                                      # R4
        return ("medium" if medium >= 1 and not medium_pass_used else "none"), False
    if first_review and blocking > 6: return "regenerate", False                    # R5
    if forced is not None: return forced, True                                      # R6
    if blocking == 0:                                                               # R7
        if medium == 0: return "none", False
        if first_review and medium >= 10: return "regenerate", False
        return ("none" if medium_pass_used else "medium"), False
    if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10):
        return "regenerate", False                                                  # R8
    return "surgical", False                                                        # R9
```

<!-- Source: Variant C, Section C-013 and X-003 - merged per Change #3 (row texts given by the plan) -->
Rows in words (the REF section 1 table uses these ids): **R1** blockers open and `fix_cycles >= 2` give `escalate`, forced false, ahead of every other row, including an owner order. **R2** a forced `regenerate` when the review is not the first is dropped (forced becomes none and is printed false), even under an owner order. **R3** a forced route with an owner order wins and is printed true, except as R4 maps. **R4** a forced `surgical` with zero blockers maps to `medium` (when M >= 1 and the pass is unused) or `none`, printed false. **R5** first review and more than six blockers: `regenerate`, false (an owner order with a forced route already returned at R3). **R6** other forced values return `(forced, True)`. **R7** B == 0: M == 0 gives `none`; first review and M >= 10 gives `regenerate`; M >= 1 and the pass unused gives `medium`; the pass used gives `none`. **R8** first review and (B >= 4 or H >= 6 or M >= 10) gives `regenerate`. **R9** otherwise `surgical`. Whenever a row changes a forced route, the printed `forced` is false (the existing clamp rule, `REF:31`).

<!-- Source: Base (original, modified) - keyword rule kept; old parameters named by line only -->
`first_review` is keyword-only and required: every old positional call (`REM:126-134`) fails loudly instead of silently getting first-review behaviour. The two old parameters of `route` (`REM:75`, `:77`) and `REGEN_CAP` (`REM:66-68`) are deleted. `_cmd_route` (`REM:125-136`) is the only production caller.

CLI (replaces the route parser at `REM:1318-1334`; `--forced` takes `choices=FORCED_ROUTES`, so `medium` is never a forced value):

```text
REM route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate]
REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]
```

<!-- Source: Base (original, modified) - per Changes #1, #2, #5, #6 -->
- `--package <dir>` (required): the package under review. `_cmd_route` validates it (1.4), then reads its `return-contract.yaml` with the strict reader (2.2): `first_review` = the contract has no `remediation_route` key (also true when the contract does not exist yet, the normal state before Wave 5, `SKILL:109`); `medium_pass_used` = the contract has `medium_pass: used`. `route` still writes nothing.
- `--fix-cycles <n>` (required, 0 to 2): the blocker fix cycles this loop already used. A surgical blocker pass and a regeneration each count one; the Medium pass counts none. It must equal the count derived from the chain (1.3).
- `--forced`, `--owner-order`: the same flags and choices as today; what they do is now set by rows R1-R6 (an owner order no longer wins over R1 or R2, against today's docstring at `REM:85-86`). The two old route flags (`REM:1322`, `:1324-1329`) are removed.
- Printed: `{"route": <one of PRINTED_ROUTES>, "forced": <bool>}`, the same JSON shape as today (`REM:135`).
- Errors (exit 1, code on stderr): `E-REMEDIATE-SOURCE` and `E-REMEDIATE-CONTRACT` (1.4, 2.2), `E-REMEDIATE-ARGS` (the flag differs from the chain count), `E-REMEDIATE-STATE` (the chain cannot be counted, 1.3). Argparse errors (missing `--package` or `--fix-cycles`, `--forced medium`) exit 2.

### 1.2 Truth table

<!-- Source: Base (original, modified) - redrawn from rows R1-R9 per Change #3; A's old row 18 dropped; row 4 (probe INV-005), row 17 (with or without owner order, Variant C, Section X-003) and row 18 (Variant C, Section C-013) added -->
F = first review (no `remediation_route` on the package), C = `--fix-cycles` (= chain count), U = `medium_pass_used`. "any" = not consulted. For B == 0, M is the `medium` printed by `medium-ids` (1.5).

| # | Situation | F | C | U | B | H | M | forced / owner | Printed | Row |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | first review, clean | y | 0 | n | 0 | any | 0 | - | `none`, false | R7 |
| 2 | first review, few Medium | y | 0 | n | 0 | 20 | 3 | - | `medium`, false | R7 |
| 3 | first review, 0 blockers, 10+ Medium | y | 0 | n | 0 | any | 10 | - | `regenerate`, false | R7 |
| 4 | first review, 0 blockers, H 6+, no Medium | y | 0 | n | 0 | 6 | 0 | - | `none`, false | R7 (OQ-1) |
| 5 | first review, small | y | 0 | n | 3 | 5 | 9 | - | `surgical`, false | R9 |
| 6 | first review, B 4-6 or H 6+ or M 10+ | y | 0 | n | 4 / 1 / 1 | 0 / 6 / 0 | 0 / 0 / 10 | - | `regenerate`, false | R8 |
| 7 | first review, more than six | y | 0 | n | 7 | any | any | - | `regenerate`, false | R5 |
| 8 | more than six, forced, no owner order | y | 0 | n | 7 | any | any | surgical | `regenerate`, false | R5 |
| 9 | more than six, owner order | y | 0 | n | 7 | any | any | surgical + owner | `surgical`, true | R3 |
| 10 | later review, after a surgical cycle or a regeneration | n | 1 | n | 7 | 9 | 12 | - | `surgical`, false | R9 |
| 11 | later review, 0 blockers, any Medium | n | 1 | n | 0 | any | 10 | - | `medium`, false | R7 |
| 12 | later review, clean | n | 1 | n | 0 | any | 0 | - | `none`, false | R7 |
| 13 | Medium pass already used | n | 0-2 | y | 0 | any | 4 | - | `none`, false | R7 |
| 14 | final review finds a blocker, cycles left | n | 1 | y | 2 | any | any | - | `surgical`, false | R9 |
| 15 | blockers at the cap (any review) | n | 2 | any | 1+ | any | any | any, even owner | `escalate`, false | R1 |
| 16 | 0 blockers at the cap, Medium | n | 2 | n | 0 | any | 5 | - | `medium`, false | R7 |
| 17 | forced regenerate at a later review, with or without an owner order | n | 1 | n | 3 | any | any | regenerate (+ owner) | `surgical`, false | R2 then R9 |
| 18 | forced surgical with 0 blockers (`--remediate surgical`) | any | 0-1 | n / y | 0 | any | 3 / 0 | surgical (+ owner) | `medium`, false when M >= 1 and U = n; otherwise `none`, false | R4 |
| 19 | forced none (`--remediate none`) | any | 0-1 | any | 0-6 (any when F = n) | any | any | none | `none`, true | R6 |
| 20 | forced surgical, later review | n | 1 | n | 5 | any | any | surgical | `surgical`, true | R6 |
| 21 | invalid input: F with C 1 or with U; C 3; `forced="medium"` | | | | | | | | `ValueError` / exit 1; `--forced medium` exit 2 | validation |
| 22 | old finished package (`reviewed_plan_sha256` present), `regenerations: 3`, `remediation_route: regenerate` | n | 0 | n | 9 | any | any | - | `surgical`, false | R9 |

<!-- Source: Base (original, modified) - decisions kept; owner-order decision rewritten per Change #3 (A's old row conceded in round-2-A.md item 2); regeneration-as-cycle per Change #13 -->
Decisions in the table, each with the rejected alternative:

- **`REGEN_CAP` is removed** (`REM:66-68`). A regeneration needs F, and every regenerated package carries `remediation_route: regenerate` (`REM:650-652`), so a chain regenerates at most once; a counter cap of 3 can never be reached. Rejected: keep it as a guard; it would be dead code with a pinned constant that misleads (`tests/skills/test_workflow_remediation.py:116-117`).
- **The `regenerations` key stays, audit only.** `mark` keeps writing it (`REM:653-665`) and `place` keeps carrying it (`REM:734-736`, `:762`), so existing contracts and the `mark`/`place` counter tests stay valid; `route` no longer reads it. Rejected: delete the writers; it churns passing tests for no behaviour.
- **The cap is in `route` (R1).** Today it lives only in prose (`REF:57`). R1 runs before every forced row, including an owner order, because S3 forbids a fourth review of the blocker process (`src/superclaude/output-styles/pragmatic.md:320`). Rejected: let an owner order buy a fourth blocker review; an owner who wants more repair re-runs with `--revise`, which starts a new loop at C = 0 (1.3).
- **A regeneration counts as one fix cycle.** Otherwise review 1, regenerate, review 2, two surgical cycles, review 4 breaks "never a fourth review" (`pragmatic.md:320`). All three variants agree. Rejected: reset C after a regeneration.
- **A forced `regenerate` after the first review is dropped, even under an owner order** (R2, row 17). The owner's rule is regeneration only after the first review. An owner order can still force `surgical` or `none` ahead of the more-than-six clamp (R3) and can never pass the cap (R1).
- **A forced `surgical` with zero blockers maps to `medium` or `none`** (R4, row 18): zero blockers cannot make an empty blocker brief.

### 1.3 Derived state: the fix-cycle count

<!-- Source: Variant A, Section round-3-A INV-003; Variant C, Section round-3-C INV-003 (missing-ancestor refusal) - merged per Change #2; Variant B dissent kept -->
`_cmd_route` counts the cycles of the current loop from the chain on disk. Starting at the package under review and following `supersedes` (each ancestor looked up in the sibling `archive/`, then `to-do/`, the lookup `mark` already uses, `REM:656-664`), it adds 1 for each package whose `remediation_route` is `surgical` or `regenerate` and 0 for `medium`. The walk stops at the **loop start**: the first package with no `remediation_route`, or one that carries `reviewed_plan_sha256` (a finished earlier loop; that package adds nothing). Rules:

- `--fix-cycles` must equal the count; otherwise `E-REMEDIATE-ARGS`. The coordinator still adds 1 after each surgical blocker pass or regeneration, and the chain count agrees.
- A missing ancestor, a cycle in the chain, or an inconsistent boundary (for example a count above 2) refuses `E-REMEDIATE-STATE`; it never defaults to zero.
- A new `--revise` of a finished package starts at 0, because its digest ends the walk. A resumed run is not a new loop: it passes the count it had, and the chain checks it.
- No new key and no new writer: the links are the `remediation_route` and `supersedes` lines that `place` and the link `mark` already write.
- Dissent kept visible: B would drop `--fix-cycles` and derive the count only; the plan keeps the flag as a cross-check.

### 1.4 Package validation

<!-- Source: Variant A, Section round-3-A INV-002; Variant B, Section round-3-B INV-002 (slug correction); Variant C, Section round-3-C INV-002 - merged per Change #6 -->
Before reading any state, `_cmd_route` and `medium-ids` refuse `E-REMEDIATE-SOURCE` unless all of these hold:

- `--package` is a real directory, not a symlink, whose name matches `ID_RE` (`REM:38`);
- its parent is the checkout's `.dev/tasks/to-do` (the checkout is the parent of `.dev`; checked with the existing `_tasks` root check and `_check_tree`, `REM:150-168`; no `--root` flag);
- it holds `<name>.md` as a regular file, not a symlink (a fresh package has its plan from Wave 3 before Wave 4 routes it, so no contract is required);
- when the contract has a `slug` key, it equals `<name>` (`place` writes a contract with no `slug`, `REM:758-763`).

Also: a package under `archive/` or whose contract has `superseded_by` refuses `E-REMEDIATE-SOURCE`; a contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` (an `archive` that was never linked) refuses `E-REMEDIATE-CONTRACT`. `route` keeps refusing `first_review` together with `fix_cycles > 0`. Residual risk, stated openly: a well-formed path to a different live package passes; it needs the same trust in the caller as `mark --package` has today (K13).

### 1.5 The `medium-ids` helper

<!-- Source: Variant A, Section round-3-A INV-001; Variant B, Section round-3-B INV-001 (stale list); Variant C, Section round-3-C INV-001 - merged per Changes #9 and #10 -->
Why: a re-review grades only the changed hunks plus the prior blockers (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`) and later counts come from the re-reviewer card (`REF:36`), so Medium findings of an earlier review on untouched text drop out of a later count. `REM medium-ids --package <dir> --review <REPORT.md> [--review ...]` is read-only and prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`.

- **Sources:** every `--review` report (the latest card; the given report under `--revise`), plus `artifacts/prior-findings.md` of the package and of each archived ancestor reached through `supersedes` (`place` saves the repaired report there, `REM:748`). The walk stops at the first package with no `remediation_route`, at one carrying `reviewed_plan_sha256`, or at a `regenerate` link (the regenerate source already lists those findings as text the new plan must not repeat, `REF:80`).
- **A Medium row** is a findings-block line graded `Medium:` or, on the panel path, MAJOR with `blocking` false (format at `document_review_loop_prompts.md:57-67`). Ids are printed `R<k>:<id>` (k = report order), so equal ids of two reports cannot collide.
- **De-duplication:** a repeated source row (the same report read twice) counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. Different claims on one anchor with different categories stay separate.
- **Counting:** each report's stated Medium count is reconciled with its parsed unique rows; a gap adds to `unreadable`. A report whose findings block is missing, or a placed ancestor without `prior-findings.md`, is `incomplete` and adds at least 1 to `unreadable`, never 0; an empty block is zero. `n` = unique readable ids + `unreadable`, so an unreadable inventory is visible and never reads as M = 0.
- **`stale`:** the ids whose `anchor` text is no longer in the live `<id>.md`. They stay in `ids` and in the brief (4.2).
- **Use:** whenever B == 0, `route --medium` takes `n`; at a first review with B > 0 the thresholds use the review card's own count.

## 2. State

### 2.1 Facts and their sources

<!-- Source: Base (original, modified) - rows updated per Changes #2, #7, #8, #9 -->
| Fact | Source of truth | Writer | Read by |
|---|---|---|---|
| Is this the first review? | `remediation_route` absent from the contract of the package under review | `place --route surgical|medium`; link `mark --route regenerate` | `route --package` |
| Was a regeneration run? | `remediation_route: regenerate` on the package, or any later package (F is then false) | as above | `route --package` |
| Was the Medium pass used? | new additive key `medium_pass: used` | `place --route medium` sets it; `place --route surgical` carries it | `route --package` |
| Blocker cycles used in this loop | derived from the chain (1.3); `--fix-cycles` cross-checks it | the links above; the coordinator adds 1 per surgical pass or regeneration | `route` R1; final `mark --fix-cycles <n>` |
| Medium findings of this loop | review reports on disk (1.5) | `place` (`prior-findings.md`); the reviewers | `medium-ids` |
| Final verdict | `review_verdict`, `open_blockers`, `fix_cycles`, `reviewed_plan_sha256` | `mark` only (unchanged, `REF:88`) | `gate`, `/sc:implement` |

### 2.2 Flags, keys and the strict reader

<!-- Source: Variant B, Section S-004 (place --route) - merged per Change #7; Change #8 drops A's mark carry; Change #5 strict reader (probe INV-004) -->
- `route`: `--package` and `--fix-cycles` (new, required); the two old route flags removed. New read-only subcommand `medium-ids` (1.5).
- `place`: `--route surgical|medium` (new, default `surgical`). It writes `remediation_route: <route>` (today a literal at `REM:761`) and, when the route is `medium` or the archived contract already carries it, `medium_pass: used`, in the one contract write that also writes `supersedes` (`REM:758-763`). `regenerations` and `medium_pass` are carried from the archived contract through one `LINEAGE_KEYS = ("regenerations", "medium_pass")` loop, read with the strict reader before anything is written (as `carried` is today, `REM:734-736`). The revision log gains a `- route: <surgical|medium>` line. `--route surgical` writes exactly what `place` writes today.
- `mark`: unchanged. A Medium pass needs B == 0, and a first review with B == 0 and M >= 10 regenerates, so a regenerated package can never inherit `medium_pass`. `mark` stays the one writer of verdict keys.
- Strict reader: `_read_regenerations` (`REM:587-608`) is generalised into one reader taking a key and a fixed value set: the key appears at most once; `medium_pass` only `used`; `remediation_route` only `surgical`, `regenerate` or `medium`; an empty, `true`, `null` or duplicated line refuses `E-REMEDIATE-CONTRACT`. `regenerations` keeps its integer check.
- `RC:20` becomes `remediation_route: surgical | regenerate | medium` (written by `place` for `surgical` and `medium`, by `mark` for `regenerate`); a new line documents `medium_pass: used` (written by `place --route medium`, carried by `place`); `RC:24` says "fix cycles run (0 to 2); a regeneration counts as one, the Medium pass none"; the `regenerations` comment at `RC:27` ends "audit only; `route` does not read it"; `RC:33` "nine remediation fields" becomes ten; the keep-list at `RC:47` gains `medium_pass`. The Wave 5 keep-list (`SKILL:109`, seven keys today) gains `medium_pass`.

### 2.3 Packages written before this change, and `gate`

<!-- Source: Base (original, modified) - gate text replaced per Change #11 (probe INV-017 to INV-019; withdrawn by A, B and C in Round 3) -->
A contract without `medium_pass` reads as unused; a contract without `remediation_route` reads as a first review; a finished package with `regenerations: 3` and `remediation_route: regenerate` routes surgically (row 22). No other skill reads the workflow `remediation_route`: the reflect and troubleshoot fields of that name are separate contracts with the value `plan` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:382`, `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:81`).

**`gate` does not change in this issue.** It reads only `review_verdict`, `open_blockers` and `reviewed_plan_sha256` (`REM:1019-1022`). A placed package with neither a verdict nor a digest is classed `unreviewed` (`REM:1073-1078`) and `gate` prints `ok`, listing it under `unreviewed` (`REM:1236-1243`). Case A22 (`tests/skills/test_plan_gate.py:220-229,250-258`) pins that pass, and REQ-1319006 keeps the blocker process unchanged. The gap predates this issue, so it goes to a follow-up issue (OQ-5).

Rejected: (a) a per-run `--review-number` from the coordinator; it is lost on resume and trusts the coordinator's memory, the failure the issue describes. (b) a stored cycle counter in the contract; the chain already holds the links, and a new key would need a new writer (round-3-A.md).

## 3. Wave 4R sequencing

<!-- Source: Base (original, modified) - per Changes #9, #10, #12, #13, #14 -->
C starts at 0 for a new loop. Every `route` call is `REM route --blocking <B> --label-high <H> --medium <M> --package <pkg> --fix-cycles <C>`; when B == 0, M is the `medium` of `REM medium-ids --package <pkg> --review <this review's report>` (step 6 uses the same output).

1. **First review** (Wave 4, or the given report under `--revise`). Route it.
2. **`none`**: go to step 9.
3. **`regenerate`** (first review only): REF section 5 as today; then the link `mark` (`REF:83`); C += 1 (the chain count agrees); Wave 4 reviews the new package; route it. Its contract now has `remediation_route: regenerate`, so it can only print `none`, `medium`, `surgical` or `escalate`.
4. **`surgical`** (blocker pass): `reserve`, `prepare`, reviser with the blocking brief (`pass_kind: blocking`, blocking ids only, 4.2), fix-map check (4.2), Wave 3 gate on the copy, `archive`, `place --route surgical`, C += 1, re-review (REF section 4; header `review: N of 3` with N = C + 1, from the chain count, never from the prior header), route the re-review with `--package <placed>`. Repeat while the route is `surgical`.
5. **`escalate`**: blockers open at C = 2. Final `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest` (link flags only as in step 9); a session with a user reports; a worker applies the stop definition (step 10).
6. **`medium`** (only reachable with B == 0 and the pass unused, so the blocker process has finished and its last review showed no blocker). Take `ids`, `stale` and `unreadable` from the `medium-ids` output of this review:
   - No id readable (`ids` empty): skip the pass, add one `unresolved` line naming the report, leave `medium_pass` unset, go to step 9.
   - Otherwise: one `unresolved` line per unreadable id; then `reserve`, `prepare`, reviser with the Medium brief (`pass_kind: medium`, the readable ids, 4.2), fix-map check, Wave 3 gate on the copy, `archive`, `place --route medium`. C is not changed; `fix_cycles` is not touched.
   - A `stale` id stays in the brief; the reviser answers it `rejected` with a reason starting `declined <id>: anchor text no longer in the copy`.
   - The reviser applied no id (every line `rejected`): run `release` (no placement, no final review), leave `medium_pass` unset, list the declined ids in the run report, go to step 9.
   - On a gate failure or a failed `place`: the same `release` / `restore` undo as the surgical route (`REF:53`).
7. **Final review** (exactly one): `reflect-reviewer`, read-only, with the final-review brief (4.3). If it returns `incomplete`, retry once with identical inputs; only a complete report uses up the final review. A second `incomplete`, or an ambiguous interruption, stops the run `partial` with one `unresolved` line, no digest, no handoff, and the `medium_pass` marker kept: never mark FAIL with invented blocker ids, and never start a second Medium repair. A complete report is routed with `--package <placed>`: its contract has `medium_pass: used`, so the route is `none` (R7), `surgical` (R9, a new blocker with cycles left) or `escalate` (R1).
8. **A blocker in the final review**: step 4 with the remaining budget (2 - C cycles). Its re-review can never print `medium` again (U carries forward), so the loop ends at `none` or `escalate`. Medium findings of the final review, and of any later review, are listed as follow-up candidates and are not repaired.
9. **Mark once**: `mark --package <final pkg> --fix-cycles C --review-digest` (on route `none` at the first review: `mark --package <pkg> --review-digest`, `REF:90`). The link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated only when the final package is the regenerated package itself; on a later placed package they would overwrite its `remediation_route` and `supersedes` (`REF:83,88,90,91`; overwrite at `REM:644-652`). `gate` then compares `reviewed_plan_sha256` with the plan the last review saw.
10. **Unattended / worker stop**: the stop definition (`REF:93`) triggers on "the plan gate refuses, or `route` prints `escalate`", and REF keeps the phrase "a worker with no user applies the stop definition" exactly twice (`tests/skills/test_workflow_remediation.py:1152`). A worker never asks about Medium findings; it records them (`pragmatic.md:323`, "only records the list").

Use of each subcommand in the Medium pass: `reserve`, `prepare`, `archive`, `release`, `restore` unchanged; `medium-ids` new and read-only; `place --route medium`; `mark` not called until step 9; `gate` unchanged.

## 4. Reviser design

### 4.1 The agent

<!-- Source: Variant C, Section C-004 (pass_kind, exact fix-map ids) - merged per Change #15 into Base text -->
One agent, two briefs, same allowlist `Read, Edit, Grep, Glob` (frontmatter `src/superclaude/agents/workflow-reviser.md:5` untouched). Each brief names `pass_kind: blocking|medium`. Rejected: a second agent; it doubles the pinned allowlist, the byte-pinned plugin twin and the statement that only two Wave 4R sub-agents exist (`SKILL:117`).

`src/superclaude/agents/workflow-reviser.md` changes:

- `:3` description: "Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the finding ids its brief names (the blocking findings of a `pass_kind: blocking` brief, or the Medium findings of the one `pass_kind: medium` brief) on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands."
- `:15` Triggers: "Never auto-activates; always invoked with a brief that names `pass_kind` (`blocking` or `medium`), the copy path, the review report and the finding ids."
- `:19` Role: "Repair the findings whose ids the brief names, on the copy path given in the brief and nowhere else. A `pass_kind: blocking` brief names blocking ids only; a `pass_kind: medium` brief names Medium ids only and is given only when no blocking finding is open."
- `:30` Method 2: "Prefer deleting or narrowing text. Cite the finding id on every addition. Leave every finding the brief does not name alone: Note findings always, Medium findings in a blocking pass. If the brief names ids of both grades, edit nothing and reject every id with the reason `mixed brief`."
- `:35` Output: "one line per id in the brief" replaces "one line per blocking id".

Plugin mirror: byte-copy the agent to `plugins/superclaude/agents/workflow-reviser.md`, pinned by `tests/agents/test_workflow_reviser_readonly.py:52-55`. `make sync-dev` writes only the project dev copy, and no Makefile target writes `plugins/` (grep of `Makefile`, this merge), so twins are refreshed by byte copy from `src/` (Q2). The four existing tests of that file pass unchanged; one is added (section 7).

### 4.2 Briefs and the fix-map check (REF section 3)

<!-- Source: Base (original, modified) - Medium brief word for word per Change #15; pass_kind lines per Change #15; stale sentence per Change #9 -->
- `:66` gains a pass split. Blocking pass: the brief starts with the line `pass_kind: blocking`, then the REVISE prompt as today; `{{IDS}}` is the blocking finding ids only (unchanged text). Medium pass: the REVISE prompt is not used, because it says to leave Medium findings alone (`document_review_loop_prompts.md:54`); the brief starts with the line `pass_kind: medium`, then: 'Medium pass. Repair only the Medium findings {{IDS}} in the candidate {{CANDIDATE}}; no blocking finding is open. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the bytes added and deleted per finding id. End your output with the fixmap-v1 block, one line per listed id, applied or rejected with one sentence of reason (a rejected reason starts with declined <id>). Leave Note findings and every unlisted finding alone. Return the candidate once and do not award yourself a PASS.' When `medium-ids` printed `stale` ids, the coordinator appends: 'The anchor text of {{STALE}} is no longer in the copy: answer each of them rejected with a reason that starts declined <id>: anchor text no longer in the copy.'
- `:67` Output: "one line per id in the brief".
- New check after the reviser returns, beside the digest check of `:63` and before `archive`: the `fixmap-v1` ids equal the brief's ids, with no extra, missing or duplicate id; otherwise `release` and escalate. The Medium brief is written only when the route is `medium` (B == 0), and the fix map is checked against the brief: that keeps blocking and Medium ids apart mechanically.

### 4.3 The final-review brief (REF section 4)

<!-- Source: Base (original, modified) - per Change #14 (Variants B and C, Section X-002; probe INV-008); the shared prompt file stays unedited -->
Local to REF section 4; `document_review_loop_prompts.md` stays unedited. Candidate = the placed package's plan; baseline = the archived pre-pass plan; the coordinator supplies `diff -w` as today (`REF:73`). Surface = the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as "context only; do not mark them resolved or open". Every finding is graded by the review severity rule. The report's first line is `review: final, outside the 3-review cap` (this overrides the RE-REVIEW header rule, `document_review_loop_prompts.md:45`, for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header. Remaining or rejected Medium ids are reported, never re-graded, so "Medium and Note findings are not rechecked in later rounds" (`pragmatic.md:319`) stays true; a botched Medium fix shows up as a new finding on a changed hunk.

### 4.4 Runtime note

<!-- Source: Base (original, modified) - corrected per Change #22 (b), (c); src/superclaude/hooks/scripts/pragmatic-subagent.js:7 re-read in this merge -->
The SubagentStart hook injects `~/.claude/output-styles/pragmatic-helper.md` (`src/superclaude/hooks/scripts/pragmatic-subagent.js:7`), which carries neither S2 nor the Medium bullet (`docs/developer-guide/review-severity-rule.md:57`). So the reviser does not read S2 at run time through that hook; the pass boundary rests on the agent text, the brief and the fix-map check above.

## 5. Shared wording

<!-- Source: Base (original, modified) - pin list re-verified in this merge; S3 note added per Change #16 -->
Constraint: canonical S2 must keep its opening (`- Minor findings never fail a review:`), "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`, unchanged), and be copied verbatim into the eleven files of `S1_S3_FILES` (`tests/skills/test_review_severity_rule.py:181-204`). The Medium bullet must keep its opening, "is Medium", "never fails a review", "never appears in a reviser brief", the ask-once sentence, "no issue is created without the user's answer" and "only records the list" (`tests/skills/test_review_severity_mapping.py:123-133`). So the approach is an **appended, named exception clause**, not a rewrite. S3 (`pragmatic.md:320`) and S4 stay untouched, so `test_p1` (`test_implement_severity_static.py:512-516`) holds.

### 5.1 S2

<!-- Source: Base (original, modified) - clause extended per Change #16 (Variants A and B, Section X-005: final review covered, S3 untouched) -->
In `pragmatic.md:319` only one sentence changes. Old: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief." New:

> Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles.

Scan hazards for all new prose: no "if findings remain/exist" without "blocking" on the line (sweep F1, F6, `test_review_severity_rule.py:409-416`); no old cap wording such as "after 3 fix cycles" (`CAP_REGRESSION`, `:310-315`).

### 5.2 The Medium bullet

<!-- Source: Base (original, modified) - clause per Change #17; opening and consent tail kept word for word -->
In `pragmatic.md:323` only the repair-prohibition clause changes. Old: "it never fails a review, never triggers a fix pass and never appears in a reviser brief;". New bullet in full:

> - Among minor findings, one that describes a real but non-blocking weakness (not wording, formatting or style) is Medium. A Medium finding is a warning: it never fails a review and, outside the `/sc:workflow` plan review, never triggers a fix pass and never appears in a reviser brief; that plan review repairs Medium findings once, in a separate Medium pass after no blocking finding is open, and reports, without repairing, any Medium finding its single final review finds; the reviewer lists it under `follow-up candidates` with its evidence, the top-level session asks the user once per run, and again at any escalation halt, whether to open an issue for the list, and no issue is created without the user's answer. A review run without a user present (such as `--unattended`) only records the list.

### 5.3 Copies

<!-- Source: Base (original, modified) - inventory extended per Change #18 (probe INV-014) -->
| Copy | Action | Reason |
|---|---|---|
| The 11 files of `S1_S3_FILES` (`test_review_severity_rule.py:181-193`), all under `src/superclaude/`: `agents/rf-qa.md`, `agents/rf-qa-qualitative.md`, `agents/reflect-reviewer.md`, `templates/documents/agent_template_qa.md`, `templates/documents/skill_template.md`, `templates/workflow/01_mdtm_template_generic_task.md`, `templates/workflow/02_mdtm_template_complex_task.md`, `rules/prompts/automated_qa_workflow_qa_prompt.md`, `rules/prompts/doc_code_analyst_qa_prompt.md`, `rules/prompts/documentation_expert_qa_prompt.md`, `rules/prompts/recruiting_expert_qa_prompt.md` (per-file line numbers UNVERIFIED in this merge) | Same one-sentence S2 edit, verbatim | Pinned verbatim; the clause names `/sc:workflow`, so an rf-qa reader is not told to run a Medium pass |
| `REF:3,19,23,28,31,57,66,84,88,93`, and `:90`, `:91` (step 9) | Changed (section 6) | The workflow's own rule |
| `RC:20,24,27,33,47` | Changed (2.2) | Documents the keys and the cycle meaning this change adds |
| `SKILL:95,101,109,115,117` | Changed (section 6) | Wave 4R statements of the old rule |
| `src/superclaude/commands/workflow.md:54,102`, `docs/user-guide/commands.md:829` | Changed (section 6) | Public statements "never repaired" and "more than once per run" |
| `docs/designs/surgical-remediation.md:45` | Body unchanged; one dated note under the routing table: "Changed by issue 1319 (owner decision 2026-12-12): regeneration only after the first review, then surgical; a Medium-only pass and one final review; current rule in `refs/remediation.md` section 1." | A proposal dated 2026-11-17 (`:5`); rewriting it would falsify the record |
| `docs/developer-guide/review-severity-rule.md:25` | Row unchanged; one sentence after the table naming the workflow Medium-pass exception; one paragraph after the section "The `/sc:implement` exception" (`:71`) | The table is a snapshot "at tag v6.0.0" (`:22`); the section "Changing the rule" (`:104`) is followed |
| `document_review_loop_prompts.md:54` ("Leave minor and Medium findings alone") | Unchanged | Serves `/sc:spec-panel` and the workflow blocking pass; the Medium pass and the final review use local briefs |
| `src/superclaude/output-styles/pragmatic-helper.md` | Unchanged | Carries neither sentence (4.4) |
| `tests/skills/fixtures/review_severity_sweep_edits.yaml` | Unchanged | No row's `new` text holds S2 or the Medium bullet (probe INV-023) |

`test_review_severity_rule.py`, `test_review_severity_mapping.py` and `test_implement_severity_static.py` need no edit.

## 6. Other prose

<!-- Source: Base (original, modified) - per Changes #3, #13, #18, #22(a) -->
- **REF section 1** (`REF:15-31`): the table becomes rows R1-R9 of 1.1 with the same ids. `:19` (B == 0 gives `none` whatever M) is replaced by R7. `:23` is replaced by "A regenerate happens only on a first review: a package whose contract has `remediation_route` is never regenerated, and a forced `regenerate` at a later review is dropped, even under an owner order." The usage line `:28` becomes the two CLI lines of 1.1. In `:31`, the sentence that every `route` call passes the old counter flag becomes "Every `route` call passes `--package <dir>` (the package under review; `route` reads its `remediation_route` and `medium_pass` and counts its chain) and `--fix-cycles <n>`". The clamp sentence "More than six blocking findings override a forced route unless the run's order is an explicit owner order passed with `--owner-order`; the printed `forced` is false when that rule decided." keeps its exact pinned wording (`tests/skills/test_workflow_remediation.py:1102-1106`); a new sentence follows it: "That rule applies only at a first review (R5); at a later review a forced `surgical` or `none` is printed as forced (R6)." The pin is updated to assert both sentences.
- **REF `:3`**: "How workflow repairs a reviewed plan. Blocking findings are repaired first; once no blocking finding is open, Medium findings get one Medium-only pass; Note findings are never repaired; a plan is never edited in place."
- **REF section 2** `:57`: "At most 2 fix cycles (3 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap."
- **REF new section 2a "The Medium route"**: steps 6-8 of section 3 of this spec, including the `medium-ids` call, the skip and `unresolved` rules, the all-rejected `release`, and the final-review retry rule.
- **REF section 4**: gains the final-review brief (4.3).
- **REF section 5** `:83` unchanged (pinned at `test_workflow_remediation.py:1162-1166`). `:84` is replaced by: "Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 2 fix cycles; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited."
- **REF section 6** `:88`: `place` also carries `medium_pass`; the last sentence (the caller passes the counter so the cap can be reached) becomes "`route` does not read `regenerations`; it is kept for audit." `:90` and `:91`: the link flags repeat only when the final package is the regenerated package itself (step 9). `:93`: the trigger becomes "When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 2 fix cycles), ..."; the rest of that sentence is unchanged.
- **`SKILL:95`**: "only for blocking findings, or for Medium findings in the one Medium pass, and only on a copy". **`:101`**: the route list gains `medium`; the pinned phrase "more than six blocking findings override a forced route unless" stays, preceded by "at a first review,"; add "a forced `regenerate` after the first review is dropped"; "once per run, except that more than six blockers ... cap of 3, then the run ends blocked" becomes "only on the first review"; "Only blocking findings are repaired, at most 2 fix cycles" becomes "Blocking findings are repaired first, at most 2 fix cycles (a regeneration counts as one); then one Medium pass and one final review, outside that cap"; the counter-flag sentence and "the contract now stores that counter" become "Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no blocker is open the Medium count comes from `remediate.py medium-ids`". **`:109`**: the keep-list gains `medium_pass`. **`:115`**: "repair blocking findings, then Medium findings in one Medium pass, on a copy". **`:117`**: "change a plan for a Note finding, or for a Medium finding outside the one Medium pass".
- **`src/superclaude/commands/workflow.md:54`**: "After that review, Wave 4R routes the findings (`none`, `surgical`, `medium`, `regenerate` or `escalate`): blocking findings are repaired first, for at most 2 fix cycles, and a plan is regenerated only after its first review; once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired." **`:102`**: "edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; edit a plan outside the surgical and Medium routes or beyond 2 fix cycles; regenerate after a plan's first review."
- **`docs/user-guide/commands.md:829`**: the same facts as `workflow.md:54` in the guide's sentence form.

<!-- Source: Base (original, modified) - O8 per Change #19 (cycle sentence added; limits tuple replaced) -->
- **Rule O8** (`src/superclaude/core/WORKER-CONTRACT.md:325`), word for word:

> - 2026-12-03 (O8): no plan is pushed with any open blocker; a full regenerate is chosen only after the first review of a plan (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers), and every later review is repaired surgically, whatever the counts (changed 2026-12-12, issue 1319); a regeneration consumes one of the 2 fix cycles; once no blocker is open, a plan with Medium findings gets one Medium-only pass and one final review, both outside the 2-cycle cap.

  The prefix `- 2026-12-03 (O8):` and the key phrase "no plan is pushed with any open blocker" stay, because `_check_standing_orders` requires them and one bullet per order (`tests/skills/test_worker_contract.py:4632-4642`). The limits tuple of the O8 row (`:4592-4601`) is replaced by: "a full regenerate is chosen only after the first review of a plan", "every later review is repaired surgically, whatever the counts", "gets one Medium-only pass and one final review". The HIGH trigger in the parenthesis quotes REQ-1319008; whether it needs a blocker is OQ-1.

## 7. Tests

<!-- Source: Base (original, modified) - A's list renamed per Change #1; additions per Changes #2, #6, #9, #20 (Variant C, Section C-010 failure injection; Variant B, Section scenario invariants) -->
"Fails today" = fails on the current code. All route tests pass `first_review` and `fix_cycles` by keyword.

| Test (file) | Asserts | Fails today |
|---|---|---|
| `test_route_rows` (`tests/skills/test_workflow_remediation.py`), parametrized, ids `R1`..`R9` and rows 1-22 of 1.2 | each printed `(route, forced)` | yes |
| `test_route_issue_cases` | B 7 after a regeneration gives `surgical`; M 10 after a regeneration gives `medium`; B 0 M 3 gives `medium`; B 0 M 0 gives `none`; first B 0 M 10 gives `regenerate`; U with B 0 M 4 gives `none`; first B 0 H 6 M 0 gives `none` | yes |
| `test_route_rejects_inconsistent_state` | first with `fix_cycles` > 0, first with U, `fix_cycles` 3, non-bool flags, `forced="medium"`: `ValueError` | yes |
| `test_route_scenarios` | a driver applies each printed route to state (regenerate: F off, C+1; surgical: F off, C+1; medium: F off, U on) and walks: A `[B5 first, B7, B0M2, B0M1]` gives regenerate, surgical, medium, none; B `[B0M3, B1, B0M4]` gives medium, surgical, none; C `[B2, B2, B1]` gives surgical, surgical, escalate; D `[B0M10, B0M10, B0M10]` gives regenerate, medium, none; E `[B1, B1, B0M3, B1]` gives surgical, surgical, medium, escalate. Invariants on every walk: `regenerate` only at step 1 of a loop; `medium` at most once | yes |
| `test_cli_route_reads_lineage_from_the_package` | no contract gives first; `remediation_route: surgical` gives later; `medium_pass: used` gives U; `medium_pass: true`, empty, `null` or duplicated: exit 1 with `E-REMEDIATE-CONTRACT`; missing `--package` or `--fix-cycles`, or `--forced medium`: exit 2 | yes |
| `test_cli_route_validates_the_package` | missing path, symlink, name not matching `ID_RE`, parent not `to-do`, empty reservation (no `<id>.md`), contract `slug` naming another id: `E-REMEDIATE-SOURCE`; archived or `superseded_by` package: `E-REMEDIATE-SOURCE`; unlinked replacement: `E-REMEDIATE-CONTRACT`; contract-free fresh plan and `place`'s slug-free contract accepted | yes |
| `test_cli_route_derives_the_cycle_count` | a surgical and a regenerate link count 2, a `medium` link 0; a differing `--fix-cycles`: `E-REMEDIATE-ARGS`; missing ancestor, cycle, count above 2: `E-REMEDIATE-STATE`; a finished package (digest) starts at 0 | yes |
| `test_cli_old_package_with_regenerations_3_routes_surgical` | row 22 through the CLI | yes |
| `test_place_medium_route_writes_route_and_marker`, `test_place_surgical_route_carries_the_marker`, `test_place_refuses_a_malformed_marker_before_writing` | the lineage keys, one line each; `--route surgical` output byte-equal to today's | yes |
| `test_medium_ids_*` (new `medium-ids`) | first B 2/M 5 then scoped B 0/M 0 selects 5 ids; one rewritten anchor is listed in `stale` and still gets a fix-map line; same anchor and category collapses, different categories stay; a `regenerate` link cuts the walk; a missing findings block or missing `prior-findings.md` shows in `unreadable`, never M 0 | yes |
| Failure injection | placement interrupted after `reserve`, after `archive`, after `place`; a repeated `place` on a filled leaf refuses with nothing changed; legacy contracts without the keys; a malformed key; an all-ids-rejected Medium pass runs `release` with no placement and no final review | yes (Medium cases) |
| `test_remediation_ref_rows_match_route` | the set of `R<n>` ids in REF section 1 equals the set in the `route` source comments | yes |
| `test_remediation_ref_final_review_retry_then_partial` | REF section 2a states the one retry, the `partial` stop, the kept marker and "never start a second Medium repair" | yes |
| `test_workflow_wording_states_the_medium_pass` | the new clauses in `pragmatic.md` S2 and Medium bullet, `workflow.md:54`, `commands.md:829`; "counted and never repaired" absent | yes |
| `test_remediate_script_plugin_twin_is_byte_equal` | `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` equals `src/` (no test pins it today) | no (guards drift) |
| Updated callers and pins | `test_route`, `test_route_rejects_bad_counts`, `test_route_more_than_six_blockers_are_bounded`, `test_route_rejects_a_bad_regeneration_counter` (becomes the `fix_cycles` check), `test_route_rejects_a_non_bool_owner_order`, every `test_cli_*` (`test_workflow_remediation.py:20-185`); the REF and SKILL pins (`:1091-1134`, the clamp pin per section 6, the stop pin `:1152` still counting 2); `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` (`:1172-1200`: the route assertion becomes `surgical`, `fix_cycles` counts the regeneration); `test_the_regeneration_cap_is_three` deleted | n/a |
| `test_agent_names_both_passes_and_rejects_a_mixed_brief` (`tests/agents/test_workflow_reviser_readonly.py`) | "pass_kind", "mixed brief", "one line per id in the brief"; tools still exactly four | yes |
| O8 row (`tests/skills/test_worker_contract.py:4592-4601`) | the three new limits | yes |

Untouched and must pass: `tests/skills/test_implement_severity_static.py`, `test_review_severity_rule.py`, `test_review_severity_mapping.py`, `tests/skills/test_plan_gate.py`. `tests/skills/test_review_loop_extension.py` is updated only if its wording scan hits the new prose.

## 8. Files and sync

<!-- Source: Base (original, modified) - list and column per Change #21 (probe INV-016); allowed list re-read at .dev/issues/1319/issue-body.md:51 -->
Order: tests first (red), then `remediate.py`, then REF / SKILL / RC / command, then the reviser, then O8, then S2 and the Medium bullet with the 11 copies, then docs, then the plugin twins.

| File | Lines (rough) | In the allowed list (`issue-body.md:51`)? |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | +110 / -30 | yes |
| `.../refs/remediation.md` | ~50 | yes |
| `.../SKILL.md` | ~6 | yes |
| `src/superclaude/commands/workflow.md` | 2 | yes |
| `src/superclaude/core/WORKER-CONTRACT.md` | 1 | yes |
| `tests/skills/test_workflow_remediation.py`; `tests/skills/test_worker_contract.py` | +260 / -80; 4 | yes |
| `src/superclaude/agents/workflow-reviser.md`; `tests/agents/test_workflow_reviser_readonly.py` | 5; +12 | no: added by the issue's Fix approach (probe INV-016); listed in 8.1 |
| `src/superclaude/output-styles/pragmatic.md` + the 11 copies | 2 + 11 | no: required by REQ-1319009/010; listed in 8.1 |
| `.../refs/return-contract.md` | ~6 | no: documents the keys this change adds; listed in 8.1 |
| `docs/designs/surgical-remediation.md`, `docs/developer-guide/review-severity-rule.md`, `docs/user-guide/commands.md` | 2 + 4 + 1 | no: listed in 8.1 |
| `plugins/superclaude/` twins: `skills/sc-workflow-protocol/{SKILL.md,refs/remediation.md,refs/return-contract.md,scripts/remediate.py}`, `agents/workflow-reviser.md`, `commands/workflow.md` | byte copies | no: listed in 8.1 (pinned by `tests/commands/test_workflow_command.py:93-103` and the reviser test) |
| `tests/skills/test_review_loop_extension.py` | only if its scan hits | no: listed in 8.1 |

Not edited: `tests/skills/test_plan_gate.py`, `src/superclaude/output-styles/pragmatic-helper.md`, `tests/skills/test_implement_severity_static.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_review_severity_mapping.py`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`.

Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/commands/test_workflow_command.py -q`, then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py` (must be empty).

### 8.1 Scope clearance

<!-- Source: Variant A, Section round-3-A INV-016; Variant B, Section round-3-B INV-016; Variant C, Section round-3-C INV-016 - merged per Change #21 -->
The issue says to stop and ask first if a change would leave its allowed files or break a test that pins existing wording (`.dev/issues/1319/issue-body.md:51`). So one explicit owner clearance in chat is required before `/sc:implement` runs, listing every path marked "no" in the table above, the new read-only `medium-ids` subcommand, and the wording pins this change updates (`test_workflow_remediation.py:1091-1134`, `:1152`, `:1172-1200`; the O8 limits at `test_worker_contract.py:4592-4601`). Debate agreement is not that clearance (OQ-4).

## 9. Risks and rejected alternatives

<!-- Source: Base (original, modified) - K1-K4 updated; K11-K20 added per Changes #9, #11, #12, #2/#6 and the plan's "Changes NOT Being Made" table -->
| # | Risk or rejected alternative | Consequence |
|---|---|---|
| K1 | Counting a regeneration as a fix cycle gives a regenerated plan one surgical cycle, not two | Earlier escalation on hard plans; accepted (all three variants agree) |
| K2 | Lineage-based "first review": `--revise` of any repaired package never regenerates, even at 20 blockers | A badly broken repaired plan is patched surgically; the person can re-run `/sc:workflow` from source (OQ-3) |
| K3 | `medium_pass: used` carries through the whole package history | A later `--revise` of that history gets no second Medium pass; Medium findings are only listed (OQ-2) |
| K4 | The final review writes `review: final, outside the 3-review cap`, which the RE-REVIEW prompt's "Use no other header variant" (`document_review_loop_prompts.md:45`) forbids | Confined to the local brief; no routing reads that header; the next N comes from the chain count |
| K5 | The S2 clause lands in eleven non-workflow files | Noise for rf-qa readers; mitigated by naming `/sc:workflow` |
| K6 | `route` now reads files | A malformed hand-edited contract stops routing (fail closed); accepted |
| K7 | Rejected: `surgical` plus a scope flag instead of a `medium` route | The coordinator branches on the printed route; a hidden flag invites a Medium id in a blocking brief |
| K8 | Rejected: rewording S2 without "never starts a fix pass" | Breaks `test_implement_severity_static.py:509`, which must stay unchanged |
| K9 | Rejected: a guard in `place --route medium` that refuses a second pass | Second decider beside `route`; R7 already reads the same key |
| K10 | Rejected: `--forced medium` | Widens the user-facing `--remediate` flag, which the issue does not ask for |
| K11 | `gate` passes a placed package that was never re-reviewed (`unreviewed`, case A22) | Pre-existing; an interrupted final review (step 7) leaves such a package in `to-do/`; the run ends `partial`, the worker stop applies, and the follow-up issue (OQ-5) owns the fix |
| K12 | `medium-ids` parses review reports (the highest-risk change) | A wrong parse repairs the wrong text or skips the pass; rollback: remove the subcommand, fall back to the card count and skip the pass visibly |
| K13 | A well-formed path to a different live package passes 1.4 | Same caller trust as `mark --package` today |
| K14 | The chain count and package checks can refuse a legacy package that routes today | The refusal is visible and fixable by the person; nothing is written |
| K15 | Rejected: B's rollback with `release` and `restore` after an incomplete final review | They erase the used marker (`REM:549-584,767-799`), so a resume could run a second Medium pass |
| K16 | Rejected: C's `review_pending` key with its `mark` flags, and A's and B's `gate` condition on `supersedes` | Withdrawn by all three in Round 3: case A22 pins the current pass, REQ-1319006 keeps the blocker process, the gap predates this issue |
| K17 | Rejected: rewriting S3 in the 11 copies; rewriting the whole Medium bullet; an O8 prefix other than `- 2026-12-03 (O8):` | The S2 exception already covers the outside-cap final review; a full rewrite drops pinned consent sentences; the prefix fails `test_worker_contract.py:4639` |
| K18 | Rejected: A's original owner-order row letting a later review force a regeneration | Conceded; the owner's rule is regeneration only after the first review (R2) |
| K19 | Rejected: editing `document_review_loop_prompts.md`; a second reviser agent | Shared with `/sc:spec-panel`; doubles a pinned allowlist and twin (`SKILL:117`) |
| K20 | Rejected: B's filtering of stale ids before the brief | Anchor disappearance does not prove repair (round-3-C.md); a stale id gets an explicit `rejected` line |

## 10. Open questions

<!-- Source: Base (original, modified) - A's Q1 settled by Change #13, A's Q2 settled by Change #3, A's Q3 moved to OQ-2 per Change #22(d); remaining questions renumbered -->
- Q1. Issue 905 (opt-in Medium repair) overlaps the default Medium pass; settled by the coordinator closing or narrowing 905.
- Q2. Which tool owns `plugins/superclaude/` (no Makefile target writes it)? Settled by the release docs or the maintainer; until then byte copies plus the byte-equality tests.

## 11. Owner questions and follow-ups

<!-- Source: Base (original, modified) - final section added per the merge brief and Change #22(d); probe Round 3 disposition rows INV-005, INV-016, INV-021, INV-017 to INV-019 -->
Each is named in the pull request; none blocks the design as written, except OQ-4, which blocks `/sc:implement`.

- **OQ-1. B == 0 with H >= 6 at a first review.** REQ-1319008 and O8 list "six or more HIGH labels" among the regeneration triggers; today's rule needs a blocker for it (`REF:19-21`), and the owner's 2026-12-12 decision added only the zero-blocker trigger at M >= 10. Design: no new trigger; B 0, H 6, M 0 gives `none` (row 4; `test_route_issue_cases`).
- **OQ-2. The Medium pass once per package history, or once per run?** Design: once per package history, the conservative reading of "at most once"; a per-run form would need per-run state instead of `medium_pass` (K3).
- **OQ-3. What may `--revise` of an already repaired package do?** Design: it never regenerates (its contract has `remediation_route`), it starts a new loop at C = 0 when the package is finished (1.3), and it gets no second Medium pass (OQ-2, K2).
- **OQ-4. Scope clearance** for every file outside the issue's allowed list, the `medium-ids` subcommand and the updated wording pins (8.1). Required before `/sc:implement`.
- **OQ-5. Follow-up issue** for the unreviewed-placement `gate` gap (2.3, K11), filed from `~/.claude/ISSUE-BACKLOG.md`. Draft title: "A placed repair package that was never re-reviewed passes the plan gate".
