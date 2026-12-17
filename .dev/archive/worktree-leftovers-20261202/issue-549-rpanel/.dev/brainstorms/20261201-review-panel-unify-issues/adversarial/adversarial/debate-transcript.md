# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential A then B then C) plus Round 2.5 invariant probe; Round 3 not run (depth standard)
- Convergence achieved: 96% (81 of 84 diff points; S 14, C 32, X 26, A 12)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (A = opus:scribe, B = sonnet:analyzer, C = haiku:architect)
- Owner facts given to every advocate (2026-12-01, through the coordinator): parent uses issue 921 Full and children 921 Standard via `gh issue create --repo IronbellyOrg/IronClaude --body-file`; #550 is moved under the new parent with no body edit or comment; writes only to 549, 520, 487 and new issues; each old issue gets a comment linking its replacement and is closed only if fully superseded.
- Omission check: every advocate answered A-001 to A-012 in Round 1 (no [OMISSION] flags).

## Round 1: Advocate Statements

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

### Variant B Advocate (sonnet:analyzer)

**Position**: B is the only variant that starts from why the three issues could not be claimed (RC1 to RC5) and lets those causes set the shape. That gives it a first step that proves the gates are green (S1), conditional children so the parent can always close, and gates that never wait on 487. B's real faults are narrow and fixable: loose wording, a few off-list comments, and the wrong creation route. The owner's three new answers fix most of them.

**Steelman of Variant A**: A is the best audit trail. It labels every claim Owner answer, Agent pick or Inference (How to read). Its plan sub-issue RP-3 has a gate P that must name a decision for each of the 11 port-list contracts, the OQ-7 owner and date, the cutover order and the 13-commit list (U-006). Its close rule needs every decision card answered or marked moot (U-003). Its claim check is a runnable block with expected output (U-005). It is the only variant that fully respected the GitHub write limit (X-008) by asking first (D11). It also puts the entry-point document first, as the reports suggest (X-021).

**Steelman of Variant C**: C has the best sense of what the shared kernel should own (U-019): resolution, finding meaning, lifecycle, policy and telemetry live in `cli/review/`, and the experiment rig only consumes them. Its telemetry call matches CC487 (X-020). It spots two real risks the others miss: reflect's 3-reviewer cap against 7-wide designs (U-020) and the 487 spec living only on a side branch (U-021). Its close rule carries rollback and docs (U-022), and every code child gets a full-suite gate G8 (U-024).

**Key strengths claimed**
1. Root causes drive the design (U-009). Each shape choice maps to evidence: RC2 (plan owed to two issues, 549-XC 1 row 2) leads to "parent body plus table is the plan" (D11). RC3 (two close rules, 549-XC 2 K9) leads to a feature close rule on the parent. A and C reach similar close rules but never say why.
2. The strongest reason for a new parent is in the template itself (U-010): 921 lines 321-323 require the cards as the first comment, and 549 and 520 already have comments. Owner answer 1 and the 550 move now confirm a new parent, so this reason stands and A's D1 card is moot (X-003).
3. Baseline first (U-012, C-020). S1 runs G-base before any plan work and stops everything if red. No Task 1 report ran tests (A-002). A records it at RP-4 after three docs children (C-020), so A's plan is written against an unverified suite. C never records it as one run.
4. Conditional children (U-011, C-024). S9 and S11 can be deferred or never created, so the parent can still close. C's close rule cannot be met because it demands a re-test that no child owns (X-015). A's RP-11 is always created, so A's rule (a) needs it closed even when nothing is proven.
5. Gate hygiene. The golden-hash rule for tier edits (U-014, G2), the `grep 'src/superclaude'` check for the stoprule port (U-017), and a bar plus minimum detectable effect fixed before any quality run (U-015, Q1). C's G5 runs `superclaude review panel lint --help`, which does not exist at HEAD (X-018). B names its panel_lint command UNVERIFIED instead of inventing one.
6. Honest unknowns. R12 and D9 flagged the GitHub write path and one-parent rule as unsourced (U-013, A-001) before the owner authorized the 550 move. B also adds D12 (the headless-Claude rule may stall reflect's own swarm runs, U-016), which A parks and C ignores (A-008).
7. A card set that fits the owner answers: D8 (may 549 and 520 be closed) matches owner fact 3, "close only if fully superseded". C has no close card (C-025, C-027).

**Weaknesses identified in Variant A**
1. D1 asks "which issue is the parent" in the first comment of the parent it would create (X-003). Owner answer 1 now settles a new parent, so D1-b and D1-c are dead options, and D11 (550 write permission) is answered by owner fact 2.
2. A's #550 handling now breaks owner fact 2. Its disposition says #890 is "linked from #550" (X-010), and RP-2 is scoped by a "scoping comment" under D11-a. Neither is allowed: no edit to the 550 body, no comment on 550. The scope split has to live in the parent table.
3. A re-creates RC3. RP-12 is a required child with a worktree close step (AC5, AC6, AC8), so the parent's close rule still contains a process event. Its D10-b pick, "create a unification worktree when RP-3 lands", contradicts `issue.md` line 16, where each claim already makes a worktree (X-006).
4. Twelve sub-issues, all unconditional, with three docs and plan children before any gate runs (C-020, C-013). The first checkpoint that touches code is RP-4.
5. The plan as a separate child with gate P is heavy for what the parent body and table already carry (C-003). I concede its content list (see Concessions).

**Weaknesses identified in Variant C**
1. Off-list writes (C-010, C-011, X-008): it rewrites #550 in Standard form and drafts comments for #550, #890, #489 and #877. Owner facts 2 and 3 forbid every one of them.
2. The parent cannot close as written (X-015): item 4 requires #550 designs "incorporated and re-tested", but S08 says "no re-test yet" and nothing else does it. Item 4 also revives #549's worktree rule that C's own disposition rejects (X-016).
3. "One child at a time" (item 2) contradicts item 7, which lets S04 and S08 run beside S03 (X-013). The seed fixes the order.
4. Six cards only (S-008, C-025): no card to close 549 or 520, none for 487's relation. Cross-references are wrong: S08 cites card D1 for the harness question, but D1 is the finding model (X-017).
5. Its gate commands include a nonexistent lint path (X-018) and there is no baseline run, so a red suite would surface halfway through S03 to S05.
6. S11 creates a unification worktree last, against its own D6 pick of one worktree per child (X-007). S05 is sized XL with no split line.

**Concessions**
- X-002: "Decision: create a NEW parent issue" breaks the seed rule that picks are not decisions. It is now an Owner answer (fact 1), so the sentence should read "Owner answer 2026-12-01", not an agent decision.
- X-012 and A-006: `/sc:issue --create` is the wrong route. Parent and children are filed by copy-then-fill and `gh issue create --repo IronbellyOrg/IronClaude --body-file` (rule 10).
- X-011: `--repo` is not a documented flag of `/sc:issue --claim`. Drop it.
- X-009 and C-011: coordinator step 6 and the disposition row (comments on #877, #733, #734, #878) are outside the write limit. Delete them. The parent's Related section carries those links.
- X-014: "a later row may be taken" breaks the fixed order. Make it strictly one at a time; decision-free rows are simply the first ones.
- X-022: no plan document means no named OQ-7 owner or per-contract decisions. I accept A's gate-P content list as acceptance criteria inside S4 (model) and S6 (stoprule), and the 13-commit fate into S1. That keeps B's lighter shape and closes the gap.
- X-025: "ten sub-issues" is wrong against the table. State 9 created now, plus S9 and S11 conditional, with S3 being #550.
- X-004: #549 has 6 comment blocks, not 4 to 5 (the argument holds). X-021: the entry-point document waits until last, delaying a deliverable the reports say is independent. I would move its caller-map half into S1.
- D9 is mostly moot after owner fact 2: S3 is #550, moved under the parent, with its scope set in the parent table and nothing written on 550. If GitHub refuses the move, fall back to a link in the parent body and tell the owner (A-001).

**Shared assumptions**
- A-001: QUALIFY: the owner authorized the 550 move, but the write form of the sub-issue API is still unsourced; test it read-only first and keep a body-link fallback.
- A-002: ACCEPT: nothing was run, which is why B puts the baseline run first (S1) and stops on red.
- A-003: QUALIFY: owner fact 3 allows closing only if fully superseded, so each item needs a mapped disposition and the owner's D8 answer before either close; the owner-set close rules are not replaced silently.
- A-004: QUALIFY: serial work is fine but depends on cards answered in order; keep a suggested ask order and let decision-free rows go first.
- A-005: QUALIFY: `--claim` makes the worktree but order is text-only unless blocked-by links are set; add them when the children are created if GitHub allows.
- A-006: REJECT: as it applies to B, the route was wrong; the owner fixed it to rule 10 (`gh issue create --body-file`), which all variants must now use.
- A-007: QUALIFY: generalizing the Fable check is safe only if the tier file's `claude-fable-5-1` entries and golden hashes are handled in the same PR (B's G2).
- A-008: QUALIFY: a hand-run rig is acceptable, but ask the headless-Claude rule question first (D12), since it may stop reflect's own runs.
- A-009: QUALIFY: this machine only; the owner must say whether other checkouts exist, and nothing is deleted without a typed go.
- A-010: ACCEPT: re-check HEAD and open PRs (#953, #969, #951) at each claim, as B's coordinator step 3 does.
- A-011: ACCEPT: keeping `legacy` is the status quo and needs no new evidence; a flip is what needs the blind-scored run.
- A-012: QUALIFY: the digest field maps stoprule only "in part" (`findings.md:554`), so S4 needs a round-trip test and the D1-d fallback.

### Variant C Advocate (haiku:architect)

**Position**: Keep C's architecture: one owner for shared formats, an explicit migration plan, and callers that adapt to the shared kernel rather than duplicate it (U-019, C-003). C is not execution-ready: adopt A's decision-record discipline and B's early baseline, then repair C's write scope, missing re-test work and contradictory sequencing before filing anything (U-006, U-012, X-008, X-013, X-015).

**Steelman of Variant A**: A makes the programme understandable to a future agent, not just its current coordinator. Its plan gate requires a decision for each of the 11 contracts, an OQ-7 owner and date, engine order and quoted owner answers; its closing record names the PR, gate evidence and old requirements discharged (U-006, U-002). A also acknowledges the promote-549 counterargument rather than hiding it, and requires every card answered or explicitly moot (U-001, U-003). These are useful safeguards, not needless paperwork.

**Steelman of Variant B**: B identifies the causes of tracker failure and protects evidence before implementation: stale facts, missing ownership, incompatible close rules and lost research files (RC1-RC5, U-009). Its first baseline run can stop work before a broken starting point gets mistaken for a regression, while its quality method requires re-grading old defects and defining a detectable effect before comparison (U-012, U-015). Separating an optional default flip from an opt-in engine is a sound scope boundary, provided the owner approves what may be deferred (U-011).

**Key strengths claimed**:

1. **One format owner prevents repeated maintenance.** C's Maintainability boundary says the experiment runner consumes shared formats and "does not define a second tier map or finding-status ledger" (U-019). Ground truth supports this: CC487 section 4 risk 7 calls a second config and telemetry path the main duplication risk; its section 1 rows 1-5 identifies the existing shared plumbing. This is a bounded extension of the existing kernel, not a new plugin framework.
2. **C assigns the telemetry work instead of merely wishing for reuse.** S07 includes lanes, optional dollar fields, reconciliation and the distinction between run records and ground-truth defects (C-006, U-019). CC487 section 5 item 4 explicitly asks to extend the existing telemetry record "rather than a new store". That supports C over A's silence and B's decision to leave the extension in 487 (X-020). Shared ownership does not require pulling 487's entire automation build into the parent's close condition (C Parent shape, paragraph following close items).
3. **A migration plan is a real deliverable.** C's S02 covers architecture, caller contracts, migration order, rollback and gate wiring; S03 assigns per-contract decisions (C-003, X-022). A improves this with its more precise Gate P, which C should adopt (U-006). B's proposed parent table may become an adequate plan only after it carries the missing contract decisions and OQ-7 ownership, not merely by renaming the table (X-022).
4. **Extension risks are explicit.** C records that reflect permits three reviewers while experimental shapes can be seven wide, and that the 487 spec refresh needs a branch-reachability check (U-020, U-021). These prevent a later worker from treating a measured design as immediately portable or rebuilding a missing spec from memory.
5. **Completion includes operational truth.** C requires rollback instructions, caller documentation and the orchestrator alignment record to agree with shipped behavior, and includes a full-suite merge checkpoint (U-022, U-024). These strengthen maintainability, although they do not replace a cross-caller integration test or a verified lint invocation (C-028, X-018).
6. **The owner answers simplify the process, not the architecture.** Owner answer 1 settles Full parent, Standard new children and copy-then-fill creation; answer 2 settles the 550 relationship move without a body edit or comment. This removes obsolete permission questions in A and B but does not validate C's proposed rewrite of 550 (C-010, X-008). Owner answer 3 permits early replacement-link comments on 549, 520 and 487, so those trackers need not wait until programme completion for a pointer (X-023).

**Weaknesses identified in Variant A**:

1. **Shared telemetry lacks an assigned migration step.** A leaves the extension outside its child set without discussing it in the 487 comment (C-006, X-020). CC487 section 5 item 4 places it in the unified plan. At minimum, A needs an explicit owner, shared-format contract and handoff; otherwise its strong audit trail still leaves a maintenance boundary undecided.
2. **The baseline comes late.** A's first recorded baseline is RP-4, after documentation, inventory and plan work (C-020). B's S1 is better: a plan may still be researched on a red baseline, but code gates should not be designed as though that baseline were already known green (U-012, A-002).
3. **Parent-choice cards cannot live only in the parent they block.** A D1 has a bootstrap problem: an answer to promote an old issue arrives after the new issue already exists (X-003). New owner answer 1 supplies the template and filing route; any remaining shape question must be settled before creation, not presented as already decided by creating its container (C-002).
4. **The original 550 scope split cannot now be enacted by rewriting 550.** A moves fold-in and re-test acceptance criteria to RP-11 and proposes posting results on 550 (C-009, A Gates G-Q2). Owner answer 2 prohibits body edits and comments there. Keep 550 unchanged, place execution evidence on new issues and the parent, and explicitly reconcile duplicate tracking rather than silently narrowing the old issue.
5. **A's process closeout is safer than deletion, but still ambiguous about a standing worktree.** D10-b proposes another unification worktree although claims already create or reuse one per issue (X-006). C has the same weakness; both should retain evidence accounting while asking whether any additional worktree serves an actual job.

**Weaknesses identified in Variant B**:

1. **Authority and creation route are wrong as written.** "Decision: create a NEW parent issue" contradicts B's own open-decision status (X-002). Its creation route also conflicts with the 921 notes (X-012). Owner answer 1 now binds every variant to copy-then-fill and `gh issue create --repo IronbellyOrg/IronClaude --body-file`; do not preserve B's alternate route in the merge.
2. **Off-list comments remain unauthorized.** B's coordinator step 6 comments on 877, 733, 734 and 878 (X-009). Owner answer 3 permits no such writes. Put dependency explanations on the parent or new children, not those old issues.
3. **Removing the plan removes required detail.** B RC2 and D11 propose the parent body as the whole plan, but X-022 identifies missing OQ-7 ownership and individual contract decisions. Avoiding two copies is worthwhile; omitting architecture and migration decisions is not. C's S02 plus A's Gate P is the stronger complete solution (C-003, U-006).
4. **Ordering is not fixed if blocked rows can be skipped.** B allows a later unblocked row to proceed while an earlier decision waits (X-014). The seed requires a fixed serial order, so ask for the blocking answer rather than silently interpreting the sequence as a pool of available tasks (C-026).
5. **The caller map arrives too late to guide adoption.** B defers it to S10 so it describes the final state, although the reports say a present-state map can start now and feed the plan (X-021). Keep a dated current map and update it at adoption; C's S04 also needs to move earlier, so this is not a claim that C already gets timing exactly right (C-014).
6. **Keeping telemetry in 487 is not justified merely by absent non-487 consumers.** B D6 avoids unnecessary implementation, but the cross-compare explicitly assigns the extension to shared telemetry (X-020). Distinguish when fields become necessary from who owns their format; the latter should be settled now (U-019).

**Concessions**:

- **X-008:** Withdraw C's proposed 550 rewrite and comment, and its comments on 890, 489 and 877. Owner answers 2 and 3 permit only the relationship move for 550; links and explanations belong on authorized issues. C's generic "typed go" sentence did not cure the original scope breach.
- **X-013:** Withdraw the parallel exception. Renumber every child, including S06b, into one fixed serial sequence; repair the close-rule enumeration as well (X-025).
- **X-015:** C has no child that actually incorporates and re-tests designs despite requiring that outcome to close. Assign this work explicitly to a new Standard child, retain 550 unchanged, and put results on authorized issues. A and B supply better execution shapes; the 550 copy's 2026-11-24 steps 3-4 confirms the missing work.
- **X-016 and X-007:** C inconsistently excludes a process close rule while carrying it into parent completion, and proposes a standing worktree at the end. Keep commit accounting early and final verification late; settle the old transition requirements explicitly instead of adding an unexplained worktree (C-018, C-019).
- **X-018 and C-021:** C's panel-lint help probe is not a working contract gate. Replace it with a verified invocation of the existing reflect lint behavior; add A/B's sync verification and B's recorded baseline (U-012). No gate is claimed green by this advocate.
- **X-024:** Accepting an evidence record is not the same as passing its measured rule. Record validity, measured pass/fail/inconclusive and any owner override separately; adopt B's re-grading and detectable-effect safeguards (U-015).
- **X-026:** Withdraw the PR attribution for the third-review escalation. The evidence supports existing behavior, not the specific PR provenance C supplied.
- **S-008, C-025 and X-017:** Six cards are not automatically better than twelve if blockers disappear into prose. Give unanswered headless-run scope, worktree disposition and default-panel status explicit owners and blocking conditions; correct C's reference from the model card to the quality-host card. The new owner answers settle filing permissions, not these technical choices.
- **C-007 and C-008:** C's spec and data refresh children need tighter scope. CC487 section 5 supports spec refresh, but its section 3 says the product portion of 489 is already done. Verify drift first; do not rebuild completed tier work or start blocked 487 implementation under a documentation label.

**Shared assumptions**:

A-001: QUALIFY: Owner answer 2 authorizes the 550 move, but authorization does not prove the write interface or permissions work; verify before mutation and report any failure rather than claiming a body link meets the required relationship.
A-002: REJECT: A-002 records that no tests ran; require B's early recorded baseline and verified gate commands before assuming runnable means green.
A-003: QUALIFY: Owner answer 3 permits closure only after the brainstorm says fully superseded; prove the mapping and distinguish supersession from completed implementation rather than treating every old close rule as automatically discharged.
A-004: QUALIFY: Serial order is binding, but owner throughput is not established; ask blocking cards in sequence and do not require chat approval for every deterministic test result (A-004, X-013).
A-005: REJECT: A-005 says order is guarded mechanically only by blocked-by relationships, which none of the variants sets; coordinator prose alone is not an order-enforcing claim mechanism.
A-006: ACCEPT: Owner answer 1 resolves the route as copied and filled Full/Standard templates followed by `gh issue create --repo IronbellyOrg/IronClaude --body-file`, not the incompatible route flagged by X-012.
A-007: QUALIFY: Shared validation is the right ownership choice, but test packaged templates, environments, tier entries and affected golden records before asserting no breakage (X-019, U-014).
A-008: QUALIFY: The hand-run rig is a candidate host, not an exemption from the unresolved headless-run rule; resolve scope before live comparisons (A-008, U-016).
A-009: QUALIFY: Local ancestry and worktree evidence can establish local facts, not absence of other-machine checkouts or recovery of unbranched files (A-009).
A-010: REJECT: Historical inspection facts are not guaranteed at claim time; retain dated evidence and re-check moving PRs and gate inputs before each child (A-010, C risk 8).
A-011: QUALIFY: Keeping legacy is the conservative proposal, not an owner ruling for the entire programme; an approved default change still requires valid comparison evidence (A-011, C D2).
A-012: QUALIFY: A digest field is a candidate mapping aid, not proof of semantic equivalence; require lossless mapping tests and an explicit decision if stoprule still maps only in part (A-012, C D1).

## Round 2: Rebuttals

### Variant A Rebuttal (opus:scribe)

Scope of this rebuttal: the criticisms of Variant A raised by B (weaknesses 1 to 5) and by C (weaknesses 1 to 5) in Round 1, read against the owner facts of 2026-12-01 and against files re-read at HEAD `2eba2d81f` of this worktree. Every concession below is a change the merge must make, not a softened restatement.

**Response to criticisms**

*From Variant B*

- **B1 (D1 asks which issue is the parent inside that parent's first comment; D11 already answered).** Conceded in Round 1 and now moot. Owner fact 1 settles the parent as a new 921 Full issue, so D1 leaves the card set and becomes an Owner answer row dated 2026-12-01. Owner fact 2 settles D11 as "move #550, no edit, no comment". What survives from A here is the record, not the card: A's Parent shape section (variant-1 lines 30 to 37) already holds the four reasons and the CC520 section 5.A counter-argument, which the merge should keep as the rationale under the Owner answer row so a later reader sees why promotion was not chosen.
- **B2 (#550 handling breaks owner fact 2: "#890 linked from #550" and a scoping comment under D11-a).** Conceded, with one correction of the record. A's disposition said "On #550: none in this restructure" (variant-1 line 70); the two #550 writes were only on the D11-a path or were a slip (line 59, "linked from #550"). There is a third one B did not cite and C did: RP-11 and G-Q2 "post results on #550" (lines 90 and 131). All three go. Merge rule: #550 gets exactly one write, the sub-issue move, and nothing else. RP-2's narrowed scope (550 ACs 1, 3, 6), RP-11's fold-in and re-test (550 ACs 4, 5), #890's link and every result live in the parent body and on RP-11.
- **B3 (RP-12 re-creates RC3, a process event in the close rule; D10-b contradicts `issue.md` line 16).** Half conceded. D10-b ("create a unification worktree when RP-3 lands") is withdrawn; `/sc:issue --claim` already creates or reuses a worktree per claim, so no standing worktree is created. But RP-12 itself must stay, and owner fact 3 is the reason. Fact 3 allows closing #549 only if it is fully superseded. #549 AC5, AC6 and AC8 are owner-set items (variant-1 line 55). If the merge simply drops them, as B does, #549 is not fully superseded and cannot close under fact 3 without a fresh owner answer. RP-12 is what maps them: AC6 (commit and evidence accounting) is done there, AC5 is recorded as replaced by the per-claim worktree, and AC8's "old worktrees finished" is evidenced by `orca worktree list`. RP-12 is a sub-issue with a checklist gate; it is not a parent close condition of the feature kind, so RC3 is not re-created. The parent's feature condition stays (b), the RP-10 cross-caller check.
- **B4 (twelve unconditional sub-issues; three docs children before any gate runs).** Baseline timing conceded: G-A is first recorded read-only inside RP-1, on clean `origin/integration`, and a red result stops RP-2 onward (B's S1 rule). The "unconditional" point is rejected. The seed asks that every sub-issue exists and is linked (diff X-025); B's S11 is never created and its title says ten against eleven rows. A's RP-11 always exists and closes with a recorded "no proven design, nothing to fold in" when RP-2 finds none; close rule (a) already allows a sub-issue "closed as moved" with a link, and the merge should add "or closed with a recorded empty result". That gives B's benefit (the parent can always close) without an issue that may never exist.
- **B5 (a separate plan child with gate P is heavy).** Rejected. B conceded the gate-P content list in Round 1 and proposed to scatter it into S4 (model), S6 (stoprule) and S1 (13-commit fate). That puts the OQ-7 owner and date, the cutover order and the quoted card answers inside code PRs, so a reader who wants "what was decided and on whose word" must open three PRs. It also fails the space limit: the parent's "Done when" must sit inside the first 20,000 characters that `/sc:closeout` reads (variant-1 line 41), and a parent body that also carries 11 per-contract decisions plus migration order competes for that space. One decision record, one gate, is the lighter audit path.

*From Variant C*

- **C1 (shared telemetry has no assigned step).** Conceded on ownership, held on build. A was silent (diff C-006, X-020); silence is a gap. The merge states, in RP-3's plan and in the #487 comment, that `review/telemetry.py` and `review-telemetry/1` own the shared run format and that `superclaude lab` extends it rather than defining its own (CC487 section 5 item 4). The extra fields (lanes, dollars, reconciliation) are built when a consumer exists; today the only consumer is #487, which has no code. Building them in the parent would put #487 work on the parent's close path, which A, B and C all reject (#487 does not gate the deterministic checks).
- **C2 (baseline comes late).** Conceded; same fix as B4.
- **C3 (a parent-choice card cannot live in the parent it decides).** Conceded in Round 1; moot under owner fact 1.
- **C4 (550 scope split cannot be done by rewriting #550; RP-11 posts on #550).** Conceded on posting (see B2). One correction: A never proposed rewriting the #550 body; it narrowed RP-2's scope in A's own table. Under owner fact 1, children use 921 Standard, and #550 cannot be edited into that form, so the parent's sub-issue table must carry RP-2's scope, depends-on and gate in full for the one child whose body stays old.
- **C5 (standing worktree ambiguity).** Conceded; D10-b withdrawn (see B3). D10 shrinks to one question, branch naming, which the repo rule already answers (`<login>/issue-<N>[-words]`), so D10 can be marked moot with that reason unless the owner wants `feat_review-panel/` kept.

**Updated assessment**

- **Variant B** after its Round 1 defence: it withdrew every off-list write, the "Decision:" label, the `--create` route, the `--repo` flag and the row-skipping claim rule. What remains distinctive and correct is baseline first (U-012), the tier-file and golden-hash coupling for the Fable check (U-014, X-019), quality-eval hygiene (U-015), the headless-Claude card (U-016) and a sub-issue that can end with nothing to do (U-011). Its remaining weakness is structural: no single plan record (B5 above) and an S11 that may never exist, which conflicts with "every sub-issue exists and is linked". The merge should take B's gate content and keep A's structure.
- **Variant C** after its Round 1 defence: it withdrew the #550 rewrite, the off-list comments, the parallel exception, the PR attribution and the lint probe, and conceded its close rule cannot be met. What remains is the maintainability boundary (U-019), the reflect reviewer cap and spec-branch risks (U-020, U-021) and rollback docs in the close rule (U-022). These are additions to a base, not a base. C's REJECT on A-010 and A-005 reads as agreement with A's re-check discipline worded as rejection.
- **Variant A** remains the right base: after the concessions above it has no write outside owner fact 3, no circular card, a close rule that can be met, and one decision record.

**New evidence** (not presented in Round 1)

1. **The panel-lint gate already exists as a test; no CLI is needed.** `tests/cli/reflect/test_panel_contract_lint.py` pins `CONTRACT_VERSIONS == ("1.8.0", "1.9.0")` (line 112), passes the recorded legacy fixture (line 123), a 1.9.0 contract with finding counts (line 165) and a recorded 1.8.0 contract (line 173), and fails unknown versions and keys (lines 181, 226). It lives under `tests/cli/reflect`, which G-A and B's G-base already run. The only entry point is `lint_panel_contract` at `src/superclaude/cli/reflect/panel_lint.py:307`, called on real runs by `scripts/reflect_shadow_exit.py:240`. Consequences: A's "command that invokes `panel_lint` is UNVERIFIED" (variant-1 line 110) is resolved; RP-4's "add a test that runs `panel_lint` over the 1.8.0 fixtures and one 1.9.0 run" (line 83) is already done and RP-4 shrinks to fixing and recording G-A, so it can fold into RP-1; and C's G5 (X-018) is replaced by `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q`.
2. **A's claim flag form is verified.** `~/.claude/commands/sc/issue.md` line 9 (argument-hint `--claim <number|url> [--pipeline ...]`) and line 67 (example `/sc:issue --claim 302`). Line 54 stops `--depth`, `--mode` and `--type` with `--claim`; no `--repo` flag exists. Drop A's UNVERIFIED tag on the claim command.
3. **The #550 move needs two specifics the variants did not state** (from the orchestrator's 2026-12-01 GitHub-doc check). `sub_issue_id` is the numeric issue id, not the issue number, so the coordinator first reads it (`gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .id`). Because #550's parent is #549 today, the call must pass `replace_parent: true`. After the move #549 has no sub-issue left, which removes the last reason #549 could not close (X-005) and leaves fact 3's "fully superseded" test as the only one.
4. **Blocked-by links give A-005 a mechanical guard, within the write limit only one way.** `POST /repos/IronbellyOrg/IronClaude/issues/{n}/dependencies/blocked_by` with `issue_id` writes to issue `n`, the blocked one. So the merge sets "RP-(k+1) blocked by RP-k" for every pair where the blocked issue is new, including "RP-3 blocked by #550" (a write on RP-3). It never sets "#550 blocked by RP-1", which would be a write on #550 and breaks owner fact 2. `/sc:issue --claim` stops with `E-BLOCKED` on open blocked-by links (`issue.md` line 16), so the fixed order is then enforced by the claim tool, not by prose.
5. **#487 cannot close under fact 3.** Every variant keeps the `lab` build, the Opus ceiling and the headless-Claude question in #487, so it is not fully superseded. Its comment links the parent and states which single piece moved (the Fable/Tier 0 check), and #487 stays open.

**Per-point positions**

| ID | Superior approach | Reason (max 12 words) |
|---|---|---|
| S-001 | A | Authority labels and keys; merge adds C's absolute-path key register. |
| S-002 | A | Authority labels stop picks posing as decisions; append B's causes. |
| S-003 | NONE | Merge keeps A's how-to-read, B's root causes, C's boundary. |
| S-004 | A | Separate drafts and explicit "none for #550" match owner fact 2. |
| S-005 | A | Base column and stable IDs; RP-2 row carries #550's full scope. |
| S-006 | A | One composite baseline plus per-issue extras is easiest to audit. |
| S-007 | A | Keeps override record and INVALID rule; add B's effect-size column. |
| S-008 | A | Table format; drop D1 and D11 as answered; add B's D12. |
| S-009 | A | Order still useful; with D1, D11 answered start at D4, D2. |
| S-010 | A | Runnable verification block with expected output is checkable. |
| S-011 | B | Table with evidence and mitigation columns scans faster. |
| S-012 | NONE | Union of done rows; dropped list must keep 549 AC5, AC8. |
| S-013 | B | Fullest body composition; keep A's early Done-when placement. |
| S-014 | A | Explicit list; remove claim-flag and panel_lint items, now verified. |
| C-001 | A | Most checkable reasons; add B's first-comment reason; now owner answer. |
| C-002 | A | Labelled as pick; now recorded as Owner answer 2026-12-01. |
| C-003 | A | One plan record with gate P; parent body lacks room. |
| C-004 | A | Sibling with link; C's "under the parent" wording implies a child. |
| C-005 | B | Fable check must also settle tier-file entries and golden hashes. |
| C-006 | C | Name review telemetry as format owner now; build fields later. |
| C-007 | A | Spec refresh is 487 work on its own branch. |
| C-008 | A | Product half of 489 is done; no rebuild sub-issue. |
| C-009 | A | Move #550 only; scope split lives in parent table. |
| C-010 | A | Only variant that kept #550 writes behind a gate. |
| C-011 | A | Drop "#890 linked from #550"; link from parent only. |
| C-012 | A | Twelve sub-issues, all created and linked, as the seed asks. |
| C-013 | A | Facts, inventory, plan, then code; baseline moves into RP-1. |
| C-014 | A | Present-state map first, as CC549 and CC520 advise. |
| C-015 | A | Model before stoprule commit keeps the port reviewable. |
| C-016 | A | Spec-panel first; #877 and stoprule depend on the model. |
| C-017 | A | Inventory early because evidence is already being lost (#890). |
| C-018 | A | Commit fate in plan before RP-8; final accounting in RP-12. |
| C-019 | B | No standing worktree; each claim makes its own. |
| C-020 | B | Record baseline first; stop everything on red. |
| C-021 | B | Adds verdict count and contract diff; include panel-lint test file. |
| C-022 | B | Every sub-issue names a gate; RP-1 now records G-A. |
| C-023 | A | Pre-registered rule, INVALID runs, override never a pass. |
| C-024 | A | All created; RP-11 may close with recorded empty result. |
| C-025 | NONE | A's cards minus D1, D11; add B's D12 headless card. |
| C-026 | A | Strict order, runnable check, plus blocked-by links on new issues. |
| C-027 | A | Close after mapping posted and children exist, per owner fact 3. |
| C-028 | A | Cards answered or moot; add C rollback docs, B 520 substance. |
| C-029 | A | 520 AC3 needs reflect calling review; legacy default kept. |
| C-030 | A | Explicit card keeps wonsol status from being assumed. |
| C-031 | B | Fuller out-of-scope list including Decide module and #489. |
| C-032 | A | Alignment belongs in the plan record, not the last child. |
| X-001 | A | Counter-argument recorded; owner fact 1 now settles new parent. |
| X-002 | A | Pick labelled pick; now converted to Owner answer. |
| X-003 | C | No card blocked parent creation; moot under owner fact 1. |
| X-004 | B | Reason holds; correct #549 count to six comment blocks. |
| X-005 | A | Fact 2 move with replace_parent leaves #549 childless. |
| X-006 | B | Per-claim worktree; A withdraws D10-b. |
| X-007 | B | Per-claim worktree; C's S11 creation is withdrawn. |
| X-008 | A | Kept all non-listed writes behind owner gates. |
| X-009 | A | No coordinator comments on unlisted issues. |
| X-010 | NONE | Link #890 from parent body only; no #550 write. |
| X-011 | A | `--claim <N>` confirmed by issue.md lines 9 and 67. |
| X-012 | NONE | State owner fact 1 route: copy, fill, gh issue create. |
| X-013 | A | One child at a time, single named exception. |
| X-014 | A | Fixed order; blocked-by links make the claim tool enforce it. |
| X-015 | A | Every close condition has an owning child. |
| X-016 | A | AC5, AC6, AC8 mapped to RP-12, not parent feature rule. |
| X-017 | A | Re-test gated on host card; B equally correct. |
| X-018 | NONE | Use existing test_panel_contract_lint.py inside tests/cli/reflect. |
| X-019 | B | Tier file Fable entries must be decided with the check. |
| X-020 | C | Shared format owner is review telemetry; 487 extends it. |
| X-021 | A | Entry-point document first, matching both cross-compare reports. |
| X-022 | A | Plan names OQ-7 owner, eleven contracts, cutover order. |
| X-023 | A | Pointers posted when parent exists, not at programme end. |
| X-024 | A | Pass and override kept separate by rule. |
| X-025 | A | Count in text matches table; all twelve exist. |
| X-026 | A | No PR invented for escalation; B equally correct. |
| A-001 | QUALIFY | API confirmed; needs numeric id and replace_parent true for #550. |
| A-002 | QUALIFY | Test files exist, none run; RP-1 records G-A first. |
| A-003 | QUALIFY | Fact 3 allows close; post item mapping first; #487 stays open. |
| A-004 | QUALIFY | Nine cards remain; ask D4 and D2 first. |
| A-005 | REJECT | Not order-enforcing today; add blocked-by links on new issues. |
| A-006 | REJECT | Only owner fact 1 route: copy, fill, gh issue create. |
| A-007 | QUALIFY | Safe only with tier entries and golden hashes in same PR. |
| A-008 | QUALIFY | Rig stays pick; headless-rule card answered before live runs. |
| A-009 | QUALIFY | This machine only; ask owner about other checkouts. |
| A-010 | QUALIFY | Holds only with re-check at every claim, as A does. |
| A-011 | ACCEPT | Status quo as agent pick; owner card decides any flip. |
| A-012 | QUALIFY | Maps in part; round-trip test and named refusal decide it. |

### Variant B Rebuttal (sonnet:analyzer)

Scope: the criticisms of B raised by A (weaknesses 1 to 6) and C (weaknesses 1 to 6) in Round 1, plus A's Round 2 points B3, B4 and B5. Owner facts of 2026-12-01 are binding. Files re-read at HEAD of this worktree are cited in New evidence.

**Response to criticisms**

*From A (Round 1)*

- **A1 (names `/sc:issue --create` as the creation route).** Conceded. `issue-921.txt` lines 945 and 996 rule it out and owner fact 1 fixes the route: copy the 921 template, fill the copy, `gh issue create --repo IronbellyOrg/IronClaude --body-file <copy>`. The merge uses that for the parent and every child.
- **A2 (comments on #877, #733, #734, #878).** Conceded. Delete coordinator step 6 and the disposition row. Owner fact 3 allows writes only on 549, 520, 487 and new issues. Those dependency links go in the parent's Related section and in the new children.
- **A3 ("Decision:" label; cards D6 and D11 "block parent creation" yet live in the parent's first comment).** Label conceded: it becomes "Owner answer 2026-12-01" (X-002). On the cards: remove "Parent creation" from the Blocks column of D6 and D11. The sibling shape for #487 stays as an agent pick in the parent body until the owner answers D6; it blocks nothing at creation.
- **A4 (no plan document, so no OQ-7 owner or per-contract decisions).** Content conceded, container contested. A's gate-P list (11 contract decisions, OQ-7 owner and date, cutover order, quoted card answers) is required. A's Round 2 point that three code PRs are a bad place to hold it is fair. New position: one plan record, posted as the second comment on the parent (not in the body, so it does not compete for the first 20,000 characters, and not a sub-issue). It is posted when S4 is claimed, because it needs card D1. Gate P content becomes the acceptance list of that comment. The 13-commit fate stays in S1.
- **A5 (supersession comments only at the end).** Conceded. Owner fact 3 authorizes the comments on 549, 520 and 487. Post them as soon as the parent and all children exist. Only the close waits for the owner's answer to D8.
- **A6 (entry-point document last; row-skipping claim rule; `--repo` flag; "ten sub-issues").** All four conceded. The present-state caller map moves into S1; S10 keeps the final-state update. Claim order is strictly one at a time. `--repo` is dropped (`issue.md` lines 9 and 67). The count is stated from the table.

*From A (Round 2)*

- **B3 (A's RP-12 must stay or #549 is not "fully superseded").** Rejected. Seed line 39 lists "dropped as stale with a reason" as a valid disposition of an item. The item-by-item mapping posted on #549 (AC5 replaced by the per-claim worktree, AC6 done in S1 as a record, AC8 dropped with D8 and D10) is exactly what fact 3's "fully superseded" test needs. A child whose gate is "old worktrees finished and deleted" would also create a deletion event that D10 forbids without a per-item go, and it puts a process step back on a feature programme (RC3). I accept that AC5, AC6 and AC8 must never be dropped silently.
- **B4 ("unconditional" rejected; S11 may never exist, against "every sub-issue exists").** Conceded. Seed line 37 says every sub-issue exists and is linked. S9 and S11 are created now. A deferral is a close with a comment, so the parent can still close.
- **B5 (parent body cannot hold the plan).** See A4. Conceded in container, kept in lightness: no plan child, no separate review gate beyond the content list.

*From C (Round 1)*

- **C1 (authority and route).** Same as A1 and X-002. Conceded.
- **C2 (off-list comments).** Same as A2. Conceded.
- **C3 (removing the plan removes detail).** Same as A4. Conceded on content.
- **C4 (ordering not fixed).** Conceded; see A6.
- **C5 (caller map too late).** Partly conceded: present-state map in S1, final update in S10.
- **C6 (telemetry stays in 487 only because no consumer exists).** Conceded on ownership. `review/telemetry.py` and `review-telemetry/1` own the shared run format and #487's `lab` extends it. Fields (lanes, dollars, reconciliation) are built when a consumer exists, so no #487 work lands on the parent's close path.

**Updated assessment**

- **A** is the right base for the record and the write limits. After its concessions it has no write outside fact 3, no circular card and a close rule that can be met. Two items I still resist: RP-12 as a child (see B3) and the plan as a sub-issue with its own review gate (a parent comment carries the same content). A's new evidence (a lint test, the claim flag, blocked-by links) is correct and checked below.
- **C** withdrew every defect I raised in Round 1 (write scope, close rule, parallel exception, lint probe). What survives and is worth merging: the maintainability boundary (U-019), the reviewer cap and spec-branch risks (U-020, U-021), rollback in the close rule (U-022) and telemetry ownership.
- **B** after its own concessions keeps: baseline first with stop on red, the tier-file and golden-hash coupling for the Fable check, quality-eval hygiene (re-grade, minimum detectable effect), card D12, a gate on every child, and the root-cause table as the explanation of why each choice was made.

**New evidence**

1. **A's lint-test claim is right.** `tests/cli/reflect/test_panel_contract_lint.py` exists and line 112 reads `assert pl.CONTRACT_VERSIONS == ("1.8.0", "1.9.0")`. B's "exact `panel_lint` command UNVERIFIED" and C's `review panel lint --help` are both replaced by `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q`, which G-base already covers through `tests/cli/reflect`.
2. **The 20,000-character limit is an inference, not a measurement.** `issue-921.txt` line 997 labels it "INFERRED, script not run" (the claim is at lines 945 and 997 of that file). Keeping Done-when in the first 20,000 characters is still prudent and cheap, but it is a weak ground for forcing the plan into a child. This supports a parent comment as the plan's home.
3. **Blocked-by links can deadlock a conditional child.** `issue.md` line 16: `--claim` stops with `E-BLOCKED` while any blocker is open. If every row is chained "blocked by the previous row", a deferred S9 that stays open blocks S10 forever. Rule for the merge: a deferred child is closed with a comment (owner's typed go), never left open.
4. **Blocked-by on #550 is a write on #550.** Per the orchestrator's check, `POST .../issues/{n}/dependencies/blocked_by` writes to issue `n`. So "#550 blocked by S1" breaks fact 2. Fix: put the #550 inventory first in the order (it is read-only and decision-free; B's S3 needs only evidence paths, not a green suite) and set "S1 blocked by #550", a write on S1. No link is ever written on #550. The sub-issue move itself uses `sub_issue_id` (numeric id, read first with `gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .id`) and `replace_parent: true`, posted on the new parent's endpoint.
5. **Seed lines 37 and 39** (`seed-brief.md`) fix two merge rules: every sub-issue exists and is linked; every old item gets done, moved, kept separate, or dropped-with-reason.

**Per-point positions**

| ID | Superior approach | Reason (max 12 words) |
|---|---|---|
| S-001 | C | Absolute paths match the owner's full-path rule. |
| S-002 | NONE | Merge needs A's authority labels plus B's root-cause table. |
| S-003 | NONE | Keep how-to-read, root causes and boundary, each short. |
| S-004 | B | Comment column per row; blank for #550 and unlisted issues. |
| S-005 | A | Base column and stable IDs; #550 row carries full scope. |
| S-006 | B | Reusable G-base and G-contract; fix missing G9 numbering. |
| S-007 | A | Separate section keeps never-blocks-merge and override record. |
| S-008 | B | Table with D8 close card and D12; drop answered cards. |
| S-009 | NONE | Re-derive ask order after removing owner-settled cards. |
| S-010 | A | Runnable verification block with expected output is checkable. |
| S-011 | B | Table with evidence and mitigation columns scans faster. |
| S-012 | NONE | Union of rows; dropped list must keep AC5, AC6, AC8 dispositions. |
| S-013 | B | Fullest body; Done-when stays inside first 20,000 characters. |
| S-014 | NONE | Both lists hold now-verified items; prune to one list. |
| C-001 | B | Template first-comment reason is checkable; keep A's counter-argument. |
| C-002 | A | Parent shape is now an Owner answer row, not a pick. |
| C-003 | NONE | One plan record as parent comment; A's gate-P content list. |
| C-004 | A | Sibling linked; fact 3 keeps #487 open; C implies child. |
| C-005 | B | Fable check must settle tier-file entries and golden hashes. |
| C-006 | C | Name review telemetry as shared owner; build fields later. |
| C-007 | A | Spec refresh is #487 work; no extra child. |
| C-008 | B | Product half of #489 done; no alignment child. |
| C-009 | A | Move #550 only; scope split lives in parent table. |
| C-010 | A | Only variant that kept #550 writes behind an owner gate. |
| C-011 | A | No comments outside 549, 520, 487; link #890 from parent. |
| C-012 | A | All sub-issues created and linked, as seed line 37 requires. |
| C-013 | NONE | Baseline first, present-state map early, final document last. |
| C-014 | A | Present-state map first; final-state update later. |
| C-015 | B | Model, prose folds, stoprule commit as three reviewable steps. |
| C-016 | B | Spec-panel before reflect and workflow; stoprule depends on model. |
| C-017 | A | Inventory early because evidence is already being lost. |
| C-018 | B | Account at start; mapping comment discharges AC5, AC6, AC8. |
| C-019 | B | No standing worktree; each claim creates its own. |
| C-020 | B | Record baseline first; stop everything on red. |
| C-021 | B | Adds verdict count, contract diff and lint test file. |
| C-022 | B | Every child names a gate; no gate-less rows. |
| C-023 | A | Pre-registered rule, INVALID runs, override never a pass. |
| C-024 | A | All created now; deferral is a close with comment. |
| C-025 | NONE | Cards minus answered ones; keep D8 closure and D12 headless. |
| C-026 | A | Strict order, runnable check, blocked-by links on new issues. |
| C-027 | NONE | Link comments at creation; close only after D8 and mapping. |
| C-028 | B | Three checkable conditions incl. 520 substance; add C rollback. |
| C-029 | B | Opt-in panel engine, flip as separate gated child. |
| C-030 | A | Explicit card stops wonsol status being assumed. |
| C-031 | B | Fuller out-of-scope list incl. Decide module and #489. |
| C-032 | A | Alignment record belongs in the plan record. |
| X-001 | A | New parent; counter-argument recorded; fact 1 settles it. |
| X-002 | A | Agent pick labelled as pick; B's "Decision" label wrong. |
| X-003 | C | No card should block parent creation; moot under fact 1. |
| X-004 | B | Reason holds; correct #549 to six comment blocks. |
| X-005 | A | Fact 2 move with replace_parent leaves #549 childless. |
| X-006 | B | Per-claim worktree via issue.md line 16; no standing one. |
| X-007 | B | Per-claim worktree; C's final worktree child withdrawn. |
| X-008 | A | Kept every unlisted write behind an owner gate. |
| X-009 | A | No coordinator comments on unlisted issues. |
| X-010 | B | Link #890 from parent body only; no #550 write. |
| X-011 | A | `--claim <N>` confirmed; `--repo` not a flag. |
| X-012 | NONE | Use fact 1 route: copy, fill, `gh issue create --body-file`. |
| X-013 | A | One child at a time; no parallel exception. |
| X-014 | A | Fixed order; blocked-by links make claim tool enforce it. |
| X-015 | A | Every close condition has an owning child, all created. |
| X-016 | A | Worktree rule mapped by comment, not a parent close rule. |
| X-017 | B | Re-test gate cites host card; C's reference was wrong. |
| X-018 | NONE | Gate is test_panel_contract_lint.py, verified present at HEAD. |
| X-019 | B | Tier-file Fable entries decided with the check. |
| X-020 | C | Shared format owner is review telemetry; 487 extends it. |
| X-021 | A | Present-state caller map first, per both cross-compares. |
| X-022 | A | Plan must name OQ-7 owner, eleven contracts, cutover order. |
| X-023 | A | Pointer comments posted when children exist, not at end. |
| X-024 | A | Pass, fail, inconclusive and override recorded separately. |
| X-025 | A | Count in text must equal table; all rows created. |
| X-026 | A | No PR invented for escalation; sources show behavior only. |
| A-001 | QUALIFY | API verified by docs; needs numeric id and replace_parent. |
| A-002 | QUALIFY | Test files exist, none run; S1 records baseline first. |
| A-003 | QUALIFY | Close only after mapping posted and D8 answered; #487 stays. |
| A-004 | QUALIFY | Serial is fine; ask blocking cards in stated order. |
| A-005 | REJECT | Order is text-only today; add blocked-by on new issues. |
| A-006 | REJECT | Only fact 1 route is valid; `--create` ruled out. |
| A-007 | QUALIFY | Safe only with tier entries and golden hashes same PR. |
| A-008 | QUALIFY | Rig acceptable once headless-rule card D12 is answered. |
| A-009 | QUALIFY | Local evidence only; ask owner about other checkouts. |
| A-010 | ACCEPT | Holds because every claim re-checks HEAD and open PRs. |
| A-011 | QUALIFY | Agent pick only; owner decides any default flip. |
| A-012 | QUALIFY | Maps in part; round-trip test and named fallback required. |

### Variant C Rebuttal (haiku:architect)

**Response to criticisms**

C's original execution shape is not ready to file. I retain its shared-format boundary and migration requirements, not its unauthorized writes, missing work or contradictory order. The binding owner facts settle filing and the #550 move; they do not authorize other changes to #550. All positions below incorporate those facts.

*From A, Round 1, weaknesses 1 to 6*

1. **A1, rewriting #550 and commenting on unlisted issues. Conceded.** Withdraw the #550 rewrite and every proposed comment on #550, #890, #489 and #877. Move #550 under the new parent without changing its body or commenting. Put relationships and execution evidence on the parent and new issues. The three replacement-link comments belong on #549, #520 and #487. A generic future request for permission was not an adequate limit on C's original scope (X-008, C-010, C-011).
2. **A2, an impossible parent close rule and the returning worktree rule. Conceded.** S08 inventories and plans but never performs the fold-in and re-test required by C's close item 4. Create an explicitly owned Standard child for that work, including a recorded empty result if no design qualifies. Do not post its results on #550. Replace the parent-level worktree condition with an explicit disposition of #549's process requirements. No deletion or standing worktree follows merely from feature completion (X-015, X-016). A's corresponding close rule also needs the #550 exception described in New evidence 1 and 2.
3. **A3, the nonexistent panel-lint command. Conceded.** Withdraw C's G5 help probe. A's Round 2 discovery of existing contract-lint tests supplies a real check, independently read here. Those tests belong in the recorded baseline and subsequent contract gates; their existence does not establish a green result (X-018, New evidence 4).
4. **A4, parallel children and an unexplained final worktree. Conceded.** Delete the parallel exception, give every child one stable sequential ID, and run exactly one at a time. Keep early commit accounting and a final evidence check, but remove S11's standing-worktree creation. Use a worktree with an agent only for an authorized execution issue. The existing #550 is not such a claim target under the current write grant (X-007, X-013, New evidence 1).
5. **A5, missing decision cards and acceptance confused with a passing eval. Partly conceded.** Unanswered choices need named owners, options and blocking conditions, including default-panel status, headless-run scope and any change to old transition requirements. They cannot disappear into child prose. However, a larger card count is not inherently stronger: settled filing permissions leave the open set, and restoring a retired caller need not become a fresh implementation choice without owner demand. Separate record validity, measured PASS/FAIL/INCONCLUSIVE, and owner override. Owner acceptance of an honest failure is not a passing quality result (S-008, C-025, X-024).
6. **A6, wrong card reference, unsupported escalation provenance and missing sync gate. Conceded.** The re-test host is C's D5, not D1. Withdraw the attribution of escalation to PRs #484 and #582: the supplied evidence establishes behavior, not that provenance. Add sync verification to every relevant source-changing gate and record B's baseline before implementation. A full-suite check alone does not detect an unsynced installed copy (X-017, X-026, C-021).

*From B, Round 1, weaknesses 1 to 6*

1. **B1, off-list writes. Conceded.** Same correction as A1. The authorized relationship move does not permit a claim command, a closing comment, an assignment or a state change on #550. This matters beyond deleting C's draft comment (New evidence 1).
2. **B2, no re-test owner and revived process closure. Conceded.** Same correction as A2. Preserve a mapping of every original requirement, but distinguish moving its execution from demonstrating its completion. #549 and #520 close only when fully superseded; #487 remains open because substantial work stays there. An unresolved owner direction cannot be relabelled stale merely to shorten the child list (C-027, C-028).
3. **B3, parallel execution against fixed order. Conceded.** Same correction as A4. Dependencies are not permission to skip earlier rows. Add blocked-by links on new execution issues where permitted, plus a coordinator check when the claim command cannot read them. Do not depend on an open, unmodifiable #550 to enforce the new chain (New evidence 2 and 3).
4. **B4, six cards and the incorrect harness reference. Partly conceded.** Correct the reference and expose every real blocker. Keep #487 explicitly separate and identify the owner of shared formats. A separate decision card is needed for an unsettled policy choice, not for each descriptive sentence. Owner-settled filing and #550 permissions become settled rows, not repeated questions (C-025, X-017).
5. **B5, invalid lint check and no starting baseline. Conceded.** Adopt B's first recorded baseline and stop source-changing work on unexplained failures. Pair it with a present-state caller map and evidence inventory. C's per-child checks remain useful as additions, not substitutes for a known starting state (C-020, C-021).
6. **B6, final standing worktree and XL reflect work without a split. Conceded.** Remove the standing worktree. Separate finding-model semantics, stoprule port and reflect engine adoption into reviewable changes. Keep any default flip separate from the opt-in engine and require valid comparison evidence for it. Estimate each step at preflight rather than promising one XL change will fit one PR (C-015, C-019, C-029).

*Additional points in the earlier Round 2 rebuttals*

- **A's Round 2 C1 and B's Round 2 C6, shared ownership does not require unused telemetry fields now. Accepted with an explicit handoff.** C overreached by making lanes, dollars and reconciliation unconditional caller-adoption work. The plan must name the existing shared telemetry format as owner, prohibit a parallel store, and assign the deferred field extension to #487. It must state the consumer and compatibility checks that trigger the extension. A and B's revised ownership position satisfies the central maintenance concern; silently leaving the task unassigned would not (X-020).
- **A's Round 2 assessment, C supplies additions rather than a safe execution base. Accepted.** Use A's audit structure, B's baseline and quality safeguards, and C's boundary, rollback and extension risks. But A is not yet write-limit-clean: its ordinary claim and close rules still cover RP-2, which is #550. Its proposed successor blocked by #550 can never become claimable unless #550 closes, an action not currently authorized. B's inventory-first revision has the same unresolved state dependency (New evidence 1 and 2).
- **A and B's Round 2 dispute over the plan container. A is stronger on review, not necessarily on location.** Keep one plan record containing the OQ-7 owner and date, each of the 11 contract dispositions, engine order, migration, rollback and gate wiring. Review it before dependent implementation. A parent comment could carry that record, but B's revised second-comment proposal still removes the review gate. Saving one issue is not worth losing the check that the migration choices agree. A dedicated plan child with Gate P remains my preference (C-003, X-022).
- **A and B's Round 2 dispute over worktree closeout. Neither automatic deletion nor silent dropping is acceptable.** Early accounting and a final reconciliation are useful; a standing worktree is not. A named evidence checkpoint can record that each old item was completed, moved or explicitly replaced. It need not require deletion as a feature gate. If an owner-set direction still needs replacement, record the outstanding decision and keep the affected old issue open until fully superseded (C-018, C-027).
- **B's Round 2 correction on conditional children. Accepted.** Create and link every planned new child now. An approved deferral or empty inventory outcome gets a recorded disposition on an authorized issue. Do not leave an open deferred issue blocking its successor, and do not count an uncreated issue as a completed obligation (C-012, C-024, X-025).

**Updated assessment**

**A** is the strongest basis for readable ownership, requirement mapping and review evidence. Its early link comments, explicit plan checklist and removal of invented provenance should survive. Its concessions now absorb B's baseline and C's shared-format ownership. Its remaining weaknesses are treating #550 like an ordinary writable execution issue and treating a dependency link as guaranteed enforcement. Both need explicit exceptions, not another general permission sentence.

**B** has improved substantially. It now accepts a single plan record, all planned children created, fixed serial order, early caller mapping, the correct creation route and shared telemetry ownership. Its baseline, tier-file fixture checks, re-grading and minimum detectable effect are the strongest testing safeguards. I still prefer a reviewed migration plan before code. Moving #550 first does not fix the fact that claiming, commenting on or closing it is forbidden; a new issue blocked by its open state is still blocked.

**C** remains strongest where the plan needs to prevent future duplicate maintenance: one owner of shared formats, caller-specific input and result handling, separate ground truth and run status, rollback documentation and explicit reviewer-count constraints. C's telemetry and spec-refresh build scope should shrink. Name ownership and deferred work now; do not implement #487 merely because its future formats overlap the product. No model-quality run, test suite or GitHub write was performed for this rebuttal.

**New evidence**

1. **Claiming #550 is itself a forbidden write, even after deleting every draft comment.** `/home/coder/.claude/commands/sc/issue.md:16` says a claim assigns the issue and posts two marked comments; `--pipeline none` stops after those comments. Lines 19 and 25 also establish direct posting and explicit invocation. A's generic claim rule covers every RP row, including #550, at `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/variant-1-opus-scribe.md:204-209`. B's generic claim and closing rules do the same at `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/variant-2-sonnet-analyzer.md:178-182`. Neither revised defense excludes those effects. Merge consequence: never run the normal claim or close path on #550 under the current grant. Execute its mapped work through new Standard issues, keep evidence there and on the parent, and leave #550 unchanged except for its move.
2. **A blocked-by chain through #550 has a state deadlock, not merely a comment problem.** This follows from New evidence 1, owner facts 2 and 3, and the command's open-blocker stop at `/home/coder/.claude/commands/sc/issue.md:16`. The move is authorized; closing #550 is not. Therefore A's proposed new successor blocked by #550 and B's revised S1 blocked by #550 cannot be treated as a complete execution design. Build the serial chain between the new authorized execution issues. The parent's close rule must require their mapped deliverables, not silently require a forbidden #550 state change. Record #550's remaining open state honestly; if closing it later is required, that needs additional owner authority.
3. **The blocked-by check fails open on read failure.** `/home/coder/.claude/commands/sc/issue.md:16` explicitly says that a blocker list which cannot be read does not stop the claim. A and B's Round 2 descriptions of a mechanical guard therefore need qualification. The coordinator must stop and verify the prerequisites when that read fails, rather than let a warning become permission to proceed. The orchestrator's verified endpoints settle API syntax, not runtime permissions or successful enforcement. The #550 move uses its numeric issue id and `replace_parent` because its existing parent is #549; dependency writes target the blocked issue, so none belongs on #550.
4. **Existing lint tests remove a proposed build task.** Independently read `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/tests/cli/reflect/test_panel_contract_lint.py:107-178`: line 112 fixes the accepted versions, lines 123-124 test the legacy fixture, and lines 165-178 test 1.9.0 and recorded 1.8.0 behavior. This confirms A and B's Round 2 discovery. Reuse the tests in the baseline; do not create another lint command or reproduce existing coverage. This verifies coverage exists, not that it passed here.
5. **Two constraints prevent an apparently simpler merge from being complete.** `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/seed-brief.md:37-40` requires every planned child to exist and every old item to have a disposition. `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-487-cross-compare.md:95-102` explicitly identifies telemetry extension and spec refresh, alongside later automation. Deferring those builds is reasonable, but omitting their ownership is not. The #487 comment and plan must retain the handoff while keeping that blocked measurement build off caller adoption's close path.

**Per-point positions**

The table selects the stronger approach to each point, not an unchanged winning document. NONE means none is sufficient as written; the reason states the required merge behavior. Assumption rows use ACCEPT, REJECT or QUALIFY as requested.

| ID | Superior approach | Reason (max 12 words) |
|---|---|---|
| S-001 | C | Absolute evidence paths make source ownership clear outside this folder. |
| S-002 | NONE | Combine A's authority labels with B's root causes. |
| S-003 | C | Shared ownership boundary prevents duplicate formats and validators. |
| S-004 | A | Separate comments expose the write allowlist; remove remaining #550 effects. |
| S-005 | A | Stable IDs and explicit base columns support future claims. |
| S-006 | B | Reusable baseline and contract checks reduce repeated gate definitions. |
| S-007 | A | Separate quality section distinguishes measured results from owner overrides. |
| S-008 | NONE | Table real blockers; remove settled permissions and expose hidden questions. |
| S-009 | NONE | Recalculate question order after binding owner answers remove cards. |
| S-010 | A | Explicit expected results make predecessor verification auditable. |
| S-011 | B | Evidence and mitigation columns make risks easier to scan. |
| S-012 | NONE | Preserve every requirement disposition; remove unsupported provenance and duplicates. |
| S-013 | B | Explicit body composition helps fill the required Full template. |
| S-014 | NONE | Consolidate remaining unknowns; remove independently verified lint and claim uncertainties. |
| C-001 | B | First-comment requirement gives the strongest checkable new-parent rationale. |
| C-002 | A | Authority labels distinguish proposals from binding owner answers. |
| C-003 | A | One reviewed migration record preserves ownership and per-contract decisions. |
| C-004 | A | Separate sibling avoids ambiguous parentage and measurement-framework blocking. |
| C-005 | B | Covers tier entries, environments and golden fixtures together. |
| C-006 | NONE | Assign shared ownership now; defer unused fields explicitly to #487. |
| C-007 | NONE | Keep spec refresh assigned to #487, outside caller-adoption closure. |
| C-008 | B | Completed product tiers do not need a speculative alignment child. |
| C-009 | NONE | Move #550 unchanged; new issues own execution, evidence and closure. |
| C-010 | NONE | Permit relationship move only; prohibit #550 claims, comments and closure. |
| C-011 | A | Authorized comments only; remove indirect #550 writes too. |
| C-012 | NONE | Create every planned new child; separate #550's read-only tracking role. |
| C-013 | NONE | Baseline, evidence and caller map precede reviewed plan and adoption. |
| C-014 | A | Present-state caller map should inform the migration plan. |
| C-015 | B | Separate model, prose folds and stoprule port into reviewable changes. |
| C-016 | A | Prove spec-panel adoption before dependent reflect and workflow paths. |
| C-017 | A | Early inventory protects evidence and informs destination decisions. |
| C-018 | C | Early accounting plus final reconciliation catches changes during adoption. |
| C-019 | B | Per-issue worktrees remove the unexplained standing worktree. |
| C-020 | B | Record baseline first, rather than discover inherited failures during implementation. |
| C-021 | NONE | Reuse lint tests; combine baseline, sync checks and scoped regressions. |
| C-022 | B | Every checkpoint has an explicit completion check, including documentation. |
| C-023 | B | Re-grading and detectable effects strengthen valid blind comparisons. |
| C-024 | NONE | Create all planned children; close authorized deferrals with recorded outcomes. |
| C-025 | NONE | Keep real policy blockers; do not reopen owner-settled permissions. |
| C-026 | NONE | Strict order on new issues; coordinator stops when dependency reads fail. |
| C-027 | NONE | Post pointers early; close only after full, authorized supersession mapping. |
| C-028 | NONE | Check adoption, rollback and decisions without requiring unauthorized #550 closure. |
| C-029 | B | Separate opt-in engine from any later default flip. |
| C-030 | A | Explicit default-status card prevents accidental gate protection. |
| C-031 | B | Names excluded callers and unrelated work without speculative expansion. |
| C-032 | A | Alignment belongs in the reviewed migration record before implementation. |
| X-001 | A | New parent with counterargument recorded; owner facts settle filing. |
| X-002 | C | Recommendation explicitly remains distinct from an owner decision. |
| X-003 | C | No circular card blocks creation of its own container. |
| X-004 | B | First-comment reasoning stands; correct the historical comment count. |
| X-005 | NONE | Move #550, but do not assume its closure becomes authorized. |
| X-006 | B | Each authorized execution issue receives its own worktree. |
| X-007 | B | No unexplained standing worktree at programme end. |
| X-008 | A | Restricts writes; merge must additionally exempt #550 from generic claims. |
| X-009 | A | No coordinator comments on unlisted old issues. |
| X-010 | B | Keep #890's link on authorized surfaces, not #550. |
| X-011 | A | Claim syntax matches the installed command without an invented flag. |
| X-012 | NONE | Use binding copy-then-fill filing, not the incompatible create route. |
| X-013 | A | Fixed serial order; C's parallel exception is withdrawn. |
| X-014 | A | Dependencies do not authorize skipping an earlier row. |
| X-015 | A | Give fold-in and re-test an explicit execution owner. |
| X-016 | NONE | Map old transition requirements explicitly; never silently replace owner directions. |
| X-017 | B | Re-test depends on the host decision, not the model card. |
| X-018 | NONE | Reuse verified contract-lint tests; do not invent another CLI. |
| X-019 | B | Policy changes must handle tier entries and environments too. |
| X-020 | C | Shared telemetry owns the format; the experiment framework extends it. |
| X-021 | A | Present-state documentation informs the plan before caller changes. |
| X-022 | A | Plan checklist preserves OQ-7 ownership and all eleven contract dispositions. |
| X-023 | C | Replacement pointers appear early, independently of later closure. |
| X-024 | A | Accepting a record cannot turn measured failure into success. |
| X-025 | A | Count matches listed rows; every planned new child exists. |
| X-026 | A | Behavior is evidenced; specific escalation PR provenance is not. |
| A-001 | QUALIFY | Endpoint verified; numeric identity, replacement and permissions still need checking. |
| A-002 | REJECT | Existing test files do not prove a green baseline. |
| A-003 | QUALIFY | Full supersession needs explicit mapping; owner directions cannot disappear silently. |
| A-004 | QUALIFY | Serial order binds; owner throughput and every-chat acceptance remain unproven. |
| A-005 | REJECT | Claim writes on #550; dependency-read failures also bypass blocking. |
| A-006 | ACCEPT | Owner fixes copied Full/Standard templates and explicit body-file filing. |
| A-007 | QUALIFY | Verify templates, tier entries, environments and golden fixtures together. |
| A-008 | QUALIFY | Rig selection does not exempt live runs from headless restrictions. |
| A-009 | QUALIFY | Local evidence cannot establish other machines' worktrees or lost files. |
| A-010 | QUALIFY | Historical facts remain usable only after claim-time freshness checks. |
| A-011 | QUALIFY | Legacy stays the conservative proposal; approved flips need comparison evidence. |
| A-012 | QUALIFY | Digest mapping needs lossless tests, refusal behavior and explicit fallback. |

## Round 2.5: Invariant Probe

Full table: `invariant-probe.md` (36 findings: 12 ADDRESSED, 24 UNADDRESSED; HIGH unaddressed INV-001 to INV-005).

## Scoring Matrix

Winner is the majority position of the three Round 2 per-point tables (`convergence-tally.md`). Confidence: 90% when all three advocates agree, 70% for a 2 of 3 majority, 50% when unresolved. NONE means all agreed no variant is right as written; the merge must supply the fix. For A- points the entry is the agreed response.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| A-001 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-002 | QUALIFY | 70% | positions A/B/C advocates: QUALIFY/QUALIFY/REJECT |
| A-003 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-004 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-005 | REJECT | 90% | positions A/B/C advocates: REJECT/REJECT/REJECT |
| A-006 | REJECT | 70% | positions A/B/C advocates: REJECT/REJECT/ACCEPT |
| A-007 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-008 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-009 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| A-010 | QUALIFY | 70% | positions A/B/C advocates: QUALIFY/ACCEPT/QUALIFY |
| A-011 | QUALIFY | 70% | positions A/B/C advocates: ACCEPT/QUALIFY/QUALIFY |
| A-012 | QUALIFY | 90% | positions A/B/C advocates: QUALIFY/QUALIFY/QUALIFY |
| C-001 | B | 70% | positions A/B/C advocates: A/B/B |
| C-002 | A | 90% | positions A/B/C advocates: A/A/A |
| C-003 | A | 70% | positions A/B/C advocates: A/NONE/A |
| C-004 | A | 90% | positions A/B/C advocates: A/A/A |
| C-005 | B | 90% | positions A/B/C advocates: B/B/B |
| C-006 | C | 70% | positions A/B/C advocates: C/C/NONE |
| C-007 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-008 | B | 70% | positions A/B/C advocates: A/B/B |
| C-009 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-010 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-011 | A | 90% | positions A/B/C advocates: A/A/A |
| C-012 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-013 | NONE | 70% | positions A/B/C advocates: A/NONE/NONE |
| C-014 | A | 90% | positions A/B/C advocates: A/A/A |
| C-015 | B | 70% | positions A/B/C advocates: A/B/B |
| C-016 | A | 70% | positions A/B/C advocates: A/B/A |
| C-017 | A | 90% | positions A/B/C advocates: A/A/A |
| C-018 | unresolved | 50% | split: A-advocate A, B-advocate B, C-advocate C |
| C-019 | B | 90% | positions A/B/C advocates: B/B/B |
| C-020 | B | 90% | positions A/B/C advocates: B/B/B |
| C-021 | B | 70% | positions A/B/C advocates: B/B/NONE |
| C-022 | B | 90% | positions A/B/C advocates: B/B/B |
| C-023 | A | 70% | positions A/B/C advocates: A/A/B |
| C-024 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-025 | NONE | 90% | positions A/B/C advocates: NONE/NONE/NONE |
| C-026 | A | 70% | positions A/B/C advocates: A/A/NONE |
| C-027 | NONE | 70% | positions A/B/C advocates: A/NONE/NONE |
| C-028 | unresolved | 50% | split: A-advocate A, B-advocate B, C-advocate NONE |
| C-029 | B | 70% | positions A/B/C advocates: A/B/B |
| C-030 | A | 90% | positions A/B/C advocates: A/A/A |
| C-031 | B | 90% | positions A/B/C advocates: B/B/B |
| C-032 | A | 90% | positions A/B/C advocates: A/A/A |
| S-001 | C | 70% | positions A/B/C advocates: A/C/C |
| S-002 | NONE | 70% | positions A/B/C advocates: A/NONE/NONE |
| S-003 | NONE | 70% | positions A/B/C advocates: NONE/NONE/C |
| S-004 | A | 70% | positions A/B/C advocates: A/B/A |
| S-005 | A | 90% | positions A/B/C advocates: A/A/A |
| S-006 | B | 70% | positions A/B/C advocates: A/B/B |
| S-007 | A | 90% | positions A/B/C advocates: A/A/A |
| S-008 | unresolved | 50% | split: A-advocate A, B-advocate B, C-advocate NONE |
| S-009 | NONE | 70% | positions A/B/C advocates: A/NONE/NONE |
| S-010 | A | 90% | positions A/B/C advocates: A/A/A |
| S-011 | B | 90% | positions A/B/C advocates: B/B/B |
| S-012 | NONE | 90% | positions A/B/C advocates: NONE/NONE/NONE |
| S-013 | B | 90% | positions A/B/C advocates: B/B/B |
| S-014 | NONE | 70% | positions A/B/C advocates: A/NONE/NONE |
| X-001 | A | 90% | positions A/B/C advocates: A/A/A |
| X-002 | A | 70% | positions A/B/C advocates: A/A/C |
| X-003 | C | 90% | positions A/B/C advocates: C/C/C |
| X-004 | B | 90% | positions A/B/C advocates: B/B/B |
| X-005 | A | 70% | positions A/B/C advocates: A/A/NONE |
| X-006 | B | 90% | positions A/B/C advocates: B/B/B |
| X-007 | B | 90% | positions A/B/C advocates: B/B/B |
| X-008 | A | 90% | positions A/B/C advocates: A/A/A |
| X-009 | A | 90% | positions A/B/C advocates: A/A/A |
| X-010 | B | 70% | positions A/B/C advocates: NONE/B/B |
| X-011 | A | 90% | positions A/B/C advocates: A/A/A |
| X-012 | NONE | 90% | positions A/B/C advocates: NONE/NONE/NONE |
| X-013 | A | 90% | positions A/B/C advocates: A/A/A |
| X-014 | A | 90% | positions A/B/C advocates: A/A/A |
| X-015 | A | 90% | positions A/B/C advocates: A/A/A |
| X-016 | A | 70% | positions A/B/C advocates: A/A/NONE |
| X-017 | B | 70% | positions A/B/C advocates: A/B/B |
| X-018 | NONE | 90% | positions A/B/C advocates: NONE/NONE/NONE |
| X-019 | B | 90% | positions A/B/C advocates: B/B/B |
| X-020 | C | 90% | positions A/B/C advocates: C/C/C |
| X-021 | A | 90% | positions A/B/C advocates: A/A/A |
| X-022 | A | 90% | positions A/B/C advocates: A/A/A |
| X-023 | A | 70% | positions A/B/C advocates: A/A/C |
| X-024 | A | 90% | positions A/B/C advocates: A/A/A |
| X-025 | A | 90% | positions A/B/C advocates: A/A/A |
| X-026 | A | 90% | positions A/B/C advocates: A/A/A |

## Convergence Assessment
- Points resolved: 81 of 84
- Alignment: 96%
- Threshold: 75%
- Taxonomy coverage: L1 (surface, for example S-001, S-011), L2 (structural, for example C-003, C-013), L3 (state and guard, for example X-013, A-005, C-028): all levels covered, no forced round needed
- Status: BLOCKED_BY_INVARIANTS
- CONVERGENCE BLOCKED: 5 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-001, INV-002, INV-003, INV-004, INV-005. Depth is standard, so no Round 3 runs. Disposition: each blocking item is turned into a required change in `refactor-plan.md` and re-checked in post-merge validation (`merge-log.md`); none is accepted as a silent risk.
- WARNING: 17 MEDIUM-severity UNADDRESSED invariants (see `invariant-probe.md`); they do not block and are carried into the merge where cheap.
- Unresolved points: C-018 (where the 13-commit and worktree accounting sits), C-028 (parent close rule), S-008 (card format and count). The refactor plan settles each with a stated rationale.
