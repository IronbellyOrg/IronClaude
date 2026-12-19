# Round 2 rebuttal: advocate for Variant 1 (analyzer, sonnet)

Base: /home/coder/workspaces/worktrees/IronClaude/issue-788. Files Read this round: the three cards, diff-analysis.md, the three Round 1 statements, the plan (PLAN), source.md (SRC), the three reviewer briefs (BR1-3, beside the adversarial folder in reviewer-briefs/), src/superclaude/cli/issue_pipeline/handoff.py 413-442 and 470-650 (HO), approval_record.py 78-132 (AR). No command run, no repo file edited.

## Response to criticisms

1. **V2 on C-002 ("around" makes F2 too categorical): partly conceded.** SRC:18 says "around lines 523-549". HO:523 opens the section and HO:534-545 is `create_start_intent`, so that half is covered. But `write_dispatch_pointer` is HO:548-578, so the range holds 2 of its 31 lines and stops 29 lines before the body the Task 2 test depends on (pointer content, `pointer-conflict`). "Around" does not stretch that far, so F2 is accurate. "Wrong citation" is too strong though; "range ends before the pointer body" is what the evidence supports. It stays a Note, and V1 itself said the plan does not rely on it. V2 won this point by saying nothing, which is not the same as having checked: BR2:50 put SRC:18 in front of V2 and it raised nothing.
2. **V2 and V3 on C-003 ("authorized expansion" is an unneeded inference): conceded on the label, not on the finding.** No document names an authorizer. PLAN:15 says "One new test file", which matches SRC:11's "one fault test" if the unit is the file. The better class is "no deviation (decomposition of the two clauses SRC:11 says the test must show)". Also, F3 was not found from nothing: BR1:12 already listed the one-vs-two gap as a "possible scope note". V1 added the classification and the conclusion (not drift), nothing more. I would reword F3 to "no deviation" in the merge.
3. **V2 on S-002 / V3 on `deviations: 0` vs F3: my Round 1 counter is withdrawn.** It rested on F3 being a real deviation, which I just conceded it is not. V2's `deviations: 0` is then correct.
4. **V3 on C-001 (V3 is the more complete account): conceded again.** V3 states that the `intent-exists` path (HO:639-641) runs only when `doc["state"] != target`, so a same-state mark never reaches it (HO:479-481 refuses first, HO:625 guards the call). V1 F1 is right on reason and fix but silent on that. I also note BR1:11 already gave V1 the `execution-key-misplaced` reason, so V1's F1 confirmed a seeded fact; V3's mechanism text was not seeded (BR3:80-99 shows only `_check_move`).
5. **V3's advocate on C-007: held.** WORKER-CONTRACT.md:429 (skip H5 to H8 on recovery) is real, but BR1:13 seeded it too. V1 gave it the right grade (not a defect). I do not claim more than that.

## Updated assessment

- **V2:** stronger than I credited on S-002. Its counts come from a coverage-lens brief (BR2:20-22 already carries coverage_pct_union 0.7500, so counts are the lens's native output). Still weakest on X-001: HO:479-481 shows the second `mark` is refused before the intent guard, so "would fail if the guards allowed another reservation" overstates what that line tests.
- **V3:** unchanged lead on C-001 and X-001. Weaker on C-006 than I said in Round 1 (see New evidence).
- **V1:** my own card's strengths are cited accuracy (F1, F2 correct against HO) and the C-007 note; the "no step passes vacuously" summary is loose beside F1, as Round 1 admitted. F3's label is the one thing I would change.

## New evidence

1. **Brief seeding.** BR1:11-13 already contained V1's F1 reason, the one-vs-two scope note and the H4 note. BR3:11-13 seeded the helper dependency and the "counts `adoption-*.json`" limit; BR2:17 seeded INF-003. So several diff points are cards echoing their brief. That weakens every "only V1 raised it" argument, mine included, and it means C-003 and C-007 say little about reviewer quality.
2. **S-001 premise is slightly wrong.** diff-analysis.md:17 says V2 has no trailing note, but variant-2-original.md:18 ends with `note:` ("no commands or tests were run..."). All three cards end with a note. The real layout differences are V2's counts and V2's plan-only cites in `checked`.
3. **C-006 mechanism does not hold.** `ho.create` makes `base/handoff` (HO:429-430) and writes `<hid>.json` there (HO:438); `ar.init_dir(dir)` makes `dir/lock` (AR:90-91) and `_adoption_path` is `dir/adoption-<issue>-<stage>.json` (AR:126-129). If both use `tmp_path`, the adoption row and `lock` sit in `tmp_path` and handoff files in `tmp_path/handoff`. A glob for `adoption-*.json` in the approvals directory counts the same in either layout, so sharing the base does not make PLAN:39 prove less. A whole-directory listing assertion would fail loudly (a `handoff/` entry), not weaken silently. V3's note is a hardening wish at most, and V3's own advocate conceded the listing case. The glob limit V3 may have meant was already known to BR3:13 and applies in both layouts. I did not read `read_all`, so I say nothing about a case where the approvals directory is `handoff/` itself.
4. **A-001 and A-002 are unchanged** from Round 1 (ACCEPT; QUALIFY: "likely green, unverified").

## Points still contested

| Point | Winner variant | Confidence |
|---|---|---|
| S-001 | V1 (tie with V3; no basis to separate them, V2's counts are not a layout win) | 50 |
| S-002 | V2 | 65 |
| C-002 | V1 | 65 |
| C-003 | V1 (as a surfaced note, reworded to "no deviation"; V3 is a close second) | 55 |
| C-006 | V2 (no finding warranted; V3's mechanism not shown) | 58 |
