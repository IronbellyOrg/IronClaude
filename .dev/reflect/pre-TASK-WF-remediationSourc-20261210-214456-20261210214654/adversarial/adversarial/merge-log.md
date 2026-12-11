# Merge Log

## Metadata

- Base: Variant 1 (analyzer, Sonnet self-reported, reviewer t5a-1), `adversarial/variant-1-original.md`, final score 0.795 (base-selection.md)
- Incorporated: Variant 2 (qa, reviewer t5b-1, identity unverified), invariant-probe.md (INV-001, INV-003, INV-006, INV-009), debate-transcript.md (A-001, A-003, plan:81 correction)
- Executor: merge-executor (Step 5, sc:adversarial Mode A)
- Plan: `adversarial/refactor-plan.md` (10 changes, auto-approved 2026-12-10T22:21:00Z)
- Changes applied: 10 of 10
- Status: SUCCESS (debate status carried forward unchanged: BLOCKED_BY_INVARIANTS on INV-001 and INV-009, both carried into the card as findings F1 and F10, acknowledged, not resolved)
- Output: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-214456-20261210214654/adversarial/merged-output.md`
- Timestamp: 2026-12-10T22:24:29Z

## Changes Applied

### Change 1: F1 cause replaced with the `assigneeHandle` mechanism

- Status: APPLIED
- Before: "In production `JOIN_PATH = "B"` (classify.py `:42`). In `_join_path_b` (`:758-777`) a transcript whose tail is cut is never joined: it goes to `j.left[idx]` and the Orca row gets no tail."
- After: Orca joins on the terminal handle `assigneeHandle` (probes.py:581 at integration), so the session-id join (classify.py:816-825) does not match workers; in the handle join a cut-tail transcript goes to `j.left[idx]` and returns (classify.py:768-777, :826-831). Rest of the base mechanism kept (probes.py:949, loop :1068, `and not stale`, path-A/forced-flag test). Added the A-001 sentence: the path-B test stays required under either option.
- Provenance: `<!-- Source: Base (modified, V1:25) ... Variant 2 F1 steps 2-3 (V2:24-25), Change 1 ... debate A-001 -->`
- Validation: "JOIN_PATH" no longer appears in the card; block F1 cites probes.py 579-581 with the `assigneeHandle` quote, which resolves in this checkout (line 579).

### Change 2: F1 reframed as a source scope decision, CRITICAL and blocking

- Status: APPLIED
- Before: title "F1 (Blocking, Decision): 'Orca-joined rows are never excluded as stale' is false in production."
- After: title "F1 (Blocking, Decision, CRITICAL): the source's scope and its 'Orca-joined rows stay strict' rule do not describe the same set of sessions." Opening cites source.md:3 against :11 and :19, and states plan:21 and plan:54 are literally true but miss the source.md:3 outcome. Block keeps `CRITICAL`, `blocking: true`, `contradiction`.
- Provenance: same F1 Source tag, "title and opening from Variant 2 F1 rationale (V2:27), Change 2"
- Validation: "is false in production" absent from the card; block F1 severity and category confirmed by the validator script.

### Change 3: INV-001 folded into F1; remedy becomes an owner choice with the live result

- Status: APPLIED
- Before: base recommended option (a) or (b) and asked to "check from the recheck run whether `13857fc3` and `300123bf` are in `joins.left`".
- After: a separate "F1 remedy, with the live result" block: live data (16 `orca:` rows unjoined, 387 could-not-join rows, `joins.left` empty); option (a) vacuous live; option (b) the only one matching live data; tab-map guard does not help (`13857fc3` vs `300123bf`); A-003 owner statement; "The owner must choose (a) or (b) before Task 3 runs." Block F1 replaced with the planned claim, refs INF-001/012/022/039 and 8 citations.
- Provenance: `<!-- Source: invariant-probe.md INV-001 and orchestrator spot-check (replaces base remedy, V1:25), Change 3; owner statement from debate A-003 -->`
- Validation: option (a) is not presented as sufficient anywhere; F1 has exactly 8 citations (limit 8); claim 279 characters. The A-003 reference to `merged-output.md:63` was written as "(the Amendment, merged-output.md:63)" so it is not read as this card; it is the troubleshoot design's merged output, as in base F8.

### Change 4: "never relayed again" corrected

- Status: APPLIED
- Before: "is never relayed again" (F1 body) and "A row closed as `coverage_excluded` is never relayed again, even if the session later rejoins." (Risks item 2).
- After: in both places "is not relayed again while the ask stays outside the tail (plan:81 reopens the row only when the ask is seen again)".
- Provenance: F1 Source tag ("Change 4") and Risks Source tag ("item 2 corrected per debate (plan:81), Change 4")
- Validation: "never relayed again" absent from the card; plan:81 confirmed to say a `coverage_excluded` row seen again becomes `pending`.

### Change 5: F9 rollout limit (MINOR) appended

- Status: APPLIED
- Before: absent.
- After: F9 body and block entry as planned; refs []; citations source.md 13 and plan 15. Variant 2's coverage.yaml citation dropped, per plan.
- Provenance: `<!-- Source: Variant 2, F2 (V2:19, V2:44), Change 5 -->`
- Validation: claim 191 characters; source.md:13 holds the rollout sentence; plan:15 is the Goal.

### Change 6: F10 (INV-009, MAJOR, non-blocking) appended

- Status: APPLIED
- Before: absent.
- After: F10 body naming G0, G1 and the 4 MiB falsifier (`5aea13b8`, `9615084a`); block entry with refs INF-001, INF-014 and 3 citations (plan 15, source.md 3, source.md 13).
- Provenance: `<!-- Source: invariant-probe.md INV-009, Change 6 -->`
- Validation: claim 285 characters; relay.py:51 and asks/commands.py:50-52 appear in body text only, marked "at integration", not in the block.

### Change 7: F11 (INV-003, MAJOR, non-blocking) appended; Risks item 3 pointer

- Status: APPLIED
- Before: absent; Risks item 3 "A shorter `--window` widens the exclusion."
- After: F11 body and block entry (refs INF-001/003/015, 5 citations including commands.py 39 quote `DEFAULT_WINDOW = "6h"`); Risks item 3 gains "See F11: the default window is 6 h."
- Provenance: `<!-- Source: invariant-probe.md INV-003, Change 7 -->`; Risks Source tag names Changes 7 and 10
- Validation: claim 230 characters; quote found at `src/superclaude/cli/sweep/commands.py:39` in this checkout.

### Change 8: F12 (INV-006, MAJOR, non-blocking) appended

- Status: APPLIED
- Before: absent.
- After: F12 body and block entry (category `other`, refs INF-005/047, 4 citations including store.py 135-145 quote `row["resolution"] = "reply_observed"`).
- Provenance: `<!-- Source: invariant-probe.md INV-006, Change 8 -->`
- Validation: claim 249 characters; quote found at store.py:143 within 135-145.

### Change 9: F2-F8 carried over verbatim

- Status: APPLIED
- Before/After: unchanged body text (V1:27-39) and block lines (V1:51-57).
- Provenance: `<!-- Source: Base (original, V1:27) -->` and `<!-- Source: Base (original, V1:29-39) -->`; "What I checked" section tagged Base original (V1:12-21)
- Validation: the validator script compared block lines F2-F8 byte for byte with the base block: identical.

### Change 10: header and Risks updated

- Status: APPLIED
- Before: "**Verdict: FAIL, one blocking finding.** The other findings are MAJOR or MINOR and non-blocking."
- After: "Verdict: FAIL, one blocking finding (F1, an owner scope decision). F2 and F10-F12 are MAJOR and non-blocking; F3-F9 are MINOR." plus the note "Unaddressed invariants from the merge debate: INV-001 (folded into F1) and INV-009 (F10)." Risks item 3 pointer added (shared with Change 7).
- Provenance: `<!-- Source: Base (modified, V1:10), Change 10 -->`
- Validation: verdict line starts with "Verdict:" (no bold, as the output contract requires); its severity summary matches the block.

### Structural adjustments required by the output contract (not plan changes)

- Header lines: `persona`, `model_class`, `model` rewritten as merged values; provenance comments (Provenance, Base, Merge date) added under them; H1 retitled "merged card".
- Base trailing reviewer note (V1:62) moved into a new `## Reviewer notes` section before `## Findings block`, so the card ends with the block and the `reviewer_model_self_report` line. The note also records the plan's line-number convention (plan:19; probes.py 579-581 covers both trees). Base self-report line (V1:60) replaced by the required merged line.
- The block's Source tag sits above the `## Findings block` heading so the heading is followed directly by the fence.

## Post-Merge Validation

### Structural integrity

- H1, then H2 in order: What I checked and found correct, Findings, Risks the plan does not fix, Reviewer notes, Findings block. No skipped levels, no orphans.
- Card ends with `## Findings block`, one fence labelled `findings-v2`, then the `reviewer_model_self_report` line. 14 `<!-- Source: ... -->` tags, one per section or significant block.
- Result: PASS.

### Internal references

- Findings block: 12 lines, all parse as JSON; ids F1-F12 contiguous and identical to the body headings F1-F12.
- Exactly one `blocking: true` (F1); no MINOR is blocking; severities and categories are in the allowed sets; every `lens` is `reflect-pre`.
- Every finding has 1-8 citations (F1 8, F2 2, F3 2, F4 2, F5 2, F6 2, F7 1, F8 2, F9 2, F10 3, F11 5, F12 4), role `plan` or `spec`, repo-relative paths that exist, line ranges within each file's length, and every `quote` found inside its cited range in this checkout.
- Every claim is at most 300 characters (largest F10 at 285).
- Every INF id in `refs` (new: INF-001, 003, 005, 012, 014, 015, 022, 039, 047) exists in `../artifacts/inf-rows.yaml`.
- Verdict line and the invariant note agree with the block (F1 blocking; F2, F10-F12 MAJOR; F3-F9 MINOR).
- Result: PASS.

### New-contradiction rescan

- Removed phrases absent: `JOIN_PATH`, "is false in production", "never relayed again"; no block citation to relay.py:51 or asks/commands.py:50-52.
- F1 body vs remedy: option (a) is described as vacuous live and is not presented as sufficient; the path-B test sentence ("required under either option") is consistent with both options.
- F1 and Risks item 2 use the same plan:81 wording.
- F9 and F10 agree: F10's G0 names the F9 rollout limit.
- F11 and Risks item 3 agree (6 h default).
- "What I checked" says `check()` returns 1 in the S9 test; F10 and F12 concern live data, not the unit test, so no conflict.
- "Resolution consumers ... none outside store.py" (checked list) and F7 (Grep hits unrelated modules) are both base text and consistent: F7 asks for the judgment to be recorded.
- Result: no new contradictions found.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 10 | 10 | 0 | 0 |

Merged card: 12 findings (1 CRITICAL blocking: F1; 4 MAJOR non-blocking: F2, F10, F11, F12; 7 MINOR: F3-F9). Unaddressed invariants INV-001 (in F1) and INV-009 (F10) are carried as findings, not resolved. No escalation to the orchestrator needed.
