### Variant A Advocate (opus:scribe)

**Position**: Variant A should be the base of the merge. It is the only variant that keeps every write inside the limit the owner has now set (owner facts 2 and 3). It keeps a decision record for each sub-issue (gate P, the recording rule, close rule (c)), and it has no contradiction that makes its parent impossible to close. Its known defects (X-003, X-005, X-010, X-006) are local, and owner facts 1 and 2 already settle the first two.

**Effect of the owner facts of 2026-12-01 on A, stated first so the record is clear**
- Fact 1 (921 Full parent, 921 Standard children, rule-10 route) settles A's card D1 as "new parent" (D1-a). The card leaves the set and becomes an Owner answer row in the settled table. That removes X-003 for A.
- Fact 2 (move #550, no body edit, no comment) settles card D11 as "move yes, scoping comment no". A's D11-a included "post a scoping comment", so that half is dropped. X-005 goes away: #549 has no child left once #550 moves.
- Fact 3 authorizes the comments on #549, #520 and #487 and closes only what the brainstorm finds fully superseded. A's draft comments ("Comments to post", bullets for #549, #520, #487) are exactly that set, and A already says "On #550: none".

**Steelman of Variant B**: B's best argument is causal. Its RC1 to RC5 table explains why the old issues cannot be claimed, so each shape choice has a reason a reader can check (U-009). Its new-parent reason comes from the template itself: 921 puts the cards in the first comment and #549 and #520 already have comments (921 lines 321-323; U-010). It runs the baseline first and stops if it is red (S1, U-012), which is the right instinct for a gate that no Task 1 report ran. Its conditional children (S9, S11; U-011) mean the parent never waits on a quality result. It is also more careful than A on two technical points: the tier file Fable entries and the golden hash fixture (S2, G2; X-019, U-014), and quality eval hygiene (re-grade the 44-defect set, fix the minimum detectable effect first; U-015). B is right on all of these, and A should adopt them.

**Steelman of Variant C**: C's best argument is a clean boundary. Its "Maintainability boundary" puts panel resolution, finding semantics, lifecycle, policy checks and telemetry definitions in the shared kernel and keeps the ground-truth defect set apart from a run ledger (U-019). That matches CC487 on telemetry (X-020), where A is silent and B arguably wrong. C also finds risks the others miss: the reflect reviewer cap of 3 against 7-wide designs (U-020) and the #487 spec living only on a branch (U-021). Its close rule asks for rollback instructions that match the shipped paths (U-022). C names its own assumptions as a risk (Risk 12).

**Key strengths claimed**
1. **Only variant inside the write limit.** A drafts comments for #549, #520 and #487 only and says "On #550: none in this restructure" (A, Disposition). B plans comments on #877, #733, #734, #878 (coordinator step 6; X-009). C rewrites #550 into Standard form and drafts comments for #550, #890, #489, #877 (X-008, C-010, C-011). Owner facts 2 and 3 now forbid all of those. This is the first item in the diff-analysis Summary.
2. **Parent shape recorded as a choice, not asserted.** A labelled it an Agent pick with options and kept CC520 5.A's counter-argument as D1-b (U-001; X-002 "Consistent"). B wrote "Decision: create a NEW parent issue" under a header that says every decision stays open (X-002, High). Now that the owner has answered, A's record converts cleanly to an Owner answer row; B's text needs correcting.
3. **The plan is a real deliverable with a checkable gate.** RP-3 must name a decision for each of the 11 port-list contracts, the OQ-7 owner and date, the cutover order, the 13-commit list, and quote each card answer with date and words; a missing answer stops RP-3 (gate P; U-006, rated High). That is what IR549 section 4 items 12 to 16 and CC549 section 5 ask for (X-022). B drops the plan (its D11) and decides no contract one by one; C has a plan but no checklist for it.
4. **A close rule that can be met and keeps decisions on record.** A's rule needs RP-1 to RP-12 closed or moved, RP-10 passing and every card answered or moot (C-028; U-003). C's rule needs a re-test no child performs (X-015, High) and restores the #549 worktree rule it rejected (X-016). B's rule lets S11 never exist.
5. **Audit trail built into every close.** The recording rule makes each closing sub-issue state the PR, the gate counts and commit, and the old items it closed by ID, or it is reopened (U-002). With the item-by-item mapping in the #549 and #520 comments, every old acceptance criterion has a pointer, which is SEED success criterion 4.
6. **Fixed order, honestly enforced.** One sub-issue at a time in table order, with a single named exception (RP-7 closed as moved on D5-b) (C-026; X-013 and X-014 "Consistent"). B lets a later row jump ahead (X-014); C runs S04 and S08 in parallel against its own item 2 (X-013).
7. **Correct claim command.** `/sc:issue --claim <N>`, flag form marked UNVERIFIED, matches `~/.claude/commands/sc/issue.md` (X-011). B adds a `--repo` flag the command does not document.
8. **Lost-work protection early.** A forces the fate of the 13 `shadow-runs` commits into the plan before the reflect engine is built (RP-3; U-008; Risk 8), not only at closeout as C does (C-018).
9. **Entry-point document first.** RP-1 matches CC549 section 3 item 3 and CC520 section 3 item 4, which say it documents what exists today and can start now (X-021). Its glossary of four "ledger" meanings (U-004) prevents wrong-file edits in every later body.

**Weaknesses identified in Variant B**
1. Names `/sc:issue --create` as the creation route (X-012, A-006). The 921 judge notes rule it out (921 lines 945, 996), and owner fact 1 now names the rule-10 route. High.
2. Off-list comments on #877, #733, #734, #878 with no card (X-009). Owner fact 3 forbids them. High.
3. "Decision:" label on an agent pick (X-002), and cards D6 and D11 that "block parent creation" but live in the parent's own first comment (X-003). High.
4. No unification plan: no OQ-7 owner and date, no per-contract decision for the 11 port-list items (X-022, High). The parent table cannot hold that content and still keep "Done when" inside the 20,000 characters closeout reads (921 judge review section 8).
5. Supersession comments only as the last step (coordinator step 7; X-023), so #549 and #520 carry no pointer for the whole programme, which invites claims from the old trackers.
6. Entry-point document last (S10; X-021); a lowest-open-row claim rule that skips the fixed order (X-014); an undocumented `--repo` flag (X-011); a title of ten sub-issues against eleven rows, one never created (X-025), against the seed rule that every sub-issue exists and is linked.

**Weaknesses identified in Variant C**
1. Rewrites #550's body and comments on #550, #890, #489, #877 (X-008, C-010, C-011). Owner fact 2 forbids any #550 body edit or comment; fact 3 forbids the others. High.
2. The parent cannot close: close rule item 4 needs a fold-in and re-test that S08 says it will not do and no other child owns (X-015, High). Item 4 also brings back the #549 worktree rule C itself rejected (X-016).
3. Gate G5 runs `superclaude review panel lint`, which does not exist at HEAD; `panel_lint.py` lives in `cli/reflect/` (X-018). A gate that checks nothing is worse than an honest UNVERIFIED.
4. Parallel S04 and S08 against "one child at a time" (X-013); S11 creates a standing worktree against its own D6 pick and the per-claim worktree in `issue.md` line 16 (X-007).
5. Only six cards: none on closing #549 and #520, the #487 relation, tasklist, or wonsol status (C-025). A quality checkpoint "passes when the owner accepts the record", which blurs pass and override (X-024).
6. Accuracy slips that hurt an audit trail: re-test gated on "card D1", which is the model card (X-017); escalation attributed to PRs #484 and #582 with no source (X-026); no `make verify-sync` gate (C-021).

**Concessions**
- X-003: putting D1 in the first comment of the parent it decides was circular. Owner fact 1 answers it; D1 becomes a settled row.
- X-005: A's D11-b path left #549 unclosable. Owner fact 2 removes that path. D11-a's "scoping comment" on #550 is dropped; RP-2's narrowed scope lives in the parent body only.
- X-010: "#890 linked from #550" needs a #550 write. Change it to "linked from the parent body only".
- X-006: the D10-b pick "create a unification worktree when RP-3 lands" conflicts with the per-claim worktree and A's own do-not-touch rule. Switch the pick to D10-a (no standing worktree; RP-12 records accounting only).
- A-006: A named no creation route. Adopt owner fact 1: copy the 921 template, fill the copy, `gh issue create --repo IronbellyOrg/IronClaude --body-file <copy>`.
- C-020 and U-012: A's first G-A run at RP-4 comes too late. Adopt B: record G-A on clean integration in RP-1 (read-only) before the plan; RP-4 still adds the `panel_lint` check.
- X-019 and U-014: RP-7 must also decide the `claude-fable-5-1` tier entries and update `panel-golden-packaged-tiers.json` in the same PR (B's G2).
- X-020: A is silent on the telemetry extension. Adopt C's placement in principle: the shared format stays in `review/telemetry.py`, and the #487 comment says `lab` extends it rather than defining its own.
- U-015 and U-016: adopt B's re-grade and minimum-detectable-effect rule in G-Q1, and record under A's parked item that the headless-Claude rule may also reach reflect runs (B D12).
- A-005: A enforces order by text only. Add GitHub blocked-by links between the new sub-issues at creation (new issues only; none on #550).

**Shared assumptions**
- A-001: QUALIFY: owner fact 2 presumes the move works, but the write form is still unsourced; check it read-only with `gh api` first and fall back to a parent-body link.
- A-002: QUALIFY: A never assumes green; it records first, and per the concession the first G-A record moves ahead of RP-3.
- A-003: QUALIFY: owner fact 3 authorizes closing only what the brainstorm finds fully superseded; A's item-by-item mapping is that finding and is posted before each close.
- A-004: QUALIFY: serial work is feasible only with the asking order; with D1 and D11 now answered, nine cards remain and only D4 and D2 block the plan.
- A-005: QUALIFY: `--claim` is the right command, but order needs blocked-by links between the new sub-issues, not text alone.
- A-006: QUALIFY: only the rule-10 route (copy, fill, `gh issue create --repo IronbellyOrg/IronClaude --body-file`) is valid; `/sc:issue --create` is ruled out.
- A-007: QUALIFY: holds only if RP-7 also covers the tier file Fable entries and the golden hash fixture in the same PR.
- A-008: QUALIFY: the hand-run rig stays the pick (D7-a), but each G-Q run first confirms the headless-Claude rule does not cover it.
- A-009: QUALIFY: this machine only; RP-12 asks the owner whether other machines hold old checkouts before declaring them finished.
- A-010: ACCEPT: A's claim check already re-runs `gh`, `git merge-base` and G-A on fresh integration each time.
- A-011: ACCEPT: as an Agent pick under open card D6 only; the owner decides any default change after G-Q1.
- A-012: QUALIFY: stoprule "maps in part" (`findings.md:554`); RP-5's round-trip test with a named refusal decides it, and D2-c is the fallback.
