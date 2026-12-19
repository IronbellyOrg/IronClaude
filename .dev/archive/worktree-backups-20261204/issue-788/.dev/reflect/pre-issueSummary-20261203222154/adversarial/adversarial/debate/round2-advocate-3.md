# Round 2 rebuttal: advocate for Variant 3 (refactorer, opus)

Base: /home/coder/workspaces/worktrees/IronClaude/issue-788. Read this round: the three cards, diff-analysis.md, round1-advocate-3.md, round2-advocate-1.md, round2-advocate-2.md, the plan lines 26-50 (PLAN), source.md (SRC), reviewer-briefs/reviewer-3.md:1-20 (BR3), handoff.py 270-299 and 413-442 (HO), approval_record.py 80-131 (AR). No command run; no repo file edited except this rebuttal.

## Response to criticisms

1. **S-001 (layout): premise correction accepted, my V3 lean withdrawn to a tie.** variant-2-original.md:18 ends with `note:`, so all three cards close with a note. The remaining layout difference is evidence density: V1's `held` list (variant-1-original.md:32-42) and V3's `sound` list (variant-3-original.md:26-34) both cite code on nearly every item; V2's `checked` list cites plan lines only (variant-2-original.md:11-14). V1's list also names H7 (variant-1-original.md:41), which V3 left out, as I conceded in Round 1. That is enough to put V1 level with V3 or slightly ahead; I no longer claim S-001 for V3. V2's compact layout is not worse to read, but it carries less checkable evidence, so I do not move to V2.
2. **S-002 (verdict block counts): conceded to V2.** My Round 1 reduced confidence rested on `deviations: 0` contradicting V1's "authorized expansion". V1 has withdrawn that label (round2-advocate-1.md:8-9), so the contradiction is gone. One reservation stands: `spec_units_audited: 4` and `fully_covered: 4` (variant-2-original.md:15-16) name no units and cite nothing, so a script can check the arithmetic but not the audit. V2's own advocate agrees the fields need labels (round2-advocate-2.md:14).
3. **C-002 (cheatsheet cite): V1 keeps it, at lower confidence.** SRC:18 says "around lines 523-549"; V1's own card puts `write_dispatch_pointer` at 548-578 (variant-1-original.md:21), and V3's sound list cites the same 548-578 range (variant-3-original.md:29), so V3 had the evidence and did not report it. V2's "around" defence (round2-advocate-2.md:16) is fair for locating the section, and V1 itself now calls it "range ends before the pointer body". It is still a true statement only V1 made, about the source rather than the plan, and nothing in PLAN depends on it. V1 wins, Low impact.
4. **C-003 (one test versus two): the dispute now favours the V2/V3 reading, not V1.** V1 conceded "authorized expansion" should become "no deviation" (round2-advocate-1.md:8). SRC:11 names two things the test "must show" (no second start; recovery through the adoption row and the pointer), PLAN:30 and PLAN:49 give one function to each, in one file. That is the classification V3 gave in its sound list ("scope stays within the spec (source.md:11)", variant-3-original.md:34) and V2 gave as `deviations: 0`. I withdraw Round 1 Concession 2 and Weakness 6. Between V2 and V3 there is no substantive gap; V2 records it in the taxonomy's own field, V3 cites the exact span. I call it a tie and give V2 the edge only for the explicit field.
5. **C-006 (shared directory): conceded; V3's note does not hold as written.** `ho.create` writes into `issue_dir/handoff` (HO:429-430, 438); `ar.init_dir` puts `lock` in the directory it is given (AR:90-95) and the adoption row is `<dir>/adoption-<issue>-<stage>.json` (AR:126-129). With both pointed at `tmp_path`, the two stores stay in different folders, and PLAN:39's "exactly one `adoption-*.json` besides `lock`" counts the same as with separate folders. A strict listing of the approvals folder would fail loudly on the extra `handoff` entry, not weaken. The glob's real limit (it only sees `adoption-*` names) was seeded at BR3:13 and applies in every layout, so it is not a same-directory effect. V3's sentence "the file-count checks still pass but the no-second-store check proves less" (variant-3-original.md:35) is not shown. I also checked the case V1 left open (round2-advocate-1.md:23): if the approvals folder were `handoff/` itself, `read_all` would treat the adoption row as a handoff record (HO:292-294) and refuse it (HO:271-273), so any later `read_all`, for example the one inside `ho.create` (HO:434), fails loudly. No layout weakens the check silently.

## Updated assessment

- **V3:** keeps the lead on C-001 and X-001 (the second mark is refused by the same-state branch before the intent guard; neither other advocate disputes this, round2-advocate-1.md:10, round2-advocate-2.md:22) and on C-004 (helper placement). Loses C-006 entirely: U-003 should be dropped from the merge, not merged as a Medium contribution. Its C-003 sound-list line turns out to be the correct classification.
- **V1:** stronger than I credited on S-001 (code-cited held list, includes H7) and still the only card with C-002 and C-007. Its F3 survives only if reworded to "no deviation".
- **V2:** better than I credited on S-002, C-003 and C-006, where its silence or its count was right. Still weakest on X-001: "would fail if the guards allowed another reservation" (variant-2-original.md:11) is untrue for the start-intent guard, which the second mark never reaches.

## New evidence

1. HO:271-273 plus HO:292-294 close the one shared-directory layout not yet examined (approvals folder equal to `handoff/`): it fails loudly, it does not weaken PLAN:39. This removes the last support for C-006.
2. SRC:11's two "must show" clauses map one-to-one onto PLAN:30 and PLAN:49, which is the fact that settles C-003 as "no deviation" rather than an expansion.
3. variant-1-original.md:32-42 versus variant-3-original.md:26-34: both lists are code-cited, so S-001 cannot be decided on citation density between V1 and V3.

## Final per-point verdicts

| Point | winner variant | confidence 50-100 |
|---|---|---:|
| S-001 | V1 (tie with V3; V2 cites plan lines only) | 52 |
| S-002 | V2 (counts need named units) | 72 |
| C-002 | V1 (true, source-side, Low impact) | 62 |
| C-003 | V2 (tie with V3 on substance: no deviation) | 60 |
| C-006 | V2 (no finding warranted; V3 note withdrawn) | 80 |
