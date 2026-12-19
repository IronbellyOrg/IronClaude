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
