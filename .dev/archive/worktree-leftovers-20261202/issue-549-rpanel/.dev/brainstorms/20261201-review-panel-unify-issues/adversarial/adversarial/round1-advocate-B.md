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
