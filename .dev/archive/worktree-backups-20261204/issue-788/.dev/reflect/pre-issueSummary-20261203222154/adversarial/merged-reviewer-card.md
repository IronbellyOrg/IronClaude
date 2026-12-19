<!-- Merged by: merge-executor (sc:adversarial Step 5) -->
<!-- Base: variant-3-original.md (V3, refactorer, opus), selected by combined score 0.8598 (V1 0.7902, V2 0.5786; V2 ineligible as base, edge-case floor 0 of 5) -->
<!-- Merge date: 2026-12-04 -->
<!-- Plan applied: refactor-plan.md (Changes 1 to 7, plus the three invariant follow-up Notes and the base-weakness repairs) -->
<!-- Provenance tags per section: Base (original) | Base (original, modified): reason | Variant N section merged per Change #N -->

# Merged reviewer verdict: plan TASK-WF-issueSummary-20261203-221811 (issue 788)

Subject: `/home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md` (PLAN), against `source.md` beside it (SRC).

**Verdict: PASS.** No Blocking finding. Two Medium findings and six Notes.

Grade meanings (sc:reflect): **Blocking** = a defect that changes a decision, a required behaviour or a safety property, so the plan cannot pass as written. **Medium** = a real weakness or precondition gap that is cheap to fix and changes no decision. **Note** = optional hardening or wording.

Citation key (every cite below was re-read in this merge step). Paths are repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-788/`:

- HO = `src/superclaude/cli/issue_pipeline/handoff.py`
- AR = `src/superclaude/cli/issue_pipeline/approval_record.py`
- WC = `src/superclaude/core/WORKER-CONTRACT.md`
- AT = `src/superclaude/cli/swarm/atomic.py`
- PLAN = `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md`
- SRC = `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md`

<!-- Source: Base (original, modified): header block restructured into one merged verdict; V3's persona/model keys replaced by the unified keys below, per the plan's "Merged result" block -->
## Verdict block

```yaml
persona: unified (adversarial merge of analyzer, qa, refactorer)
model_class: merged (sonnet, haiku, opus)
base_variant: V3
selected_by_scores: {V3: 0.8598, V1: 0.7902, V2: 0.5786}   # combined = 0.5 quant + 0.5 qual; V2 ineligible as base (edge-case floor 0 of 5)
convergence: 100 percent   # 12 of 12 diff points, 2 rounds plus the round 2.5 invariant probe
invariant_probe: no HIGH item; 3 MEDIUM UNADDRESSED (INV-001, INV-002, INV-004) folded in as Notes N-4, N-5, N-6; 6 LOW not turned into findings
judge_identity: sonnet class (claude-gw-tier1b)
judge_class_collision: true
verdict: PASS
reviewer_confidence: 0.89   # mean of the three cards (0.88, 0.94, 0.85); no new confidence invented
summary: The plan can pass and covers the source; no Blocking finding. Two Medium findings (an assertion that can pass vacuously, and an unverified green baseline) and six Notes.
# Variant 2 section merged per Change #1
spec_units_audited: 4        # lost reply and second wake; recovery by adoption row and pointer; no second per-issue store and no new code unless a gap; narrowed request (SRC:11)
fully_covered: 4             # substantive; the mechanical mapping stays 3 of 4 (INF-003 under the 0.6 rule)
mechanical_mapping: 3 of 4 (INF-003 under the 0.6 rule)
inferred_rows: the four units are partly overlapping restatements, not four independent features
deviations: 0                # two test functions match the two "must show" clauses of SRC:11: no deviation
grade_counts: {Blocking: 0, Medium: 2, Note: 6}
```

## Findings

<!-- Source: Base (original, modified): V3 F1 (Note) regraded to Medium per debate C-001/X-001 (76 and 81 percent); mechanism text, fix and citations kept from V3 F1, with HO:598, HO:609-610 and the INV-005 constant added from V1 F1 -->
### M-1 (Medium): the second-mark refusal is pinned to no reason, and it is not the start-intent guard

- Claim: PLAN:35 says the second `ho.mark(issue_dir, hid, 2, "start-reserved", <the same reservation sets>)` is "refused with a `ho.HandoffError`". That refusal comes from the same-state branch of `_check_move`, which raises `execution-key-misplaced` because the sets carry `execution.nonce` and `execution.start_intent_id` (HO:479-481, via `_need` at HO:150-152; the keys are in `_EXEC_WITH`, HO:456-462). The start-intent guard (HO:639-641) runs only when the state changes and returns `blocked` with `intent-exists`; it does not raise. A bare `pytest.raises(ho.HandoffError)` also passes on an unrelated refusal such as `bad-set-key` (HO:598). The intent itself is covered by the separate `create_start_intent(...) is False` check (HO:534-545) and the one-file count (PLAN:38).
- Why Medium: a real weakness in how discriminating the assertion is, and the plan text invites reading it as proof that the intent guard works. Not Blocking because the test still passes and still catches a missing same-state guard, and no decision or required behaviour changes. All three cards graded this a Note or did not raise it; the debate settled it as the one contested point (C-001, X-001, 76 and 81 percent) and V2's contrary claim ("would fail if the helper guards allowed another reservation") shows the wording is misreadable.
- Fix: assert `err.value.reason == "execution-key-misplaced"` (`ApprovalError.reason` is set at AR:49-54; `HandoffError` subclasses `ApprovalError`, HO:109); keep revision 2, because at revision 1 `mark` returns `conflict` instead of raising (HO:609-610); reuse one constant for both marks' sets so a same-state mark without execution keys cannot slip in (INV-005; such a mark would write revision 3, HO:615).
- Citations: HO:479-481, 150-152, 456-462, 639-641, 534-545, 598, 609-610, 615, 109; AR:49-54; PLAN:35, 38.
- Sources: V1 F1, V3 F1; debate C-001, X-001.

<!-- Source: Variant 1 section merged per Change #7 (A-002, shared assumption QUALIFY x3 at 90 percent); no variant card carried it, the debate did -->
### M-2 (Medium): the acceptance command assumes a green suite that no one ran (A-002)

- Claim: PLAN:60 requires `uv run pytest tests/issue_pipeline/ -v` to pass, and PLAN:41 requires `test_approval_record.py` and `test_handoff.py` to "still pass unchanged". No card ran anything (V2: "no commands or tests were run"; V3: "Not run; read-only review"), and the advocates could say only "likely green, unverified". An unrelated red test in that folder would make the criterion unpassable without any fault in the plan.
- Why Medium: a real precondition gap, cheap to close, that does not change what the tests must do. Not Blocking.
- Fix: before Task 1, run `uv run pytest tests/issue_pipeline/ -v` once and record the baseline, so a later failure is attributable.
- Citations: PLAN:41, 60.
- Sources: debate A-002 (QUALIFY, 90 percent). This merge step also ran nothing.

<!-- Source: Base (original, modified): V3 F2 kept, id renamed and text tightened with the INV-009 constraint (the helper must stop at the lost reply) -->
### N-1 (Note): ask for the shared helper in Task 1 (C-004, 79 percent)

- Claim: PLAN:28-35 asks for one test body and no helper, while PLAN:49 requires Task 2 to share the setup "through one local helper function in the same file, not a copy". Whoever does Task 2 must first move the Task 1 body into a helper.
- Fix: ask for the helper in Task 1. It must stop at the lost reply so the second-wake calls are not run twice (INV-009). The order already works because Task 2 depends on Task 1 (PLAN:47).
- Citations: PLAN:28-35, 47-49.

<!-- Source: Variant 1 section merged per Change #2 (V1 F2, C-002, 64 percent), softened wording per round 2 -->
### N-2 (Note): the cheatsheet cite in the source ends before the pointer body (C-002, 64 percent)

- Claim: SRC:18 says the start intent and pointer are "around lines 523-549"; `create_start_intent` is HO:534-545 and `write_dispatch_pointer` is HO:548-578, so the range ends before the pointer body. The plan does not rely on the cite.
- Fix: none needed in the plan; correct the cheatsheet range to 523-578 if SRC is ever regenerated.
- Citations: SRC:18; HO:534-545, 548-578.

<!-- Source: Variant 1 section merged per Change #5 (V1 closing note, C-007, 79 percent) plus INV-007; replaces V3's directory-risk closing note -->
### N-3 (Note): the plan's second wake is stricter than the real recovery path (C-007; INV-007)

- Claim: WC:429 (H4) skips H5 to H8 on recovery, while the plan's second wake calls `adopt_create` and a second `mark` (PLAN:35). WC:431-432 make each refusal real (H6 `adopt-create` refusals, H7 second-mark refusal), so this is stricter, not a defect. The plan also folds H3 and H5 into the single first mark, so its revision numbers (1 then 2, HO:615) differ from the coordinator's real path (INV-007); the plan's numbers are right for its own path.
- Fix: say so in the task result.
- Citations: WC:429, 431, 432; HO:615; PLAN:30, 35.

<!-- Source: Base (original, modified): new Note from invariant probe INV-001 (MEDIUM, UNADDRESSED), per the plan's follow-up section -->
### N-4 (Note): word the Goal as a helper-level claim (INV-001)

- Claim: PLAN:15 says the test shows that "a second coordinator wake starts no second worker". The tests never call `worker-start` (PLAN:21 simulates the reply and the read-back); they show that every helper the coordinator must pass through refuses a second start. The only gate on `worker-start` itself is prose (WC:431, 434). SRC:11 scopes the test to the helpers, so no decision changes.
- Fix: reword the Goal as "every helper the coordinator consults refuses a second start" and state in the result that the CLI verbs and the coordinator's behaviour are not exercised.
- Citations: PLAN:15, 21; WC:431, 434; SRC:11.

<!-- Source: Base (original, modified): new Note from invariant probe INV-002 (MEDIUM, UNADDRESSED); the "no reader" fact was re-checked in this merge step with a Grep over src/superclaude/*.py -->
### N-5 (Note): the recovery lookup is test-side (INV-002)

- Claim: PLAN:53 has the test read `handoff/by-dispatch/ctx_788` and find the record in `ho.read_all`. The pointer is written at HO:548-578 and described in prose at WC:434. A Grep of the `.py` files under `src/superclaude` for `by-dispatch` and `DISPATCH_DIR` finds only the constant and the writer (HO:531, 563) and the `read_all` docstring (HO:280); no shipped reader. So the lookup is test-side code and a round trip of the literal `ctx_788`: it shows the writes agree, not that a shipped routine locates a Dispatch. Partial states (row `started` with no pointer; handoff `coordinator-agent-started` with the row `uncertain`) are never entered. Non-Python files were not searched.
- Fix: within scope, do the lookup from cold reads (a fresh `ar.adopt_show`, `ho.read_all`, and pointer read) and say in the result that the lookup is test-side.
- Citations: PLAN:53; HO:531, 548-578, 563, 277-295; WC:434.

<!-- Source: Base (original, modified): new Note from invariant probe INV-004 (MEDIUM, UNADDRESSED) -->
### N-6 (Note): the adoption key is hard-coded (INV-004)

- Claim: the row path is `adoption-<issue>-<stage>.json` (AR:126-129); another stage string gives `created` (AR:247-265). The plan hard-codes `"implement"` on every call (PLAN:32, 34, 35, 51), and WC:431 says the row is keyed by issue and stage only without saying where the coordinator gets the stage string. The test cannot show that the coordinator derives the key from the record's `stage`.
- Fix: name this as untested in the result, or add one assertion that `ar.adopt_create(approvals, 788, <another stage>, T)` returns `created`.
- Citations: AR:126-129, 247-265; PLAN:32, 34, 35, 51; WC:431.

## Checked and found sound (no finding)

<!-- Source: Base (original, modified): V3 sound list kept; items restated against re-read lines; items whose cited lines were not re-read in this step (handoff.py 155-210, 357-389) carry no line cite -->
- A-001 (95 percent, Change #7): the `_fields()` shape for issue 788 validates through `ho.create`. All three advocates read `_validate_setup` for this; the lines were not re-read in this merge, so no cite is given. The reservation sets pass `_check_move` (HO:487-490) and the cleanup closure satisfies the start-reserved precondition (HO:619-622).
- Adoption moves and refusals match the plan: `reserved` to `uncertain` and `uncertain` to `started` are allowed, `started` to `started` is `bad-move` (AR:287-292); `uncertain-launch` and `already-started` come from AR:247-253.
- The recovery mark at revision 2 passes `_check_move` as the forward move (HO:449-454, 487-490), needs `dispatch_id` (HO:633-634), and writes the pointer holding `<hid>` and a newline (HO:568, 642-643).
- `read_all` skips the lock, intent and `by-dispatch/` (HO:277-295); `by-dispatch/` is created only inside `write_dispatch_pointer` (HO:563-566), so PLAN:40 is true.
- Atomic row writes leave no stray temp file on failure (AT:22-38); the plan's one-`adoption-*.json` count holds.
<!-- Source: Variant 1 section merged per Change #6 (V1 held item 9 names H7; plan order list corrected) -->
- The plan's order walks the duties H6, H7, H8 and H9 (WC:431-434); the plan's cites of WC line 433 (H8) and 434 (H9) are correct, and the first mark walks H6, H7 and H8 (WC:431-433).
<!-- Source: Variant 2 section merged per Change #4 (V2 checked item 3, C-005, 78 percent) -->
- INF-003 is a matcher-threshold miss, not a gap; PLAN:20 (no second per-issue store) and PLAN:60 (any source change names its exposing assertion) carry it.
<!-- Source: Variant 2 section merged per Change #3 (V2 deviations: 0 with V3 "scope stays within the spec", C-003, 70 percent) -->
- No deviation: the two test functions decompose the two "must show" clauses of SRC:11 (no second start; recovery through the adoption row and pointer), one to each (PLAN:30, 49), in one file (PLAN:15 "One new test file"). Scope holds: one test file, no second store, no live Orca call (PLAN:15, 20-22).

## What was checked

<!-- Source: Base (original, modified): V3 closing note ("Not run; read-only review") kept, directory-risk sentence replaced per Change #5 -->
Three reviewer cards (analyzer, qa, refactorer) were debated over two rounds plus an invariant probe, with 100 percent convergence on 12 of 12 points. Every call, argument, refusal reason and end state in Task 1 and Task 2 was compared to the helper source (`handoff.py`, `approval_record.py`, `atomic.py`) and the contract text (`WORKER-CONTRACT.md` lines 425-435), and the plan was compared to `source.md` for coverage of the four required items. All file:line citations in this card were re-read in the merge step; cites to `handoff.py` 155-210, 357-389 and 429-438, which were not re-read there, were dropped (see merge-log.md). Nothing was run: no test, no command from the plan, and no live Orca call. This establishes plan adequacy, not implementation success. The C-006 same-directory note is not carried: its own advocate withdrew it and the other two advocates agreed.
