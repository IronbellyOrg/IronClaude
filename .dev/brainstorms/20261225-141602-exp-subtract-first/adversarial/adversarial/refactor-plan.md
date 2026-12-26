# Refactoring Plan

## In plain words

Background: this is the list of changes that turn the base draft (`variant-1-opus-architect.md`) into the merged specification of the issue 1670 experiment. The experiment replays past tasks that needed a third attempt and compares today's third-attempt step (side A) with the same step plus a "what can be removed" rulings block (side B). Sources of the changes: the debate (`debate-transcript.md`), the fault probe (`invariant-probe.md`) and one answer from the coordinator.
What each answer does: No answer needed here. Two decisions for the owner are marked OPEN below and are asked separately; until answered the merged specification states the recommended value and marks it open.
Risks: the base scored highest but lost most debated points, so the merge is large. A change applied only half would leave two rules for one thing; the merge log must show every change below as applied.

## Overview

- Base: `variant-1-opus-architect.md` (score 0.9350)
- Incorporated: `variant-2-sonnet-refactorer.md` (V2), `variant-3-haiku-qa.md` (V3), probe fixes INV-001 to INV-012
- Planned changes: 21. Risk: Medium (many rules replaced, all additive to the base's structure)
- Review: auto-approved (not interactive)
- Terms: "pair" = one case run once on side A and once on side B. "Both-accepted pair" = a pair where the hidden checks and the hidden judge accept both sides. "Hidden judge" = the reviewer neither side sees. "In-run reviewer" = the review inside the third attempt.

## Planned changes

Each change: what the merged specification must say, where it comes from, where it goes in the base, and its risk.

### Structure

1. **Layout (S-001).** Keep the base's tables. Add at the top a numbered list of decisions, each one or two sentences with the rejected option named. Source: V2 section 2. Target: new section after the base's word list. Risk: Low.
2. **Seven-plus-one deliverables (S-002).** Replace the base's nine deliverables with the eight in "Deliverables" below. Source: V2 section 7, split once more because the repair is back. Target: the base's deliverables section. Risk: Medium.

### Rules of the comparison

3. **Repair on both sides (C-001, A-003, INV-005).** After the attempt-3 review fails, each side gets today's one in-place repair when today's limit holds (at most 5 fault families and at most 2 files named by findings, `retry.md:159`), then one fresh re-review. No second repair, no attempts 4 or 5. The fixer is given the side's own brief, so on side B it sees the rulings block and on side A it does not; this is recorded per run. Source: V3 line 14, V2 and V3 Round 2. Replaces the base's "no repair". Risk: Medium.
4. **Hidden checks (C-002, INV-004).** Source of checks: the tests of the historical accepted snapshot. Remove any test that depends on a name that exists only in the historical solution (the base's names rule). Write a check by hand only where a criterion has no check; keep a criterion-to-check map per case. A case is valid only if (a) checks and hidden judge both accept the historical accepted snapshot, and (b) every blocking fault of the historical second review is rejected by a named check or by the hidden judge when run on the failed snapshot. An invalid case is replaced by the next reserve before the freeze. Source: V3 decision 4, base section 3, V2 Round 2. Replaces the base's hand-written 2 to 6 checks. Risk: Medium.
5. **Run size and stopping (C-003, INV-012).** Plan 12 scored cases, each run twice with different seeds: 24 pairs. No early PASS. Stop with FAIL as soon as PASS is unreachable (rule in change 7). Source: V2 and V3; the base's early PASS at 10 of 12 is dropped because the probe showed it almost never fires. Risk: Low.
6. **Case selection (C-004).** A case is eligible when: source code changed, the accepted snapshot exists and has tests, no halt and no ruling in its history, start and failed snapshots exist. At most two cases per plan package. No line limit. Measured today: 26 eligible, 22 after the cap. A seeded draw orders the 22: positions 1 to 12 are scored, 13 and 14 are the pilot, 15 to 22 are reserves. Fewer than 12 valid cases after reserves: stop and report, never invent a case. Source: V2 section 2.5; the base's draw mechanics. Risk: Low.
7. **"B smaller" and the size line (C-005, X-002, INV-002, INV-003). OPEN, decision D-PASS.** Size is compared only over both-accepted pairs. Let n = number of both-accepted pairs and w = number of those where B has strictly fewer added lines than A. Size line holds when n >= 10 and w x 24 >= 17 x n. Line-cut line holds when the median over the n pairs of (A minus B) divided by A is at least 0.20, where a pair with A at zero counts as 0. PASS is unreachable, and the run stops with FAIL, when even counting every pair not yet run as a both-accepted win the size line cannot hold. Pairs where B is accepted and A is not are reported in their own row and are not wins. This changes the issue's "17 of 24" to the same share of both-accepted pairs; the issue allows changing its numbers before the freeze (`.dev/issues/1670/issue-body.md:47`), and the owner must see it first. Source: V2 Round 2 rule with the probe's integer form. Replaces the base's rule. Risk: High (it is the verdict).
8. **Acceptance line (INV-001). OPEN, decision D-PASS.** The issue's line "B accepted at least as often as A" fails a truly equal B about four times in ten. Options for the owner: (a) keep it unchanged; (b) allow one pair: accepted(B) >= accepted(A) minus 1; (c) add a third result "inconclusive" when the size lines hold and only this line fails by at most 2. Recommended: (b). Whatever is chosen, deliverable 3 computes and prints the chance that the whole rule passes a truly better B and a truly equal B, and that figure is in the frozen plan. Risk: High.
9. **Token line (C-010, INV-003, INV-005).** Tokens of a side for one pair = all tokens of every call of that side up to its final result: helper (B only), advisers, pick, executor, in-run review, repair fixer, re-review. Hidden checks and the hidden judge are outside both sides. Token line holds when the median of B's tokens is no higher than the median of A's tokens, both over the both-accepted pairs. Also reported, not judged: all-run totals per side including failed runs, the median per-pair ratio, and wall time. Source: V2, V3 completeness. Replaces the base's per-pair ratio as the judged line. Risk: Medium.
10. **Counted files (C-006).** Added lines = lines added between the start snapshot and the side's final files, over every file the side created or changed, including delivered files under `.dev/`, excluding binary files and the experiment's own run records. Source: V2 section 2.6, V3 binary rule. Replaces the base's "without `.dev/`". Risk: Low.
11. **Model seats (C-007, INV-005, INV-007). OPEN, decision D-MODELS.** Rules that are settled: exact model ids, never aliases; the served id is recorded for every call and a wrong id makes the run "broken"; two advisers and today's pick step; one executor on both sides; the hidden judge and the in-run reviewer are different models and neither gives advice; no GLM 5.4; no large model in two seats. Recommended seats, each to be confirmed by one real probe call before the freeze:

    | Seat | Sides | Recommended id | Why |
    |---|---|---|---|
    | Executor, and repair fixer as the same builder seat | A, B | claude-sonnet-5-6 | Mid-size builder, as two drafts chose |
    | Adviser a | A, B | claude-opus-5-6 | Today's first adviser |
    | Adviser b | A, B | gpt-6.1-sol | Today's step intends a second family (`retry.md` "Model ladder"); fallback claude-haiku-5-5 if the id cannot be started |
    | Removal helper | B | claude-fable-5-2 | Large, holds no other seat |
    | In-run reviewer and re-reviewer (one seat, fresh session each) | A, B | gpt-6.1-terra | Different from the hidden judge |
    | Hidden judge | outside | grok-4-7 | Gave no advice, reviewed nothing in-run |

    Open for the owner: whether the repair fixer counts as the executor's seat, and whether these ids are the ones wanted. Source: base decision 7 (ids, pick step), V2 Round 2 (second family), probe. Risk: High until the probe calls pass.
12. **Counter of earlier fixes in the same place (C-008).** A pure function: given the task's review files and tree chain, return the number of earlier fixes for the same file and fault family, or "unknown" when a review or tree is missing. "Unknown" never triggers anything. It is reported per case and is not called by the replay. Source: V2 section 2.8, V3 unknown rule. Risk: Low.
13. **Where the cases are kept (C-009, X-001, X-003, INV-011, INV-013, coordinator answer msg_c3ae7f6d4516).** The coordinator protected the snapshots on 2026-12-25 at 14:42Z: one local ref per snapshot id under `refs/keep/exp-1670/<id>`, 115 refs for the 115 different ids of the 42 listed cases (`.dev/issues/1670/worker-spec/snapshot-list.tsv`). The refs are local, never pushed, and removed when the experiment ends. Deliverable 1 saves each selected case's three snapshots as archive files in the ignored folder `.dev/eval-workspaces/exp-subtract-first/private/`, records their sha256 in the committed manifest, proves each restores to the same tree id, and the coordinator keeps a second copy outside the worktree. If the worker session is refused the read commands needed for the export, the coordinator runs the export script. Replaces the base's decision 9 text. Risk: Low.
14. **Pilot (C-011, INV-006).** Two pilot cases (draw positions 13 and 14), both sides, never scored. The pilot must show: every model id serves and reports tokens; old tests run and import the export's own package; at least one B run with a non-"keep" ruling that the final files follow. Every B run records the number of non-"keep" rulings and how many removed parts came back. If no pilot run shows a followed removal, the helper prompt is fixed once and the pilot repeated on the same two cases; a second miss stops the work with a report. The pilot's token and time figures are the basis for the cost estimate of the scored run. Source: base section 8, probe INV-006. Risk: Medium.
15. **Broken runs (C-012, INV-008).** A run is "broken" only for: wrong served model, a read outside the allowed folders, a service error, missing token figures. Everything else, including an adviser dispute or unreadable helper output, is "not accepted". A broken run is rerun once. If it breaks again the whole pair is left out of both sides and the run pauses for the coordinator. More than 3 left-out pairs: no verdict is given, the result says "incomplete", and the run resumes under the same freeze. An outage is never a FAIL. Source: V2, base pause, probe. Risk: Medium.
16. **Hidden judge trial (INV-009).** Before the freeze the judge grades the accepted and the failed snapshot of all 14 selected cases (28 calls). It must accept every accepted snapshot and reject every failed one, with at most 2 misses in 28. One prompt fix is allowed, using the two pilot cases only; after it the trial is repeated in full. Still more than 2 misses: stop and report. Source: V2 section 2.4, base Round 2 concession, probe. Risk: Medium.
17. **Freeze (INV-010).** The manifest lists, with sha256, every file the runner, the scorer and the checks read: prompts (advisers, pick, brief, helper, in-run review, fixer, judge), the copied `retry.md` and `qa.md` passages, runner and scorer code, case archives, hidden check packs, the case list, draw order and seeds, model ids, the pass rule. The runner refuses to start a scored call when any input is unlisted or a hash differs, and the same check runs after the last call. A change after the first scored call means a rerun under a new freeze. Source: V3 inventory, base section 7. Risk: Low.

### Shared assumptions

18. **Old environments (A-001).** Before any paid call, each selected case's tests are run on its accepted, failed and start exports with no model, and must import the export's own package. A case that cannot run is replaced by a reserve. Source: V2, base NFR-3. Risk: Low.
19. **Call records (A-002).** One real probe call per model id shows the served id and every token kind; this happens in deliverable 4 before the runner is built further. Source: V2. Risk: Low.
20. **What the result may claim (A-003, A-004).** The prompts of A and B are byte-equal apart from the rulings block, and a test proves it. The result file states every difference from today's live step: scripted instead of a live session, fixed models, no attempts 4 and 5, the adviser b substitution if any. The claim is limited to the frozen configuration. A PASS adopts nothing. Source: V2 FR-8, base limits. Risk: Low.
21. **Paid runs.** Every call to a model is a paid run. The probe calls, the judge trial, the pilot and the scored run are started by the coordinator or on its word, and each is sized first from the smallest earlier run. Source: worker brief and owner rules. Risk: Low.

## Deliverables (replaces the base's list)

Each is about 8 hours or less and has its own tests. "Free" = no model call.

| No | Name | Delivers | Needs first | May run beside |
|---|---|---|---|---|
| 1 | Cases: pin, draw and save | Selection rule over the past ledgers, the pinned list of 22 with snapshot ids, seeded draw, archive files with hashes, restore proof. Free | The protecting refs (done) | 2, 3, 4 |
| 2 | Size and same-place counters | Added-lines counter between two snapshots; the same-place counter. Free | Nothing | 1, 3, 4 |
| 3 | Pass rule and scorer | The integer pass rule, reachability stop, medians, broken-run list, result file writer, pass-chance simulation. Free | Nothing (D-PASS answered before it is frozen) | 1, 2, 4 |
| 4 | Runner core, sides A and B | Prompts, rulings block, byte-equality test, call wrapper with served id and token record, input isolation, fake-model dry run; then one paid probe call per model id | Nothing for the build; D-MODELS for the probe | 1, 2, 3 |
| 5 | In-run review and repair | In-run review, locality limit, one repair, re-review, on both sides, with fake-model tests | 4 | 6 |
| 6 | Hidden checks and judge | Per-case check packs from historical tests, names rule, import check, criterion map, validity gate; judge prompt; then the paid judge trial | 1 (and 4 for the paid trial) | 5 |
| 7 | Pilot and freeze | Paid pilot on two cases, followed-removal check, cost estimate, the manifest and its verify command | 1 to 6 | None |
| 8 | Scored run and result | Paid scored run of up to 24 pairs, result file with every number, verdict, post-run hash check | 7 | None |

## Changes NOT being made

| Point | Base approach kept or other approach rejected | Why |
|---|---|---|
| C-003 | Early PASS at 10 of 12 (base, V1 Round 2) rejected | Probe: fires about 1% of the time and adds a second threshold |
| C-005 | Wins against a rejected A (base) rejected | Two of three advocates: a rejected change is no size baseline. Reported separately instead |
| C-007 | One adviser only (V2 draft) rejected | Moves side A away from today's step; its advocate withdrew it |
| C-007 | Opus as both adviser and helper (base, V2 Round 2) rejected | Same large model in two seats |
| C-009 | Worker-written refs (V2 draft) rejected | A worker may not write refs; the coordinator did |
| C-011 | Scoring the pilot cases (V3 draft) rejected | The runner is fixed on them |
| C-012 | Any interruption is a FAIL (V3 draft) rejected | An outage says nothing about the idea |
| C-004 | One case per package (V3), 1,000-line limit (base) rejected | Pool too small; large changes may benefit most |
| U-items | A person confirms goals; network blocked for old code (V3) | Kept as written in V3: the brief is cut at `Steps:` and old tests run with no network |

## Risk summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 7, 8 Pass rule | High | Wrong verdict | Owner answer D-PASS before the freeze; nothing is frozen in part 1 |
| 11 Model seats | High | Runs cannot start or break the panel rule | Probe calls before the freeze; D-MODELS |
| 3 Repair | Medium | More calls per pair, more runner code | Deliverable 5 is separate and tested with a fake model |
| 4, 16 Checks and judge | Medium | A side accepted that should not be | Validity gate and judge trial stop the work before the freeze |
| Others | Low | | |

## Review status

- Approval: auto-approved
- Date: 2026-12-25
