# Refactoring Plan (sc:adversarial Step 4)

## Overview

- Base variant: V3 (refactorer, opus), combined 0.8598 (see base-selection.md). Other combined scores: V1 0.7902, V2 0.5786 (ineligible as base, edge-case floor 0 of 5).
- Judge: judge_identity = sonnet class (runtime model claude-gw-tier1b). judge_class_collision: true (all three debater classes, sonnet, haiku and opus, are the only classes available).
- Subject of the merged card: the plan `/home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md` (called PLAN below) against `source.md` beside it (SRC).
- Planned changes: 7 from non-base strengths, 3 follow-up Notes from the invariant probe, 7 base weaknesses repaired or dropped (table below).
- Review status: **auto-approved**.
- Citations in this file were re-read by me: handoff.py (HO) 148-153, 445-495, 530-579, 592-651; approval_record.py (AR) 36-57, 122-130, 190-307; WORKER-CONTRACT.md (WC) 427-435; PLAN and SRC in full. The by-dispatch "no reader" fact (N-5) is carried from round2.5-fault-finder.md and not re-verified, because Grep failed with `rg` EACCES in this session.

## Planned changes (per non-base strength)

### Change 1: spec-unit counts with named units (S-002, winner V2, 73 percent)

- Source: V2, the `spec_units_audited`, `fully_covered`, `deviations` fields (variant-2-original.md:15-17).
- Target: V3's verdict block, after `reviewer_model_self_report`.
- Rationale: V2's advocate and V1 and V3 all moved S-002 to V2 (round2-advocate-1.md:15, round2-advocate-3.md:8). The counts must name the units and must not replace the mechanical 3 of 4 mapping (round1-advocate-2.md, point S-002).
- Integration: **insert**. The four units are lost reply and second wake, recovery by adoption row and pointer, no second per-issue store and no new code unless a gap, and the narrowed request (SRC:11). Add `mechanical_mapping: 3 of 4 (INF-003 under the 0.6 rule)`.
- Risk: low. Counts of four rows that partly restate each other could read as four independent features; the label "inferred rows" removes that.

### Change 2: stale cheatsheet cite as a Note (C-002, winner V1, 64 percent)

- Source: V1 F2 (variant-1-original.md:19-24).
- Target: V3's `findings`, as a new Note.
- Rationale: SRC:18 says "around lines 523-549"; `create_start_intent` is HO:534-545 and `write_dispatch_pointer` is HO:548-578, so the range ends before the pointer body. Round 2 softened "wrong citation" to "range ends before the pointer body" (round2-advocate-1.md:7, round2-advocate-2.md:16).
- Integration: **append** with the softened wording.
- Risk: low. The plan does not rely on the cite.

### Change 3: classification "no deviation" for one test against two (C-003, winner V2, 70 percent)

- Source: V2's `deviations: 0` (variant-2-original.md:17) with V3's sound-list line "scope stays within the spec" (variant-3-original.md:34).
- Target: V3's sound list, one item.
- Rationale: SRC:11 names two things the test must show (no second start; recovery through the adoption row and pointer) and PLAN:30 and PLAN:49 give one function to each, in one file (PLAN:15 says "One new test file"). V1 conceded the "authorized expansion" label (round2-advocate-1.md:8) and V3 accepted it (round2-advocate-3.md:10).
- Integration: **insert** as "no deviation: decomposition of the two clauses of SRC:11".
- Risk: low.

### Change 4: INF-003 row closed as a matcher miss (C-005, winner V2, 78 percent)

- Source: V2 checked item 3 (variant-2-original.md:13).
- Target: V3's sound list.
- Rationale: only V2 answered the unmapped row; PLAN:20 (no second per-issue store) and PLAN:60 (any source change names its exposing assertion) carry it.
- Integration: **insert** one item.
- Risk: low. The row itself sits in reviewer-briefs/reviewer-2.md, outside this folder.

### Change 5: recovery path stricter than the coordinator's (C-007, winner V1, 79 percent)

- Source: V1's closing note (variant-1-original.md:43).
- Target: V3's closing note, replacing its directory-risk sentence.
- Rationale: WC:429 (H4) tells the coordinator to skip H5 to H8 on recovery; the plan's second wake calls `adopt_create` and a second `ho.mark` (PLAN:35). WC:431-432 still make each refusal real, so it is stricter, not a defect.
- Integration: **replace** (restructure the note around this point).
- Risk: low.

### Change 6: H7 named in the duty list (S-001, winner V1, 52 percent)

- Source: V1's held item 9 (variant-1-original.md:41) names H6, H7 and H9 at WC:431, 432, 434.
- Target: V3's sound item on the plan order ("matches H6, H8, H9").
- Rationale: the first mark walks H7 (WC:432); the plan itself says "duties H6 to H8" (PLAN:30) and cites H8 and H9 (PLAN:21). The correct list is H6, H7, H8, H9, with PLAN's cites of lines 433 and 434 correct.
- Integration: **replace** the item text.
- Risk: low.

### Change 7: A-001 and A-002 recorded (shared assumptions)

- Source: the debate (A-001 ACCEPT x3 at 95 percent; A-002 QUALIFY x3 at 90 percent).
- Target: V3's `sound` list (A-001) and `findings` (A-002, see M-2).
- Integration: **append**.
- Risk: low. A-001 rests on reading `_validate_setup` (HO:155-210, per all three advocates) and `_new_record`; nothing was run.

### Follow-up Notes folded in from the invariant probe (MEDIUM INV-001, INV-002, INV-004; gate result: no HIGH, convergence not blocked)

- INV-001 becomes N-4, INV-002 becomes N-5, INV-004 becomes N-6 of the merged verdict below. The LOW items (INV-003, INV-005 to INV-009) are not folded as findings.

## Base weaknesses and fixes

| V3 weakness | Better variant | Fix |
|---|---|---|
| Missed the stale source cite (C-002); V3's own sound list holds HO:548-578 | V1 | Change 2 |
| No explicit deviation classification (C-003) | V2 (`deviations: 0`), V3 equal on substance | Change 3 |
| Did not address the coverage matrix row (C-005) | V2 | Change 4 |
| Missed the recovery-path asymmetry (C-007) and left H7 out of the duty list | V1 | Changes 5 and 6 |
| Closing note on a shared directory (C-006) does not hold: `ho.create` writes under `<dir>/handoff` (HO:429-438), the adoption row is `<dir>/adoption-<issue>-<stage>.json` (AR:126-129), a whole-directory listing would fail loudly, and `read_all` refuses a non-record `.json` in `handoff/` (HO:271-273, 292-294) | V2 (no finding warranted) | Dropped; see "Changes NOT being made" |
| No counts, no named units | V2 | Change 1 |
| Does not state A-001 or A-002 | all advocates | Change 7 |

## Changes NOT being made

- **The C-006 same-directory note is withdrawn.** V3's own advocate conceded it (round2-advocate-3.md:11 and 21); the V1 and V2 advocates reached the same reading. It is not merged as a Medium or a Note.
- **The "authorized expansion" label on C-003 is not used.** V1 conceded it (round2-advocate-1.md:8); no document names an authorizer. The classification is "no deviation".
- **V1's "Wrong citation" wording is not used.** It becomes "the range ends before the pointer body" (Change 2).
- **V2's sentence "would fail if the helper guards allowed another reservation" is not carried.** It is false for the start-intent guard (HO:479-481 refuses before HO:639-641); the Medium finding M-1 replaces it.
- **V1's "no step passes vacuously" is not carried.** It conflicts with F1.
- **V2's "No findings" and its 0.94 confidence are not carried.** The merged card reports the findings below and takes the mean of the three confidences.
- **The LOW invariant items (INV-003 CLI verbs, INV-005 stable reason, INV-006 reserved against uncertain, INV-007 revision 4, INV-008 two attempts, INV-009 interactions) are not turned into findings.** INV-007 is mentioned inside N-3.
- **No Blocking finding is raised.** No correction of the plan changes a decision, a required behaviour or a safety property.
- **No plan text or source file is edited by this step.** The merged output is a reviewer verdict only.

## Review status

auto-approved.

---

# Merged result: one unified reviewer verdict for the plan

```yaml
persona: unified (adversarial merge of analyzer, qa, refactorer)
model_class: merged (sonnet, haiku, opus)
base_variant: V3
judge_identity: sonnet class (claude-gw-tier1b)
judge_class_collision: true
verdict: PASS
reviewer_confidence: 0.89   # mean of the three cards (0.88, 0.94, 0.85); no new confidence invented
summary: The plan can pass and covers the source; no Blocking finding. Two Medium findings (an assertion that can pass vacuously, and an unverified green baseline) and six Notes.
spec_units_audited: 4        # lost reply and second wake; recovery by adoption row and pointer; no second per-issue store, no new code unless a gap; narrowed request (SRC:11)
fully_covered: 4             # substantive; the mechanical mapping stays 3 of 4 (INF-003 under the 0.6 rule)
deviations: 0                # two test functions match the two "must show" clauses of SRC:11: no deviation
grade_counts: {Blocking: 0, Medium: 2, Note: 6}
```

## Findings

### M-1 (Medium): the second-mark refusal is pinned to no reason, and it is not the start-intent guard

- Claim: PLAN:35 says the second `ho.mark(issue_dir, hid, 2, "start-reserved", <the same reservation sets>)` is "refused with a `ho.HandoffError`". That refusal comes from the same-state branch of `_check_move`, which raises `execution-key-misplaced` because the sets carry `execution.nonce` and `execution.start_intent_id` (HO:479-481, via `_need` at HO:150-152). The start-intent guard (HO:639-641) runs only when the state changes and returns `blocked` with `intent-exists`; it does not raise. A bare `pytest.raises(ho.HandoffError)` also passes on an unrelated refusal such as `bad-set-key` (HO:598). The intent itself is covered by the separate `create_start_intent(...) is False` check (HO:534-545) and the one-file count (PLAN:38).
- Why Medium: a real weakness in how discriminating the assertion is, and the plan text invites reading it as proof that the intent guard works. It is not Blocking because the test still passes and still catches a missing same-state guard, and no decision or required behaviour changes. All three cards graded this a Note; I raise it to Medium because the debate settled it as the one contested point (C-001, X-001, 76 and 81 percent) and V2's contrary claim shows the wording is misreadable.
- Fix: assert `err.value.reason == "execution-key-misplaced"` (`ApprovalError.reason` is set at AR:49-54; HandoffError subclasses it); keep revision 2, because at revision 1 `mark` returns `conflict` instead of raising (HO:609-610); reuse one constant for both marks' sets (INV-005).
- Citations: HO:479-481, 150-152, 639-641, 534-545, 598, 609-610; AR:49-54; PLAN:35, 38.
- Sources: V1 F1, V3 F1; debate C-001, X-001.

### M-2 (Medium): the acceptance command assumes a green suite that no one ran (A-002)

- Claim: PLAN:60 requires `uv run pytest tests/issue_pipeline/ -v` to pass, and PLAN:41 requires `test_approval_record.py` and `test_handoff.py` to "still pass unchanged". No card ran anything (V2: "no commands or tests were run"; V3: "Not run; read-only review"), and the advocates could say only "likely green, unverified". An unrelated red test in that folder would make the criterion unpassable without any fault in the plan.
- Why Medium: a real precondition gap, cheap to close, that does not change what the tests must do. Not Blocking.
- Fix: before Task 1, run `uv run pytest tests/issue_pipeline/ -v` once and record the baseline, so a later failure is attributable.
- Citations: PLAN:41, 60.
- Sources: debate A-002 (QUALIFY, 90 percent).

### N-1 (Note): ask for the shared helper in Task 1 (C-004, 79 percent)

- PLAN:28-35 asks for one test body and no helper, while PLAN:49 requires Task 2 to share the setup "through one local helper function in the same file, not a copy". Asking for the helper in Task 1 avoids moving the body in Task 2. The order works because Task 2 depends on Task 1 (PLAN:47). The helper must stop at the lost reply so that the second-wake calls are not run twice (INV-009).
- Citations: PLAN:28-35, 47-49.

### N-2 (Note): the cheatsheet cite in the source ends before the pointer body (C-002, 64 percent)

- SRC:18 says "around lines 523-549"; the intent is HO:534-545 and the pointer is HO:548-578. The plan does not rely on it.
- Citations: SRC:18; HO:534-545, 548-578.

### N-3 (Note): the plan's second wake is stricter than the real recovery path (C-007, 79 percent; INV-007)

- WC:429 (H4) skips H5 to H8 on recovery, while the plan's second wake calls `adopt_create` and a second `mark` (PLAN:35). WC:431-432 make each refusal real, so this is not a defect. The plan also folds H3 and H5 into the single first mark, so its revision numbers (1 then 2, HO:615) differ from the coordinator's real path (INV-007); the plan's numbers are right for its own path. Say so in the result.
- Citations: WC:429, 431, 432; HO:615; PLAN:30, 35.

### N-4 (Note): word the Goal as a helper-level claim (INV-001)

- PLAN:15 says the test shows that "a second coordinator wake starts no second worker". The tests never call `worker-start` (PLAN:21 simulates the reply and the read-back); they show that every helper the coordinator must pass through refuses a second start. The only gate on `worker-start` itself is prose (WC:431, 434). SRC:11 scopes the test to the helpers, so no decision changes. Reword the Goal as "every helper the coordinator consults refuses a second start" and state in the result that the CLI verbs and the coordinator's behaviour are not exercised.
- Citations: PLAN:15, 21; WC:431, 434; SRC:11.

### N-5 (Note): the recovery lookup is test-side (INV-002)

- PLAN:53 has the test read `handoff/by-dispatch/ctx_788` and find the record in `ho.read_all`. The pointer is written at HO:548-578 and described in prose at WC:434; per the fault-finder's search `src/superclaude` has no reader of `by-dispatch/` (not re-verified here). So the lookup is test-side code and a round trip of the literal `ctx_788`; it shows the writes agree, not that a shipped routine locates a Dispatch. Partial states (row `started` with no pointer; handoff `coordinator-agent-started` with the row `uncertain`) are never entered. Cheap hardening within scope: do the lookup from cold reads (a fresh `ar.adopt_show`, `ho.read_all`, and pointer read) and say in the result that the lookup is test-side.
- Citations: PLAN:53; HO:548-578; WC:434.

### N-6 (Note): the adoption key is hard-coded (INV-004)

- The row path is `adoption-<issue>-<stage>.json` (AR:126-129); another stage string gives `created` (AR:247-265). The plan hard-codes `"implement"` on both wakes (PLAN:32, 34, 35, 51), and WC:431 says the row is keyed by issue and stage only without saying where the coordinator gets the stage string. The test cannot show that the coordinator derives the key from the record's `stage`. Name this as untested in the result, or add one assertion that `ar.adopt_create(approvals, 788, <another stage>, T)` returns `created`.
- Citations: AR:126-129, 247-265; PLAN:32, 34, 35, 51; WC:431.

## Checked and found sound (no finding)

- A-001 (95 percent): the `_fields()` shape for issue 788 validates through `ho.create` (it builds the record itself, HO:357-389); the reservation sets pass `_check_move` (HO:487-490) and the cleanup closure satisfies HO:619-622.
- Adoption moves and refusals match the plan: `reserved` to `uncertain` and `uncertain` to `started` are allowed, `started` to `started` is `bad-move` (AR:287-292); `uncertain-launch` and `already-started` come from AR:247-253.
- The recovery mark at revision 2 passes `_check_move` as the forward move, needs `dispatch_id` (HO:633-634), and writes the pointer holding `<hid>` and a newline (HO:568, 642-643).
- `read_all` skips the lock, intent and `by-dispatch/` (HO:277-295); `by-dispatch/` is created only inside `write_dispatch_pointer` (HO:563-566), so PLAN:40 is true.
- Atomic row writes leave no stray `adoption-*.json` (src/superclaude/cli/swarm/atomic.py:22-38).
- The plan's cites of WC:433 (H8) and WC:434 (H9) are correct; the first mark walks H6, H7 and H8 (WC:431-433).
- INF-003 is a matcher-threshold miss; PLAN:20 and PLAN:60 carry it. The scope holds: one test file, no second store, no live Orca call (PLAN:15, 20-22).
- Two test functions match the two "must show" clauses of SRC:11: no deviation.
- The review is read-only; no command or test was run by any card or by this judge.
