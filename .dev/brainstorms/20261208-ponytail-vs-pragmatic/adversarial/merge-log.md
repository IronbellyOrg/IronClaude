# Merge Execution Log

## Metadata

- Base: Variant 2 (Option B: turn Ponytail off, keep Pragmatic), `adversarial/variant-2-original.md`
- Executor: merge-executor agent
- Plan: `adversarial/refactor-plan.md` (9 planned changes)
- Output: `merged-recommendation.md` (one folder up from this log)
- Changes applied: 9 of 9
- Status: success (the merge ran in full). The debate status stays `partial` (convergence 69% against 80%), and the merged document says so in its Verdict.
- Timestamp: 2026-12-08T18:47:11Z
- Fact correction applied: facts.md F5 word count is 5,521 by `wc -w` (the 5,458 in facts.md came from another tokenizer). The corrected figure is used in the section "Where the real cost is". Bytes (34,310) are unchanged.

## Changes Applied

### Change 1: Replace R-2 with the verified overlap numbers
- Status: Applied
- Source: Variant 1, "Overlap (R-2)"; facts.md F7, F8
- Target: Base section "Overlap (R-2)" (replaced); also the Position sentence "Ponytail repeats them" (consistency edit, X-017)
- Before: "See F7 and F8: the ladder block is 3,260 B (815 tokens) and is the duplicate." Position: "Ponytail repeats them."
- After: Two numbers stated apart (12 of 16 rule lines by meaning, 2 to 4% by words, F8). The ladder block named with its size (lines 152 to 185, 505 words, 3,260 B, about 815 tokens, 9.5% of the file, F7). A list of what each option removes, saying the 815-token block stays under Option B. Position now says Ponytail says 12 of its 16 rule lines again.
- Provenance tag: `Source: Variant 1 "Overlap (R-2)" with facts.md F7, F8 - replaces the base section per Change #1`; Position tag: `Base (original, modified)`
- Validation: all figures match F7 and F8. The old claim that the 815-token block is the duplicate under Option B is gone (X-010).

### Change 2: Correct the cost section
- Status: Applied
- Source: Variant 2 advocate concession (map lever); Variant 1 "Cost (R-1)"; facts.md F1, F2
- Target: Base section "Cost (R-1)" (replaced); Evidence bullet 2 (consistency edit)
- Before: "Saves about 730 tokens per subagent start and about 1,260 per session start, at every level ..." with no split of the map.
- After: An estimate label (bytes divided by 4, A-002), a four-row table (item, tokens, what switches it off), the statement that only 730 depends on the on/off decision and the 530-token map has its own switch `PONYTAIL_MAP=0` (F2, X-015), and the shares: about 8% per subagent (F6) and about 13% at session start (X-002). Evidence bullet 2 now says the 530-token map has its own switch.
- Provenance tag: `Base (original, modified) - replaced per Change #2 (X-015, X-002, A-002)`
- Validation: 730, 530, 1,260 (730 plus 530), 8,580, 9,310 match F1, F2, F5, F6. The 13% is 12.8% from X-002 in the debate transcript, computed from F1, F2, F5.

### Change 3: Add the largest cost lever
- Status: Applied
- Source: Variant 3, Position and Rollout step 2; facts.md F5, F6; `hooks.json:173`
- Target: new section "Where the real cost is", after Cost (inserted)
- Before: none
- After: Pragmatic injected whole into each subagent (about 8,580 tokens, about 12 times Ponytail's 730), presented as a separate optional follow-up that needs an owner decision, with the medium risk if acted on, the gross-figure caveat (C-014) and the caching caveat (A-001). No cut is recommended.
- Provenance tag: `Variant 3, Position and Rollout step 2, with facts.md F5, F6 - merged per Change #3`
- Validation: figures match F5 and F6. The "about 12 times" ratio comes from the plan (8,580 over 730 is 11.75).

### Change 4: Complete the Lost list
- Status: Applied
- Source: facts.md F9 and F11
- Target: Base section "Lost (R-3)" (appended)
- Before: map, levels, four skills, badge, `shortcut:` form
- After: Same list plus the required closing line and "comment only the why" (F9), and a short note on which of the two the owner might want kept: the closing line is the one that clashes with Pragmatic (F11), so losing it is intended; "comment only the why" clashes with nothing.
- Provenance tag: `Base (original, modified) - list extended per Change #4 (X-016)`
- Validation: both items appear in F9. The F11 description matches.

### Change 5: Answer the lite-versus-full question
- Status: Applied
- Source: Variant 1 "Cost (R-1)"; facts.md F1, F4, F12, "Lite versus full, answer"
- Target: Base section "Cost (R-1)" (sub-block "Lite versus full" inserted)
- Before: "The lite-versus-full question stops mattering." with no answer.
- After: Three lines: tokens sent (2,916 B against 2,861 B, lite about 14 tokens longer), behaviour (one table row, quoted), what is measured (full only, -45% output tokens and -26% cost, no output style). The saving of lite and the extra saving of full over lite are labelled UNVERIFIED.
- Provenance tag: `Variant 1 "Cost (R-1)" with facts.md F1, F4, F12 ... - merged per Change #5 (C-005)`
- Validation: all numbers match F1 and F12. The estimate stays labelled UNVERIFIED.

### Change 6: Keep the benchmark caveat in the risk section
- Status: Applied
- Source: Variant 1 evidence bullets; facts.md F12, F13
- Target: Base section "Risk and check (R-4)" (appended paragraph)
- Before: Evidence bullets carried the no-output-style and GPT warnings only.
- After: One paragraph: Opus 5.5, headless code tasks, full level, no output style (F12); lite not measured; GPT-class cost went up 26% and 39% (F13); two models only, so a reason to check (X-020); A-003 rejected by all four advocates and A-010 by three of four.
- Provenance tag: `Variant 1 evidence bullets with facts.md F12, F13 - merged per Change #6 (X-005, A-003, A-010)`
- Validation: 26%, 39%, the model names and the advocate counts match F13 and the debate transcript, "Shared assumption responses" (A-010: V1, V2, V3 reject, V4 qualifies).

### Change 7: Add the do-nothing control to the check
- Status: Applied
- Source: Variant 1 "Risk and check (R-4)"
- Target: Base section "Risk and check (R-4)" (extended)
- Before: "run the same three small coding tasks with and without Ponytail on the models you use and compare lines of code and output tokens." No control, no pass condition.
- After: The same check with Ponytail on named as the control (lite plus Pragmatic, F4), GPT-class models included (F13), a pass condition (within an agreed margin on lines of code and output tokens, and no fewer verified risks), the margin left as an owner decision, and Variant 1's ten-reply count as a second cheap check on F11.
- Provenance tag: `Variant 1 "Risk and check (R-4)" (do-nothing control) - merged per Change #7 (U-001, S-007)`
- Validation: no margin figure was invented. The Verdict's next action points to this check.

### Change 8: Note Variant 4 as the fallback if Ponytail stays
- Status: Applied
- Source: Variant 4, Position, Cost, Lost, Risk; U-012, S-011; the Variant 4 advocate's amendment in `adversarial/round1-v4-advocate.md`
- Target: new section "If Ponytail stays: the ladder cut", placed before Rollout (inserted)
- Before: none
- After: Three lines marked not recommended now: what the cut is (lines 152 to 185, 815 tokens, the stub of about 60 words and about 90 tokens, net about 725), why not now (dependence on an optional plugin, no ladder if a user opts out, "no larger than option B" wrong per subagent: 815 against 730, closing-line clash stays), and when to revisit.
- Provenance tag: `Variant 4, Position, Cost, Lost and Risk and check, with ... Variant 4 advocate amendment - merged per Change #8 (U-012, S-011, X-006)`
- Validation: 815, 730, 1,260, 60 words, 90 tokens and 725 match F7, F1, F2 and the advocate file. The 85-token gap is 815 minus 730 (also stated in X-006).

### Change 9: Add a decision section that states the verdict with its limits
- Status: Applied
- Source: `adversarial/base-selection.md` "Selected Base"; `adversarial/debate-transcript.md` "Convergence Assessment"
- Target: new first section "Verdict" (inserted)
- Before: none
- After: Four parts: the answer (Option B, moderate confidence, check first), why the confidence is moderate (0.787 against 0.721, 16 debate points won, 69% against 80%, A-003 rejected by all four, the benchmark does not transfer), the next action (the Change 7 check, margin an owner decision), and one line per answer (Options A to D, plus the map-off lever from Change 2).
- Provenance tag: `Variant 2 base, new section merged per Change #9`
- Validation: 0.787, 0.721, 6.6, 16 against 8, 8 and 6, 41 of 59 and 69% against 80% match base-selection.md and the transcript.

Consistency edits outside the nine named targets (each follows from a planned change, none adds a decision): the ladder is explained in plain words in Position (from F7); the four options are named once at the top of the Verdict so later sections can use the letters; Evidence bullet 1 says "for those 12" (Change 1); the last Cost bullet adds "vendor-measured" and "at the full level" (X-005, F12); the Verdict's "map off only" line comes from the Change 2 map lever (F2).

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1, ten H2, H3 only under "Verdict" and "Cost (R-1)". No level gaps (checked with a grep of all heading lines).
- Section ordering: PASS. Verdict, Position, Evidence, Cost (with Lite versus full), Where the real cost is, Overlap, Lost, Risk and check, If Ponytail stays, Rollout, as the task required.
- Flow: PASS. The Verdict names the options and points forward to the check; each later section answers one question. One note: Rollout is unconditional (base text), while the Verdict says to run the check first. This is a reading order, not a contradiction.
- Provenance: PASS. One header comment plus 13 `Source:` tags (every H2 section, the Lite versus full block, and the two extra blocks in Risk and check). No placeholder is left.

### Internal References
- Total: 39 references checked (14 distinct F-numbers, F1 to F14; 20 distinct A-, C-, S-, U- and X- ids; 5 section-name pointers: "Risk and check" three times, "Lost" once, "If Ponytail stays" once)
- Resolved: all. F1 to F14 each exist as a row in facts.md. The 20 diff-analysis ids (A-001, A-002, A-003, A-008, A-010, C-005, C-014, S-007, S-011, U-001, U-012, X-002, X-005, X-006, X-009, X-010, X-015, X-016, X-017, X-020) each exist as a row in `adversarial/diff-analysis.md`. The section names match real headings.
- Broken: 0
- Numeric claims: every figure was checked against facts.md, base-selection.md, the debate transcript or the Variant 4 advocate file (730, 1,260, 530, 8,580, 9,310, 815, 3,260 B, 505 words, lines 152 to 185, 9.5%, 12 of 16, 2 to 4%, -45%, -26%, 26%, 39%, 2,916 B, 2,861 B, 14 tokens, 34,310 B, 252 lines, 5,521 words, 0.787, 0.721, 6.6, 16, 8, 8, 6, 69%, 80%, 41 of 59, 60 words, 90, 725, 85). No unsourced figure. The 5,458 appears only as the corrected value.
- Dash check: PASS. A byte-level grep for the em dash and en dash characters in the merged document returned no match.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Position against Overlap: consistent. Both say 12 of 16 lines overlap by meaning, and Overlap says the 815-token block stays under Option B, so "Ponytail repeats them" no longer overstates.
- Cost against Evidence: consistent. Both put 730 per subagent and 1,260 per session start, and both say the map is 530 with its own switch.
- Cost against Lost: consistent. The map is listed as lost when Ponytail is off, and Cost says it can also be switched off alone.
- Verdict against Where the real cost is: consistent. Option C's 8,580 is called gross in both places.
- Verdict against If Ponytail stays: Option D is 815 per injection in the Verdict and 815 gross, about 725 net with the stub, in the fallback section. The Verdict line states the gross figure, and the section gives both.
- Inherited from the base, not introduced: Position says "the one file that the rest of IronClaude depends on (F10)", while F10 says "at least 19 files name the style". The Verdict words it as "name ... and the sweep protocol and some tests rely on it" (A-009). Position was left as the base wrote it.
- Residual open items (kept visible by design): the check has no pass margin (owner decision); the lite saving is UNVERIFIED; the extrapolation from two GPT models is untested (X-020).

## Summary

- Planned: 9
- Applied: 9
- Failed: 0
- Skipped: 0
- Validation: PASS
